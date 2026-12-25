"""Optional IFC model inventory extraction using IfcOpenShell."""
from pathlib import Path

def extract_ifc_inventory(ifc_path):
    path=Path(ifc_path)
    if not path.is_file() or path.suffix.lower() not in {".ifc",".ifczip"}:
        raise ValueError("ifc_path must be an existing IFC or IFCZIP file")
    try:
        import ifcopenshell
        from ifcopenshell.util.element import get_psets
    except ImportError as exc:
        raise RuntimeError("Install BIM extra: pip install 'buildvision-intelligence[bim]'") from exc
    model=ifcopenshell.open(str(path))
    inventory=[]
    for product in model.by_type("IfcProduct"):
        if not getattr(product,"Representation",None):
            continue
        inventory.append({"global_id":getattr(product,"GlobalId",None),
                          "name":getattr(product,"Name",None),
                          "ifc_type":product.is_a(),
                          "property_sets":get_psets(product)})
    if not inventory:
        raise ValueError("IFC model contains no represented IfcProduct elements")
    return {"source_model":path.name,"element_count":len(inventory),
            "elements":inventory,"evidence_type":"design_model_not_verified_as_built"}
