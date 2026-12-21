"""Which world/design differences the game produces by itself, so that fidelity.py fails only on real ones (no game needed here)."""


def unexpected(design, rec, protos, recipes):
    """design = blueprint entities; rec = the fidelity record. Returns {kind: count} of differences with no known harmless cause; {} = passed.
    Known causes (seen in every committed run): infinity pipe temperature (import_fix.json); pending module requests (item-request-proxy,
    import_bp.py inserts the modules by script); a machine whose fluid boxes are off for a fluid-free recipe reports direction 0; a furnace
    type machine reports no recipe before it has had input."""
    at = {(e["name"], e["position"]["x"], e["position"]["y"]): e for e in design}

    def fluid(recipe):
        r = recipes.get(recipe) or {}
        return any(x.get("type") == "fluid" for x in (r.get("ingredients") or []) + (r.get("results") or []))

    def harmless(kind, d):
        if kind.startswith("infinity pipe temperature"):
            return True
        p = protos.get(d["name"], {})
        e = at.get((d["name"], d["x"], d["y"]), {})
        if kind == "direction":
            return d["got"] == 0 and bool(p.get("fluid_boxes_off_when_no_fluid_recipe")) and "recipe" in e and not fluid(e["recipe"])
        if kind == "recipe":
            return d["got"] is None and p.get("_type") == "furnace"
        return False

    out = {}
    for kind, v in rec["differences"].items():
        n = sum(not harmless(kind, d) for d in v["items"])
        if n:
            out[kind] = n
    extra = sum(t.get("n") != "item-request-proxy" for t in rec["extra_in_world"])
    if extra:
        out["extra in world"] = extra
    counts = sum(k != "item-request-proxy" for k in rec["count_differences"])
    if counts:
        out["entity counts"] = counts
    return out
