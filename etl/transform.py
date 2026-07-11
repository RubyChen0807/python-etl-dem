"""Transform：清洗、去重、类型转换、排序等。"""

from typing import List, Dict


def transform(rows: List[Dict[str, str]]) -> List[Dict[str, object]]:
    """清洗销售记录：去重、修正金额类型、按金额降序排序。"""
    cleaned: List[Dict[str, object]] = []
    seen = set()

    for row in rows:
        order_id = (row.get("order_id") or "").strip()
        if not order_id or order_id in seen:
            continue  # 跳过空订单号或重复记录
        seen.add(order_id)

        try:
            amount = float((row.get("amount") or "0").strip())
        except ValueError:
            amount = 0.0  # 非法金额按 0 处理

        cleaned.append(
            {
                "order_id": order_id,
                "customer": (row.get("customer") or "").strip(),
                "amount": round(amount, 2),
            }
        )

    cleaned.sort(key=lambda r: r["amount"], reverse=True)
    return cleaned
