# -*- coding: utf-8 -*-
"""
模拟"被测系统"：一个开卡接口（真实项目里这里就是 requests 调后端接口）
故意做成两种行为，用来演示：光看响应断言，发现不了落库差异。
"""
from db import connect


def open_member_card(order_id, write_db=True):
    """
    模拟开卡：返回统一的成功响应
    write_db=True  → 同时把订单状态翻转为 SUCCESS（正常）
    write_db=False → 只返回成功响应，库里状态还是 INIT（模拟回调延迟/异步未落库）
    """
    resp = {"code": 0, "msg": "success", "order_id": order_id}

    if write_db:
        conn = connect()
        conn.execute(
            "UPDATE member_order SET status='SUCCESS', card_no='C123' WHERE order_id=?",
            (order_id,),
        )
        conn.commit()
        conn.close()

    return resp
