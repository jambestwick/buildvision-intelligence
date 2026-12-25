import sys,types
import pytest
from buildvision.ifc import extract_ifc_inventory

def test_invalid_path(tmp_path):
    with pytest.raises(ValueError): extract_ifc_inventory(tmp_path/"absent.ifc")

def test_extracts_ifc_inventory(tmp_path,monkeypatch):
    p=tmp_path/"model.ifc"; p.write_text("IFC fixture")
    product=types.SimpleNamespace(Representation=object(),GlobalId="G1",Name="Beam 1",is_a=lambda:"IfcBeam")
    fake=types.SimpleNamespace(open=lambda path:types.SimpleNamespace(by_type=lambda name:[product]))
    util=types.ModuleType("ifcopenshell.util"); element=types.ModuleType("ifcopenshell.util.element"); element.get_psets=lambda obj:{"Pset_Test":{"Status":"planned"}}
    fake.util=util
    monkeypatch.setitem(sys.modules,"ifcopenshell",fake); monkeypatch.setitem(sys.modules,"ifcopenshell.util",util); monkeypatch.setitem(sys.modules,"ifcopenshell.util.element",element)
    result=extract_ifc_inventory(p)
    assert result["elements"][0]["ifc_type"]=="IfcBeam"
    assert result["evidence_type"]=="design_model_not_verified_as_built"
