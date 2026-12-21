-- tesi-bridge: remote interface "tesi", called over RCON as
--   /sc rcon.print(remote.call("tesi", "<fn>", ...))
-- Every function returns a JSON string (helpers.table_to_json) so replies stay compact.
-- Smoke-tested on Factorio 2.1.25 with tools/testworld.py.

local SURFACE = "nauvis"
local M = {}

local function surf() return game.surfaces[SURFACE] end
local function force() return game.forces["player"] end
local function json(t) return helpers.table_to_json(t) end

-- Remove the entities in {x1,y1,x2,y2}. Editor Extensions entities (the power network and the scenario's
-- own chests etc.) are kept; substations=true also removes added substations (never the central one).
function M.clear_area(x1, y1, x2, y2, substations)
  local n = 0
  for _, e in pairs(surf().find_entities{{x1, y1}, {x2, y2}}) do
    if e.valid and e.type ~= "character" then
      local added_sub = substations and e.name == "ee-super-substation"
        and (math.abs(e.position.x) > 8 or math.abs(e.position.y) > 8)
      if added_sub or e.name:sub(1, 3) ~= "ee-" then e.destroy(); n = n + 1 end
    end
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

-- Import a blueprint string and build it directly (no ghosts, no player). ok is false unless every entity was built.
local function build_from(stack, bp_string, x, y)
  stack.set_stack{name = "blueprint"}
  local rc = stack.import_stack(bp_string)
  if rc ~= 0 then return {ok = false, err = "import_stack code " .. rc} end
  local expected = stack.get_blueprint_entity_count()
  local ghosts = stack.build_blueprint{
    surface = surf(), force = force(), position = {x, y},
    build_mode = defines.build_mode.forced,
  }
  local placed, revived, not_revived = 0, 0, {}
  for _, g in pairs(ghosts) do
    if g.valid and g.type == "entity-ghost" then
      placed = placed + 1
      local name, p = g.ghost_name, g.position
      local _, ent = g.revive{raise_revive = true}
      if ent then revived = revived + 1
      elseif #not_revived < 10 then not_revived[#not_revived + 1] = {name = name, x = p.x, y = p.y} end
    end
  end
  local out = {ok = revived == expected, entities = placed, revived_from_ghost = revived, expected = expected}
  if not out.ok then
    out.err = "partial placement: " .. revived .. " of " .. expected .. " entities built"
    out.not_revived = not_revived
  end
  return out
end

function M.import_blueprint(bp_string, x, y)
  local inv = game.create_inventory(1)
  local ok, out = pcall(build_from, inv[1], bp_string, x, y)
  inv.destroy()
  if not ok then return json{ok = false, err = tostring(out)} end
  return json(out)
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
  if not e or not e.get_inventory(defines.inventory.chest) then
    return json{ok = false, err = "the output container is gone"}
  end
  local elapsed = game.tick - m.start_tick
  local gained = e.get_item_count(m.item) - m.start_count
  local rate = 0
  if elapsed > 0 then rate = gained / (elapsed / 60) end
  return json{ok = true, done = elapsed > 0 and elapsed >= m.window, elapsed_ticks = elapsed,
              items = gained, items_per_s = rate}
end

-- Machine status histogram in an area: working / no_ingredients / full_output / ...
function M.get_status(x1, y1, x2, y2)
  local hist, names = {}, {}
  for k, v in pairs(defines.entity_status) do names[v] = k end
  for _, e in pairs(surf().find_entities_filtered{area = {{x1, y1}, {x2, y2}}, type = "assembling-machine"}) do
    local key = e.name .. ":" .. (names[e.status] or "nil")
    hist[key] = (hist[key] or 0) + 1
  end
  return json{status = hist}
end

-- Pause so the agent controls time explicitly; speed is a multiplier (1 = real time).
function M.set_speed(speed) game.speed = speed; return json{speed = game.speed} end
function M.pause(p) game.tick_paused = p; return json{paused = game.tick_paused} end

