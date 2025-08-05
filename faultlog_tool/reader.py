# faultlog_tool/reader.py

import pandas as pd
import logging

def read_log(filepath):
    """
    从指定路径读取故障日志CSV文件。

    参数:
        filepath (str): CSV文件路径

    返回:
        pd.DataFrame: 读取后的数据
    """
    try:
        df = pd.read_csv(filepath)
        logging.info(f"成功读取日志文件：{filepath}，共 {len(df)} 行")
        return df
    except UnicodeDecodeError:
        logging.warning("UTF-8 解码失败，尝试使用 GBK 解码...")
        try:
            df = pd.read_csv(filepath, encoding="gbk")
            logging.info(f"使用 GBK 成功读取日志文件：{filepath}，共 {len(df)} 行")
            return df
        except Exception as e2:
            logging.error(f"再次读取失败：{e2}")
            return pd.DataFrame()
    except FileNotFoundError:
        logging.error(f"文件未找到：{filepath}")
        return pd.DataFrame()
    except Exception as e:
        logging.error(f"读取日志文件失败：{e}")
        return pd.DataFrame()
