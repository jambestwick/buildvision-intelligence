# 建筑施工质量与进度分析系统 V1.0 操作手册



用于工程施工计划与已验收工程量核对、巡检问题汇总和设计构件编号比对。



## 1 安装与启动

Python 3.11 或以上。解压后双击 Windows start.bat，或运行 python start.py。Linux/macOS 可执行 sh start.sh。默认浏览器地址 http://127.0.0.1:8765。另一个系统同时运行时可使用 --port 8766。

独立安装：python start.py --install-dir <新的空目录> --install-only。完成后在安装目录启动。默认版只使用 Python 标准库。

## 2 业务操作

在左侧业务分析选择类型，载入模拟示例或导入 JSON。可在可视化表单修改字段、删除或添加列表记录，也可展开高级编辑修改 JSON。执行分析并保存后会产生报告。



## 3 进度与巡检

work_packages 每条包含 package_id、planned_quantity、verified_quantity；observations 包含 observation_id、severity、resolved。严重度为 low、medium、high、critical，resolved 为 true 或 false。

计算实际验收量与计划量的比例及偏差；汇总未关闭巡检问题。计划量必须为正数，工作包及问题编号唯一。

6 个工作包中 4 个低于计划，6 条巡检记录中有 4 个待处理问题。

真实运行证据：evidence_local/progress-report.json；progress-input.html；progress-result.html。



## 4 加权施工进度

packages 包含 package_id、weight、planned_fraction、verified_fraction。权重为正，完成比例取 0 至 1。

按工作包权重归一化形成总体计划与实际进度，计算总体偏差，按加权延迟排序。

计划进度约 66.43%，实际进度约 56.57%，相差约 -9.86 个百分点。

真实运行证据：evidence_local/schedule-report.json；schedule-input.html；schedule-result.html。



## 5 设计构件核对

design_elements 每条包含 global_id 和 ifc_type；verified_installed_ids 为人工核验过的安装记录编号数组。

对比设计编号和验收编号，列出匹配数、缺失和额外编号，并按 IFC 类型汇总。

10 个设计编号，7 个匹配，3 个缺失，1 个额外编号，完成率 70%。

真实运行证据：evidence_local/components-report.json；components-input.html；components-result.html。



## 历史和数据备份

进入历史记录，查询、复用、导出或删除指定报告。关停软件后备份 data/workbench.sqlite3。本地工作台只绑定 127.0.0.1。

## 使用边界

软件根据录入的记录统计，不能自动判断工程验收是否合格。扩展 IFC 文件解析器和旧 Streamlit 入口需要额外依赖，默认版使用编号清单核验。

未经现场验证，不能将模拟验收结果作为行业准确率。

## 验收截图与报告

实际截图见 GitHub Actions https://github.com/jambestwick/buildvision-intelligence/actions/runs/51871582792 的 v1.0-browser-evidence artifact。软著交付 ZIP 含截图及操作说明书 PDF。
