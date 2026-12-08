-- tesi-bridge: remote interface "tesi", called over RCON as
--   /sc rcon.print(remote.call("tesi", "<fn>", ...))
-- Every function returns a JSON string (helpers.table_to_json) so replies stay compact.
-- NOTE: written against the Factorio 2.0 API; 2.1 changes are UNVERIFIED, test on first run.

local SURFACE = "nauvis"
local M = {}

local function surf() return game.surfaces[SURFACE] end
local function force() return game.forces["player"] end
local function json(t) return helpers.table_to_json(t) end

-- Remove every entity in {x1,y1,x2,y2}.
function M.clear_area(x1, y1, x2, y2)
  local n = 0
  for _, e in pairs(surf().find_entities{{x1, y1}, {x2, y2}}) do
    if e.valid and e.type ~= "character" then e.destroy(); n = n + 1 end
  end
  return json{removed = n}
end

-- Place an infinity chest (items) or infinity pipe (fluid) at x,y.
-- kind = "item" | "fluid"; rate_per_s is stored only as bookkeeping for items.
function M.place_source(kind, name, x, y, count)
  local s = surf()
  if kind == "item" then
    local e = s.create_entity{name = "infinity-chest", position = {x, y}, force = force()}
    if not e then return json{ok = false, err = "create_entity failed"} end
    e.set_infinity_container_filter(1, {name = name, count = count or 100, mode = "exactly"})
    return json{ok = true, unit = e.unit_number}
  else
    local e = s.create_entity{name = "infinity-pipe", position = {x, y}, force = force()}
    if not e then return json{ok = false, err = "create_entity failed"} end
    e.set_infinity_pipe_filter{name = name, percentage = 1, mode = "at-least"}
    return json{ok = true, unit = e.unit_number}
  end
end

-- Import a blueprint string and build it directly (no ghosts, no player).
function M.import_blueprint(bp_string, x, y)
  local inv = game.create_inventory(1)
  local stack = inv[1]
  stack.set_stack{name = "blueprint"}
  local rc = stack.import_stack(bp_string)
  if rc ~= 0 then inv.destroy(); return json{ok = false, err = "import_stack code " .. rc} end
  local ghosts = stack.build_blueprint{
    surface = surf(), force = force(), position = {x, y},
    build_mode = defines.build_mode.forced,
  }
  local built, revived = #ghosts, 0
  for _, g in pairs(ghosts) do
    if g.valid and g.type == "entity-ghost" then
      local _, ent = g.revive{raise_revive = true}
      if ent then revived = revived + 1 end
    end
  end
  inv.destroy()
  return json{ok = true, entities = built, revived_from_ghost = revived}
end

-- Export what is actually standing in a rectangle as a blueprint string.
function M.read_area(x1, y1, x2, y2)
  local inv = game.create_inventory(1)
  local stack = inv[1]
  stack.set_stack{name = "blueprint"}
  local n = stack.create_blueprint{surface = surf(), force = force(), area = {{x1, y1}, {x2, y2}}}
  local out = stack.export_stack()
  inv.destroy()
  return json{entities = table_size(n or {}), bp = out}
end

-- Throughput measurement: start, then poll result() after the window has elapsed.
local function ensure() storage.tesi = storage.tesi or {} ; return storage.tesi end

function M.start_measure(item, window_ticks, x, y)
  local t = ensure()
  local e = surf().find_entities_filtered{position = {x, y}, limit = 1}[1]
  if not e or not e.get_inventory(defines.inventory.chest) then
    return json{ok = false, err = "no container at output position"}
  end
  t.m = {item = item, window = window_ticks, start_tick = game.tick,
         start_count = e.get_item_count(item), unit = e.unit_number, pos = {x, y}}
  return json{ok = true, start_tick = game.tick}
end

function M.result()
  local t = ensure()
  local m = t.m
  if not m then return json{ok = false, err = "no measurement started"} end
  local e = surf().find_entities_filtered{position = m.pos, limit = 1}[1]
  local elapsed = game.tick - m.start_tick
  local gained = e.get_item_count(m.item) - m.start_count
  return json{ok = true, done = elapsed >= m.window, elapsed_ticks = elapsed,
              items = gained, items_per_s = gained / (elapsed / 60)}
end

-- Machine status histogram in an area: working / no_ingredients / full_output / ...
function M.get_status(x1, y1, x2, y2)
  local hist = {}
  for _, e in pairs(surf().find_entities_filtered{area = {{x1, y1}, {x2, y2}}, type = "assembling-machine"}) do
    local key = e.name .. ":" .. (e.status and tostring(e.status) or "nil")
    hist[key] = (hist[key] or 0) + 1
  end
  return json{status = hist}
end

-- Pause so the agent controls time explicitly; speed is a multiplier (1 = real time).
function M.set_speed(speed) game.speed = speed; return json{speed = game.speed} end
function M.pause(p) game.tick_paused = p; return json{paused = game.tick_paused} end

remote.add_interface("tesi", M)
