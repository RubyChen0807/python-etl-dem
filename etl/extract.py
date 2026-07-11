"""Extract：从数据源读取原始数据。"""

import csv
from pathlib import Path
from typing import List, Dict


def extract_csv(csv_path: str | Path) -> List[Dict[str, str]]:
    """读取 CSV 文件，返回字典列表（每行一条记录）。"""
    rows: List[Dict[str, str]] = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(dict(row))
    return rows


if __name__ == "__main__":
    sample = Path(__file__).parent.parent / "data" / "raw" / "sales.csv"
    print(extract_csv(sample))
