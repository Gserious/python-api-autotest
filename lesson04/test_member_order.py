# -*- coding: utf-8 -*-
"""
L4：数据库断言 —— 响应断言 + DB 断言双层

运行：
    pytest lesson04/test_member_order.py -v
"""
import allure

from db import connect
from mock_service import open_member_card


def query_order(db, order_id):
    """查库辅助函数：返回 (status, card_no) 元组"""
    cursor = db.execute(
        "SELECT status, card_no FROM member_order WHERE order_id=?", (order_id,)
    )
    return cursor.fetchone()


@allure.feature("会员模块")
@allure.story("开卡状态同步")
@allure.title("开卡成功-响应与DB双层断言")
def test_open_card_success(db):
    """正常场景：响应成功 + 订单状态翻转为支付成功 + 卡号落库"""
    # Act：调被测接口
    resp = open_member_card("OD001")

    # 第一层：响应断言（你在平台上配的响应断言）
    assert resp["code"] == 0
    assert resp["order_id"] == "OD001"

    # 第二层：DB 断言（你在平台上配的数据库断言）—— 核心差异化
    status, card_no = query_order(db, "OD001")
    assert status == "SUCCESS"      # 状态机翻转正确
    assert card_no == "C123"        # 关键字段落库正确


@allure.feature("会员模块")
@allure.story("开卡状态同步")
@allure.title("回调延迟-响应成功但DB未翻转")
def test_open_card_async_delay(db):
    """
    异常场景：响应成功，但状态没翻转（模拟三方回调延迟/未落库）
    —— 这一条就是 DB 断言存在的意义：如果只断言响应，这个 bug 100% 漏掉
    """
    resp = open_member_card("OD002", write_db=False)

    assert resp["code"] == 0        # 响应是成功的（光看这层会以为没问题）

    status, _ = query_order(db, "OD002")
    assert status == "INIT"         # DB 告诉我们状态其实没同步


# ============================================================
# 生产写法（面试说出来即可，本地无 MySQL 跑不了）：pymysql 查库
# 装：pip install pymysql
# import pymysql
# conn = pymysql.connect(host="127.0.0.1", user="root", password="xxx", database="test")
# cursor = conn.cursor()
# cursor.execute("SELECT status FROM member_order WHERE order_id=%s", ("OD001",))
# row = cursor.fetchone()   # 返回 ('SUCCESS',)
# assert row[0] == "SUCCESS"
# conn.close()
# 注意：pymysql 的占位符是 %s（不是 sqlite3 的 ?），别混用
# ============================================================
