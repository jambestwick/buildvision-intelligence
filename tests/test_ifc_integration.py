import ifcopenshell
from buildvision.ifc import extract_ifc_inventory

def test_real_ifc_roundtrip(tmp_path):
    model=ifcopenshell.file(schema="IFC4")
    gid=ifcopenshell.guid.new()
    representation=model.create_entity("IfcProductDefinitionShape",Representations=[])
    model.create_entity("IfcWall",GlobalId=gid,Name="Demo wall",Representation=representation)
    path=tmp_path/"demo.ifc"
    model.write(str(path))
    result=extract_ifc_inventory(path)
    assert result["element_count"]==1
    assert result["elements"][0]["global_id"]==gid
    assert result["elements"][0]["ifc_type"]=="IfcWall"
