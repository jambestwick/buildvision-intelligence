from buildvision.schedule import evaluate_schedule

def test_weighted_schedule():
    r=evaluate_schedule([{"package_id":"A","weight":3,"planned_fraction":1,"verified_fraction":0.5},{"package_id":"B","weight":1,"planned_fraction":1,"verified_fraction":1}])
    assert r["verified_fraction"]==0.625
    assert r["variance"]==-0.375
    assert r["priority"][0]["package_id"]=="A"
