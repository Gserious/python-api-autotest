# -*- coding: utf-8 -*-
"""
L2：参数化 + fixture —— pytest 的两个核心机制

对比你的存量经验：
    参数化 parametrize  = JMeter 的 CSV 参数集（一个接口跑 N 组数据）
    fixture             = 自动化平台上的"前置步骤/公共配置"（登录、公共请求头）

运行：
    cd d:\\GS\\python-auto
    pytest lesson02/test_parametrize_fixture.py -v
"""
from operator import and_

import pytest
import requests
import json
import sys

BASE_URL = "https://jsonplaceholder.typicode.com"

BASE_URL2 = "https://jsonplaceholder.typicode.com/users"

# ============================================================
# 一、fixture：公共的"前置准备"
# ============================================================

@pytest.fixture(scope="module")
def base_url():
    """
    scope="module"：整个 .py 文件只执行一次（适合不变的公共配置）
    用例函数只要把参数名写成 base_url，pytest 就自动把这个返回值传进来
    —— 注意：不是 import，是按"参数名"注入，这是 fixture 的核心机制
    """
    return BASE_URL

@pytest.fixture(scope="module")
def base_url_2():
    """
    scope="module"：整个 .py 文件只执行一次（适合不变的公共配置）
    用例函数只要把参数名写成 base_url，pytest 就自动把这个返回值传进来
    —— 注意：不是 import，是按"参数名"注入，这是 fixture 的核心机制
    """
    return BASE_URL2


@pytest.fixture
def session():
    """
    scope 默认是 "function"：每个用例都新建一个（适合互相隔离的会话）

    yield 之前 = 前置（setup）
    yield 之后 = 后置（teardown），用例跑完一定会执行，用来清理资源
    """
    s = requests.Session()                      # 前置：创建一个会话
    s.headers.update({"Accept": "application/json"})   # 公共请求头配一次，所有请求都带上
    yield s                                     # 把会话交给用例使用
    s.close()                                   # 后置：关闭连接（即使用例失败也会执行）


# ============================================================
# 二、参数化 parametrize：一份代码，多组数据
# ============================================================

# 每写一组数据，pytest 就生成一条独立的用例
# 列表里的每个元组 = CSV 里的一行；"post_id, expected_status" = 表头
@pytest.mark.parametrize("post_id, expected_status", [
    (1, 200),       # 正常数据1
    (2, 200),       # 正常数据2
    (50, 200),      # 边界数据（这个接口共 100 条）
    (99999, 404),   # 异常数据：不存在的 id
])
def test_post_by_id(session, base_url, post_id, expected_status):
    """参数化：4 组数据 = 4 条独立用例，报告里会显示 test_post_by_id[1-200] 这样"""
    resp = session.get(f"{base_url}/posts/{post_id}")
    body = resp.json()
    print(f"响应 JSON，post_id={post_id}:")
    print(json.dumps(body, ensure_ascii=False, indent=2))

    assert resp.status_code == expected_status

    # 只有状态码 200 时才校验字段（404 的响应体是空的，不能取 ["id"]）
    if expected_status == 200:
        assert body["id"] == post_id


# 参数化的第二种用法：只带一个参数时，写成列表即可
@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_filter_posts_by_user(session, base_url, user_id):
    """同样的过滤接口，换 3 个 userId 各跑一遍（3 条用例）"""
    resp = session.get(
        f"{base_url}/posts",
        params={"userId": user_id},
    )

    body=resp.json()
    print(f"响应 JSON，user_id={user_id}:")
    print(json.dumps(body, ensure_ascii=False, indent=2))

    assert resp.status_code == 200
    body = resp.json()
    assert isinstance(body, list)
    assert len(body) > 0
    for post in body:
        assert post["userId"] == user_id


# ============================================================
# 三、fixture 的注入是怎么生效的（重点理解）
# ============================================================
# 用例参数里的 session / base_url / post_id / expected_status 分别来自：
#   session, base_url  -> 上面定义的 fixture（按名字匹配，自动执行）
#   post_id 等         -> parametrize 提供的数据（按字符串里的名字匹配）
# pytest 在收集用例时把两边拼起来，你只要把参数名写对，其余全自动。


@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_user_detail(session, base_url_2, user_id):
    """查询用户详情"""
    resp = session.get(f"{base_url_2}/{user_id}")
    assert resp.status_code == 200
    body = resp.json()
    print(f"响应 JSON，user_id={user_id}:")
    print(json.dumps(body, ensure_ascii=False, indent=2))

    assert body["name"] is not None
    assert body["name"] != ""
    assert body["name"] != " "

    assert "@" in body["email"]
