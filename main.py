
import logging
import os

# ========== 日志配置 ==========
os.makedirs("logs", exist_ok=True)  # 如果没有 logs 文件夹就创建
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/app.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
# ==============================

from faultlog_tool import reader, cleaner, analyzer, exporter

if __name__ == "__main__":
    df = reader.read_log("data/sample_log.csv")
    df_clean = cleaner.clean_log(df)

    # 分析
    stats = analyzer.basic_stats(df_clean)
    top_df = analyzer.top_alarms(df_clean, topn=2)

    # 打印分析结果
    print("基础统计信息：", stats)
    print("\n最常见报警内容 Top 2：")
    print(top_df)

    # 导出清洗后日志
    exporter.export_csv(df_clean, "data/cleaned_log.csv")

    # 导出分析结果
    exporter.export_csv(top_df, "data/top_alarms.csv")