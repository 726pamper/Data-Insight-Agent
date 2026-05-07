\# 📊 Dynamic Data Insight Agent



这是一个基于大模型驱动的自动化数据分析与洞察 Agent 演示项目。



\## 🎯 核心逻辑 (多 Agent 协作与长链推理)

本项目包含三个协同工作的 Agent：

1\. \*\*规划 Agent (Data Analyst):\*\* 将自然语言转化为 Pandas 分析代码。

2\. \*\*执行与调试 Agent (Debugger):\*\* 在沙盒中运行代码，若遇到 Error 则触发长链推理，自动阅读报错信息并修复代码，直至成功执行。

3\. \*\*洞察 Agent (Business Strategist):\*\* 读取执行结果，生成深度商业分析报告与 Echarts 可视化代码。



\## 🚀 运行方式

```bash

pip install -r requirements.txt

python main.py

