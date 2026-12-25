"""Weighted planned-versus-verified construction progress."""
from math import isfinite

def evaluate_schedule(packages):
    total=planned=actual=0.0
    rows=[]
    seen=set()
    for p in packages:
        ident=p["package_id"]
        if ident in seen: raise ValueError("duplicate package")
        seen.add(ident)
        w,plan,done=(float(p[k]) for k in ("weight","planned_fraction","verified_fraction"))
        if not all(isfinite(v) for v in (w,plan,done)) or w<=0 or not 0<=plan<=1 or not 0<=done<=1:
            raise ValueError("invalid weight or completion fraction")
        total+=w; planned+=w*plan; actual+=w*done
        rows.append({"package_id":ident,"weighted_delay":w*(plan-done)})
    if not total: raise ValueError("no packages")
    return {"planned_fraction":planned/total,"verified_fraction":actual/total,"variance":(actual-planned)/total,"priority":sorted(rows,key=lambda r:-r["weighted_delay"])}
