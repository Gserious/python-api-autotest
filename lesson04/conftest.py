# -*- coding: utf-8 -*-
"""公共 fixture：数据库连接的生命周期管理"""
import pytest

from db import init_db, connect


@pytest.fixture(scope="session", autouse=True)
def setup_db():
    """整轮测试开始前初始化一次数据库（autouse=True：不用在用例参数里写，自动生效）"""
    init_db()


@pytest.fixture
def db():
    """每个用例一个独立连接，用完关闭——避免连接泄漏"""
    conn = connect()
    yield conn
    conn.close()
