import json
from buildvision.cli import main

def test_cli_summary(tmp_path,capsys):
    p=tmp_path/"case.json"; p.write_text(json.dumps({"work_packages":[{"package_id":"W1","planned_quantity":10,"verified_quantity":5}]}))
    assert main([str(p)]) == 0
    out=capsys.readouterr().out
    assert '"progress_ratio": 0.5' in out and "human_review_required" in out
