"""Construction quantities, quality records, weighted schedule and design reconciliation."""
from .assessment import assess_progress, summarize_quality
from .schedule import evaluate_schedule
from .as_built import compare_as_built

TITLE = "建筑施工质量与进度分析系统"
SHORT = "智慧施工"
DESCRIPTION = "施工量核对 · 质量巡检台账 · 加权计划 · 构件核验"
MODES = {
    "progress":{"name":"进度与巡检","help":"录入工作包计划量和验收量，以及巡检问题严重度、是否关闭。","warning":"统计反映录入的记录，不自动判定工程验收合格。"},
    "schedule":{"name":"加权施工进度","help":"输入权重、计划完成比例和实际验收比例（0~1）。","warning":"权重由项目人员确定，需核对统计口径。"},
    "components":{"name":"设计构件核对","help":"输入设计构件 GlobalId 和已由现场人员核验安装的编号；报告缺失和额外构件。","warning":"编号匹配不代表已自动识别现场实物或通过工程验收。"},
}

def get_sample(mode):
    if mode=="progress":
        return {"work_packages":[{"package_id":f"W{i:02}","planned_quantity":p,"verified_quantity":v}
                for i,(p,v) in enumerate([(100,75),(200,190),(60,63),(120,84),(80,80),(150,120)],1)],
                "observations":[{"observation_id":f"Q{i:02}","severity":s,"resolved":r}
                for i,(s,r) in enumerate([("medium",False),("high",False),("low",True),("critical",False),("medium",True),("low",False)],1)]}
    if mode=="schedule":
        return {"packages":[{"package_id":f"W{i:02}","weight":w,"planned_fraction":p,"verified_fraction":v}
                 for i,(w,p,v) in enumerate([(3,.8,.6),(5,.7,.52),(2,.5,.46),(4,.6,.65)],1)]}
    if mode=="components":
        return {"design_elements":[{"global_id":f"DEMO-{i:03}","ifc_type":("IfcWall" if i<6 else "IfcColumn")} for i in range(1,11)],
                "verified_installed_ids":[f"DEMO-{i:03}" for i in [1,2,3,5,6,8,9]]+["DEMO-extra"]}
    raise KeyError(mode)

def check_rows(rows,key,allow_empty=False):
    if not isinstance(rows,list) or len(rows)>10000 or (not rows and not allow_empty):raise ValueError("记录数量无效")
    ids=[r[key] for r in rows]
    if any(not isinstance(v,str) or not v.strip() for v in ids) or len(ids)!=len(set(ids)):raise ValueError("编号须唯一且非空")

def calculate(mode,data):
    if mode=="progress":
        rows,obs=data["work_packages"],data["observations"]
        check_rows(rows,"package_id");check_rows(obs,"observation_id",True)
        if any(not isinstance(o["resolved"],bool) for o in obs):raise ValueError("resolved 必须为 true 或 false")
        progress=assess_progress(rows);quality=summarize_quality(obs)
        return {"工作包":len(progress),"待处理问题":len(quality["open_observation_ids"]),
                "落后工作包":sum(p["variance_ratio"]<0 for p in progress),"进度明细":progress,"巡检汇总":quality}
    if mode=="schedule":
        packages=data["packages"];check_rows(packages,"package_id")
        return evaluate_schedule(packages)
    if mode=="components":
        rows=data["design_elements"];check_rows(rows,"global_id")
        installed=data["verified_installed_ids"]
        if not isinstance(installed,list) or len(installed)>10000:raise ValueError("安装记录应为列表")
        return compare_as_built(rows,installed)
    raise KeyError(mode)
