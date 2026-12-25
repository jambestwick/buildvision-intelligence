import pytest
from buildvision import assess_progress, summarize_quality

def test_progress_variance():
    result = assess_progress([{"package_id":"W1","planned_quantity":100,"verified_quantity":75}])[0]
    assert result["progress_ratio"] == .75
    assert result["variance_ratio"] == -.25

def test_quality_open_items_only():
    result = summarize_quality([{"observation_id":"Q1","severity":"critical","resolved":False}, {"observation_id":"Q2","severity":"low","resolved":True}])
    assert result["open_by_severity"]["critical"] == 1
    assert result["open_observation_ids"] == ["Q1"]

def test_invalid_quantity_rejected():
    with pytest.raises(ValueError): assess_progress([{"package_id":"W","planned_quantity":0,"verified_quantity":2}])
