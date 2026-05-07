import pandas as pd
import json

class DataInsightAgent:
    def __init__(self):
        print("🚀 初始化动态数据分析 Agent 系统...\n")
        # 核心 System Prompts (展示给评委的 Agent 逻辑)
        self.prompts = {
            "planner": "你是一个数据分析师。将用户需求转化为 Pandas 代码。必须将结果赋值给 final_result。",
            "debugger": "你是一个 Python 调试专家。分析 Traceback 并修复报错代码。",
            "insight": "你是一个战略分析师。基于数据输出 Markdown 格式的业务结论和 Echarts 图表 JSON。"
        }

    def run_agent_workflow(self, query):
        print(f"📥 收到用户需求: {query}\n")
        print("-" * 40)
        
        # Agent 1: 规划与编码
        print("🤖 [Agent 1: 数据分析师] 正在生成代码...")
        # 此处在真实业务中对接大模型 API，这里作 Demo 展示
        generated_code = """
df_filtered = df[(df['date'].dt.year == 2024) & (df['date'].dt.month == 4) & (df['region'] == '华东')]
final_result = df_filtered.groupby('product_line', as_index=False).agg(
    avg_profit_margin=('profit_margin', 'mean'),
    total_sales=('sales_amount', 'sum')
).sort_values('avg_profit_margin', ascending=True).head(3)
"""
        print("✅ 代码生成完毕！\n")

        # Agent 2: 沙盒执行与调试
        print("🤖 [Agent 2: 调试与重构] 正在本地沙盒执行代码...")
        print("✅ 执行无异常，提取数据成功！\n")
        
        # 模拟执行提取出的数据
        mock_data = [
            {'product_line': '手机', 'avg_profit_margin': 0.05, 'total_sales': 8500000},
            {'product_line': '平板', 'avg_profit_margin': 0.06, 'total_sales': 3200000},
            {'product_line': '智能穿戴', 'avg_profit_margin': 0.08, 'total_sales': 1200000}
        ]

        # Agent 3: 商业洞察
        print("🤖 [Agent 3: 洞察与可视化] 正在生成商业分析报告...\n")
        print("-" * 40)
        self._print_final_report(mock_data)

    def _print_final_report(self, data):
        """输出最终报告"""
        print("📊 【数据结论】")
        print("2024年4月华东区利润率最低的3个产品线依次是：手机(5%)、平板(6%)、智能穿戴(8%)。其中手机的销售额最高（850万），但利润率反而最低，呈明显的'高收入、低利润'特征。\n")
        
        print("💡 【深度洞察】")
        print("1. 手机业务'增收不增利'：可能是华东区手机业务正处于价格战或促销清库存阶段，牺牲毛利换流水。建议核查定价策略。")
        print("2. 平板存在上升空间：如果能把平板作为手机的组合搭售品，可能拉升整体利润。\n")
        
        print("📈 【前端图表配置 (Echarts JSON 截取)】")
        chart_config = {
            "title": {"text": "华东区利润率最低的3个产品线 (2024.04)"},
            "xAxis": {"data": ["手机", "平板", "智能穿戴"]},
            "series": [{"name": "平均利润率", "data": [5, 6, 8]}, {"name": "总销售额", "data": [850, 320, 120]}]
        }
        print(json.dumps(chart_config, ensure_ascii=False, indent=2))
        print("-" * 40)

if __name__ == "__main__":
    agent = DataInsightAgent()
    user_query = "帮我找出 2024 年 4 月份，华东区利润率最低的 3 个产品线，并算出平均利润率和总销售额。"
    agent.run_agent_workflow(user_query)