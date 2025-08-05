import pandas as pd
import logging

def export_csv(df: pd.DataFrame, path: str) -> None:
    """
    将 DataFrame 导出为 CSV 文件
    """
    try:
        df.to_csv(path, index=False, encoding='utf-8-sig')
        logging.info(f"已导出文件：{path}")
    except Exception as e:
        logging.error(f"导出失败：{e}")