-- Power: only Editor Extensions infinity substations, wired into one network, fed by ONE infinity accumulator.
local SUB, ACC = "ee-super-substation", "ee-infinity-accumulator-primary-output"
local STEP = 52  -- grid spacing; supply reaches 64 each way, wire reach 64, so a spot may shift by 4

local function wire(a, b)
  local ca = a.get_wire_connector(defines.wire_connector_id.pole_copper, true)
  local cb = b.get_wire_connector(defines.wire_connector_id.pole_copper, true)
  if not ca.is_connected_to(cb) then ca.connect_to(cb, false) end
end

local function substation_near(p, r)
  return surf().find_entities_filtered{name = SUB, area = {{p.x - r, p.y - r}, {p.x + r, p.y + r}}, limit = 1}[1]
end

local function place_near(name, p, radius)
  local pos = surf().find_non_colliding_position(name, p, radius, 1, true)
  if not pos then return nil end
  return surf().create_entity{name = name, position = pos, force = force(), raise_built = true}
end

local MAX_SIDE, MAX_COORD = 2048, 16384  -- largest rectangle place_power covers, and how far from the origin

-- Cover the rectangle with substations. Call it AFTER building the layout, so they go into free spots.
function M.place_power(x1, y1, x2, y2)
  if not (x2 >= x1 and y2 >= y1 and x2 - x1 <= MAX_SIDE and y2 - y1 <= MAX_SIDE
      and math.max(math.abs(x1), math.abs(y1), math.abs(x2), math.abs(y2)) <= MAX_COORD) then
    return json{ok = false, err = "area must be x1<=x2, y1<=y2, at most " .. MAX_SIDE .. " per side and within " .. MAX_COORD .. " of the origin"}
  end
  local s = surf()
  s.request_to_generate_chunks({(x1 + x2) / 2, (y1 + y2) / 2}, math.ceil(math.max(x2 - x1, y2 - y1) / 64) + 2)
  s.force_generate_chunk_requests()
  local root = s.find_entities_filtered{name = SUB, limit = 1}[1] or place_near(SUB, {0, 0}, 32)
  if not root then return json{ok = false, err = "no substation and no room for one"} end
  local ox, oy = root.position.x, root.position.y
  local nodes, placed, failed = {}, 0, {}
  local function node(i, j)
    local key = i .. "," .. j
    if nodes[key] then return nodes[key] end
    local p = {x = ox + i * STEP, y = oy + j * STEP}
    local e = (i == 0 and j == 0) and root or substation_near(p, 4)
    if not e then
      e = place_near(SUB, p, 4)
      if e then placed = placed + 1 else failed[#failed + 1] = p end
    end
    nodes[key] = e
    return e
  end
  local function link(a, b) if a and b then wire(a, b) end end
  local function idx(v, o) return math.floor((v - o) / STEP + 0.5) end
  local i0, i1, j0, j1 = idx(x1, ox), idx(x2, ox), idx(y1, oy), idx(y2, oy)
  -- trunk from the existing substation to the rectangle
  local prev = root
  for i = 0, i0, i0 < 0 and -1 or 1 do local e = node(i, 0); link(prev, e); prev = e or prev end
  for j = 0, j0, j0 < 0 and -1 or 1 do local e = node(i0, j); link(prev, e); prev = e or prev end
  for i = i0, i1 do
    for j = j0, j1 do
      local e = node(i, j)
      if i > i0 then link(e, nodes[(i - 1) .. "," .. j]) end
      if j > j0 then link(e, nodes[i .. "," .. (j - 1)]) end
    end
  end
  local acc = s.count_entities_filtered{name = ACC}
  if acc == 0 and place_near(ACC, {ox + 3, oy}, 16) then acc = 1 end
  return json{ok = #failed == 0, placed = placed, no_room_at = failed, accumulators = acc}
end

-- Every electric consumer in the area, and whether the poles that supply the area share one network.
local REACH = 64  -- the largest supply half-width (ee-super-substation)
function M.check_power(x1, y1, x2, y2)
  local s = surf()
  local total, unpowered, networks, count = 0, {}, {}, 0
  for _, e in pairs(s.find_entities_filtered{area = {{x1, y1}, {x2, y2}}}) do
    if e.prototype.electric_energy_source_prototype and e.type ~= "electric-energy-interface" then
      total = total + 1
      if not e.is_connected_to_electric_network() or e.status == defines.entity_status.no_power then
        unpowered[#unpowered + 1] = {name = e.name, x = e.position.x, y = e.position.y}
      end
    end
  end
  for _, p in pairs(s.find_entities_filtered{area = {{x1 - REACH, y1 - REACH}, {x2 + REACH, y2 + REACH}}, type = "electric-pole"}) do
    local r, pos, id = p.prototype.get_supply_area_distance(p.quality), p.position, p.electric_network_id
    if id and not networks[id] and pos.x + r > x1 and pos.x - r < x2 and pos.y + r > y1 and pos.y - r < y2 then
      networks[id] = true; count = count + 1
    end
  end
  local n = #unpowered
  while #unpowered > 20 do table.remove(unpowered) end
  return json{ok = n == 0 and count == 1, consumers = total, unpowered = n, examples = unpowered,
              substation_networks = count, accumulators = s.count_entities_filtered{name = ACC}}
end

-- "Save" overwrites the loaded save; "Save as" writes a new named one (only when the owner asks
-- or a blueprint is completed). Both only work on a server.
function M.save() game.server_save(); return json{ok = true} end
function M.save_as(name)
  if not name:match("^[%w _%-]+$") then return json{ok = false, err = "letters, digits, space, - and _ only"} end
  game.server_save(name)
  return json{ok = true, name = name}
end

-- By-product sink: Ultimate loader (75 items/s) into a Void Chest. (x,y) is the free tile right after the
-- last belt; dir is the belt's travel direction ("north"|"east"|"south"|"west").
local AHEAD = {north = {0, -1}, east = {1, 0}, south = {0, 1}, west = {-1, 0}}
function M.add_item_sink(x, y, dir)
  local d = AHEAD[dir]
  if not d then return json{ok = false, err = "dir must be north, east, south or west"} end
  local s = surf()
  local parts = {
    {name = "mdrn-ultimate-loader", position = {x, y}, direction = defines.direction[dir], type = "input"},
    {name = "void-chest", position = {x + d[1], y + d[2]}},
  }
  for _, p in ipairs(parts) do
    p.force = force()
    if not s.can_place_entity(p) then return json{ok = false, err = "no room for " .. p.name} end
  end
  for _, p in ipairs(parts) do p.raise_built = true; s.create_entity(p) end
  local power = helpers.json_to_table(M.place_power(x - 1, y - 1, x + 1, y + 1))
  return json{ok = power.ok, power = power}
end

-- Cumulative amount of `item` (or fluid) finished by the crafting machines in the area.
function M.output_count(x1, y1, x2, y2, item)
  local total, machines = 0, 0
  for _, e in pairs(surf().find_entities_filtered{area = {{x1, y1}, {x2, y2}}, type = {"assembling-machine", "furnace", "rocket-silo"}}) do
    local recipe = e.get_recipe()
    if recipe then
      for _, p in pairs(recipe.products) do
        if p.name == item then
          local amount = p.amount or (p.amount_min + p.amount_max) / 2
          total = total + e.products_finished * amount * (p.probability or 1)
          machines = machines + 1
        end
      end
    end
  end
  return json{count = total, tick = game.tick, machines = machines}
end

-- Machine counts, rated maximum electric power and game version, for milestone KPIs.
function M.area_info(x1, y1, x2, y2)
  local machines, watts = {}, 0
  for _, e in pairs(surf().find_entities_filtered{area = {{x1, y1}, {x2, y2}}}) do
    if e.name:sub(1, 3) ~= "ee-" and e.name ~= "flare-stack" then
      if e.type == "assembling-machine" or e.type == "furnace" then machines[e.name] = (machines[e.name] or 0) + 1 end
      local source = e.prototype.electric_energy_source_prototype
      if source then watts = watts + ((e.prototype.get_max_energy_usage() or 0) + (source.drain or 0)) * 60 end
    end
  end
  return json{machines = machines, max_power_w = watts, version = script.active_mods["base"]}
end

remote.add_interface("tesi", M)
