"""ETL 主流程：串联 Extract -> Transform -> Load。"""

from pathlib import Path

from etl.extract import extract_csv
from etl.transform import transform
from etl.load import load_json


def run() -> None:
    base = Path(__file__).parent
    raw_path = base / "data" / "raw" / "sales.csv"
    out_path = base / "data" / "processed" / "sales_report.json"

    rows = extract_csv(raw_path)
    print(f"[Extract] 读取 {len(rows)} 条原始记录")

    cleaned = transform(rows)
    print(f"[Transform] 清洗后剩余 {len(cleaned)} 条记录")

    saved = load_json(cleaned, out_path)
    print(f"[Load] 已写入 {saved}")


if __name__ == "__main__":
    run()
