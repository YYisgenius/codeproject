import pandas as pd

def get_initial_table_data():
    """
    Returns the skeleton of the analysis table with static columns populated.
    The 'Current Period' column is left for the analyzer to fill.
    """
    data = [
        {
            "id": "aws_yoy",
            "Indicator": "AWS YoY 增速",
            "Importance": "AMZN 最核心利润引擎的景气度",
            "Current Period Base": None, # To be filled
            "Green/Yellow/Red": "绿: ≥18%; 黄: 15-18%; 红: <15%",
            "Red Line": "连续 2 季 <15%, 且管理层解释“需求疲软”而非“供给受限/产能爬坡”"
        },
        {
            "id": "aws_op_income",
            "Indicator": "AWS 经营利润 (Segment Op Income)",
            "Importance": "反映云利润“量+价+成本”综合结果",
            "Current Period Base": None,
            "Green/Yellow/Red": "绿: 同比上升且环比不恶化; 黄: 波动; 红: 趋势性下行",
            "Red Line": "AWS 经营利润出现趋势性下行并伴随增速下台阶"
        },
        {
            "id": "na_op_income",
            "Indicator": "北美业务经营利润",
            "Importance": "电商履约效率/广告变现的结果",
            "Current Period Base": None,
            "Green/Yellow/Red": "绿: 稳定正值并改善; 黄: 波动; 红: 连续转弱",
            "Red Line": "北美经营利润连续恶化，且解释为“结构性成本上升”"
        },
        {
            "id": "intl_op_income",
            "Indicator": "国际业务经营利润",
            "Importance": "海外扩张是否在“止血”",
            "Current Period Base": None,
            "Green/Yellow/Red": "绿: 接近盈亏平衡并改善; 黄: 小幅亏损; 红: 亏损扩大",
            "Red Line": "国际亏损扩大且无明确扭转路径"
        },
        {
            "id": "ttm_ocf",
            "Indicator": "TTM 经营现金流 (OCF)",
            "Importance": "真金白银的“业务造血”",
            "Current Period Base": None,
            "Green/Yellow/Red": "绿: 同比正增长; 黄: 零增长; 红: 转负",
            "Red Line": "OCF 同比转负且持续两季"
        },
        {
            "id": "ttm_fcf",
            "Indicator": "TTM 自由现金流 (FCF)",
            "Importance": "估值“安全垫”的核心来源",
            "Current Period Base": None,
            "Green/Yellow/Red": "绿: 改善趋势; 黄: 持平; 红: 继续恶化",
            "Red Line": "在高 Capex 背景下，FCF 持续走弱且管理层未给出回收/节奏"
        },
        {
            "id": "ocf_net_income_ratio",
            "Indicator": "现金流含金量: OCF / 净利润 (TTM)",
            "Importance": "防止“利润好看但现金跟不上”",
            "Current Period Base": None,
            "Green/Yellow/Red": "绿: ≥1.2; 黄: 0.9–1.2; 红: <0.9",
            "Red Line": "跌破 0.9 且持续，说明利润质量/营运资本压力异常"
        },
        {
            "id": "roic_wacc",
            "Indicator": "资本回报: ROIC vs WACC",
            "Importance": "判断“投下去的钱”是否创造价值",
            "Current Period Base": None,
            "Green/Yellow/Red": "绿: ROIC ≥ WACC +1%; 黄: ±1%; 红: ROIC < WACC",
            "Red Line": "ROIC 连续低于 WACC (价值创造被破坏)"
        }
    ]
    return pd.DataFrame(data)
