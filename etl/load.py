"""Load：把处理后的数据写入目标位置。"""

import json
from pathlib import Path
from typing import List, Dict


def load_json(records: List[Dict], out_path: str | Path) -> Path:
    """把记录写入 JSON 文件，返回输出路径。"""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    return out_path
