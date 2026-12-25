from pathlib import Path
from streamlit.testing.v1 import AppTest

def test_advanced_analysis(monkeypatch,tmp_path):
    source=Path(__file__).resolve().parents[1]/"src"/"buildvision"/"dashboard.py"
    monkeypatch.chdir(tmp_path)
    app=AppTest.from_file(str(source),default_timeout=30).run()
    assert not app.exception
    next(b for b in app.button if b.label=="计算加权进度").click().run()
    assert not app.exception
    assert not app.error
    assert any(m.label=="实际总体进度" for m in app.metric)

    from buildvision.dashboard import history
    assert len(history(tmp_path / 'reports.sqlite3')) == 1
