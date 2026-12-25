import pytest
from buildvision.as_built import compare_as_built

def test_as_built_matches_verified_ids_by_type():
    result=compare_as_built([{"global_id":"A","ifc_type":"IfcWall"},{"global_id":"B","ifc_type":"IfcBeam"}],["A","X"])
    assert result["completion_ratio"]==0.5
    assert result["missing_design_ids"]==["B"]
    assert result["unexpected_installed_ids"]==["X"]
    assert result["by_ifc_type"]["IfcWall"]["verified_installed_count"]==1

def test_duplicate_design_ids_rejected():
    with pytest.raises(ValueError,match="duplicate"):
        compare_as_built([{"global_id":"A"},{"global_id":"A"}],["A"])
