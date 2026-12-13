# -*- coding: utf-8 -*-
"""测试数据库：用 Python 自带的 sqlite3 演示，无需安装 MySQL"""
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).parent / "test.db"


def init_db():
    """每轮测试开始前重建数据，保证用例可重复执行、互不污染"""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS member_order (
            order_id TEXT PRIMARY KEY,
            status   TEXT NOT NULL,
            card_no  TEXT
        )
    """)
    # INSERT OR REPLACE：重跑时把状态重置回 INIT（测试数据的隔离）
    conn.execute("INSERT OR REPLACE INTO member_order VALUES ('OD001', 'INIT', NULL)")
    conn.execute("INSERT OR REPLACE INTO member_order VALUES ('OD002', 'INIT', NULL)")
    conn.commit()
    conn.close()


def connect():
    return sqlite3.connect(DB_PATH)
