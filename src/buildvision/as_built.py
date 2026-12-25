"""Compare design IFC element identifiers with verified field evidence identifiers."""

def compare_as_built(design_elements, verified_installed_ids):
    """Return identifier-level completion evidence; does not infer work from photos.

    design_elements is an iterable of mappings with global_id and optional ifc_type.
    verified_installed_ids must come from an explicitly verified field record.
    """
    design={}
    for item in design_elements:
        gid=item.get("global_id")
        if not isinstance(gid,str) or not gid.strip():
            raise ValueError("every design element requires a non-empty global_id")
        if gid in design:
            raise ValueError(f"duplicate design GlobalId: {gid}")
        design[gid]=item.get("ifc_type","unknown")
    installed=list(verified_installed_ids)
    if any(not isinstance(g,str) or not g.strip() for g in installed):
        raise ValueError("verified installed identifiers must be non-empty strings")
    if len(installed)!=len(set(installed)):
        raise ValueError("verified installed identifiers must be unique")
    design_ids=set(design); installed_ids=set(installed)
    matched=sorted(design_ids & installed_ids)
    missing=sorted(design_ids - installed_ids)
    unexpected=sorted(installed_ids - design_ids)
    by_type={}
    for gid,kind in design.items():
        row=by_type.setdefault(kind,{"design_count":0,"verified_installed_count":0})
        row["design_count"]+=1
        if gid in installed_ids: row["verified_installed_count"]+=1
    return {"design_count":len(design),"matched_count":len(matched),
            "missing_design_ids":missing,"unexpected_installed_ids":unexpected,
            "completion_ratio":len(matched)/len(design) if design else 0.0,
            "by_ifc_type":by_type,
            "evidence_type":"identifier_match_to_verified_field_records"}
