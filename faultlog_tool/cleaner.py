import pandas as pd
import logging

def clean_log(df: pd.DataFrame) -> pd.DataFrame:
    """
    对日志数据进行基础清洗：
    - 删除空值或空字符串
    - 去除空格
    - 统一时间格式
    """
    try:
        # 第一步：删除包含 NaN 的关键行
        df = df.dropna(subset=['时间戳', '报警编号', '报警内容']).copy()

        # 去除字符串空格
        for col in ['报警编号', '报警内容']:
            df[col] = df[col].astype(str).str.strip()

        # 删除空字符串
        df = df[(df['报警编号'] != '') & (df['报警内容'] != '')].copy()

        # 标准化时间格式
        df['时间戳'] = pd.to_datetime(df['时间戳'], errors='coerce')
        df = df.dropna(subset=['时间戳']).copy()

        logging.info("数据清洗完成")
        return df

    except Exception as e:
        logging.error(f"清洗失败：{e}")
        return pd.DataFrame()