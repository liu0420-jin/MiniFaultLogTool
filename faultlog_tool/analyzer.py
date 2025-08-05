import pandas as pd
import logging

def basic_stats(df: pd.DataFrame) -> dict:
    """
    计算基础统计信息：
    - 总条数
    - 唯一报警编号数量
    - 唯一报警内容数量
    """
    try:
        total = len(df)
        unique_codes = df['报警编号'].nunique()
        unique_messages = df['报警内容'].nunique()

        logging.info("统计分析完成")
        return {
            "总条数": total,
            "唯一报警编号数": unique_codes,
            "唯一报警内容数": unique_messages
        }

    except Exception as e:
        logging.error(f"分析失败：{e}")
        return {}

def top_alarms(df: pd.DataFrame, topn=3) -> pd.DataFrame:
    """
    返回报警内容出现频次最多的 topN 项
    """
    try:
        result = df['报警内容'].value_counts().head(topn).reset_index()
        result.columns = ['报警内容', '出现次数']
        return result
    except Exception as e:
        logging.error(f"统计 top 报警内容失败：{e}")
        return pd.DataFrame()