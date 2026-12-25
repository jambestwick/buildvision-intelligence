"""Local demonstration dashboard with persistent analysis history."""
import json
import sqlite3
from pathlib import Path

TITLE="建筑施工质量与进度分析系统"
SAMPLE=json.loads("{\"work_packages\":[{\"package_id\":\"W1\",\"planned_quantity\":100,\"verified_quantity\":75}],\"observations\":[]}")

def analyze(data):
    from buildvision import assess_progress, summarize_quality
    return {"progress":assess_progress(data["work_packages"]),"quality":summarize_quality(data["observations"])}

def save_report(db_path, data, result):
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS reports (id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP, input TEXT NOT NULL, result TEXT NOT NULL)")
        db.execute("INSERT INTO reports(input,result) VALUES (?,?)",(json.dumps(data,ensure_ascii=False),json.dumps(result,ensure_ascii=False)))

def history(db_path):
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS reports (id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP, input TEXT NOT NULL, result TEXT NOT NULL)")
        return db.execute("SELECT id,created,result FROM reports ORDER BY id DESC LIMIT 50").fetchall()

def main():
    import streamlit as st
    st.set_page_config(page_title=TITLE,layout="wide")
    with st.sidebar:
        st.header("业务工作台")
        st.caption("V1.0 候选版")
        st.write("数据录入 · 专业分析 · 历史记录")
        st.caption("本地 SQLite 存储")
    st.title(TITLE)
    st.caption("本地演示 · 示例为合成数据 · 结果须经专业人员复核")
    db_path=Path("reports.sqlite3")
    st.subheader("施工任务与质量巡检")
    packages=st.data_editor(SAMPLE["work_packages"],num_rows="dynamic",key="packages")
    observations=st.data_editor([{"observation_id":"Q1","severity":"medium","resolved":False}],num_rows="dynamic",key="quality")
    data={"work_packages":packages,"observations":observations}
    if st.button("执行分析"):
        try:
            result=analyze(data)
            save_report(db_path,data,result)
            st.dataframe(result["progress"])
            st.bar_chart(result["quality"]["open_by_severity"])
            st.metric("待处理问题",len(result["quality"]["open_observation_ids"]))
            st.session_state["latest_report"]=result
        except (ValueError,TypeError,KeyError,OverflowError) as exc:
            st.error(str(exc))
    with st.expander("加权施工进度"):
        from buildvision.schedule import evaluate_schedule
        weighted=st.data_editor([{"package_id":"W1","weight":3.0,"planned_fraction":0.8,"verified_fraction":0.6}],num_rows="dynamic",key="weighted")
        if st.button("计算加权进度"):
            try:
                result=evaluate_schedule(weighted)
                save_report(db_path,{"weighted_packages":weighted},result)
                st.metric("实际总体进度",f"{result['verified_fraction']:.1%}")
                st.metric("计划偏差",f"{result['variance']*100:.1f} 个百分点")
                st.dataframe(result["priority"])
            except (ValueError,TypeError,KeyError) as exc:
                st.error(str(exc))
    with st.expander("BIM 构件与现场记录核对"):
        from buildvision.ifc import extract_ifc_inventory
        from buildvision.as_built import compare_as_built
        from tempfile import TemporaryDirectory
        uploaded=st.file_uploader("IFC 设计模型",type=["ifc"])
        installed=st.text_area("已核验安装构件 GlobalId（每行一个）",key="installed")
        if st.button("核对 BIM 构件") and uploaded is not None:
            try:
                with TemporaryDirectory() as directory:
                    path=Path(directory)/"design.ifc"
                    path.write_bytes(uploaded.getvalue())
                    inventory=extract_ifc_inventory(path)
                result=compare_as_built(inventory["elements"],[s.strip() for s in installed.splitlines() if s.strip()])
                st.metric("构件数量完成率",f"{result['completion_ratio']:.1%}")
                st.json(result)
            except Exception as exc:
                st.error(f"模型核对失败：{exc}")
    if "latest_report" in st.session_state:
        st.download_button("下载最近基础分析报告",json.dumps(st.session_state["latest_report"],ensure_ascii=False,indent=2),file_name="report.json",mime="application/json")
    st.subheader("最近分析记录")
    for ident,created,result in history(db_path):
        with st.expander(f"{ident} · {created}"):
            st.json(json.loads(result))

if __name__=="__main__": main()
