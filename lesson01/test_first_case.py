# -*- coding: utf-8 -*-
"""
L1：第一个接口自动化用例
用 jsonplaceholder（免费公开测试接口）练手，不需要任何公司系统。

对比你在自动化平台上的操作：
    平台上"填接口"  = 这里写 requests 的请求代码
    平台上"响应断言" = 这里写 assert 语句
    平台把这些变成了配置，这里把它们变成了代码 —— 本质一模一样。

运行方式（命令行）：
    pip install pytest requests
    cd d:\\GS\\python-auto\\lesson01
    pytest test_first_case.py -v
"""
import requests


# 每个用例 = 一个 test_ 开头的函数，pytest 自动发现并执行
# 一个用例内部的三段结构（接口自动化的标准写法）：
#   1. Arrange 准备：构造请求（url、参数、请求头）
#   2. Act    执行：发起请求
#   3. Assert 断言：校验结果是否符合预期（断言失败 = 用例失败）


def test_get_post_detail():
    """用例1：查询单篇帖子，接口返回 200 且字段正确（正向用例）"""
    # Arrange：准备请求
    url = "https://jsonplaceholder.typicode.com/posts/1"

    # Act：发起 GET 请求
    resp = requests.get(url)

    # Assert：第一层断言 —— HTTP 状态码（相当于平台上的响应码断言）
    assert resp.status_code == 200

    # 把响应体（json 字符串）解析成 Python 字典
    body = resp.json()

    # Assert：第二层断言 —— 业务字段校验
    assert body["id"] == 1
    assert body["userId"] == 1
    # 标题不为空：assert 后面跟一个条件表达式，成立则通过
    assert len(body["title"]) > 0


def test_get_post_not_exist():
    """用例2：查询不存在的帖子，返回 404（异常用例）"""
    # 用一个肯定不存在的 id=99999
    resp = requests.get("https://jsonplaceholder.typicode.com/posts/99999")

    # 异常用例的预期：接口不报错崩溃，而是返回约定的错误码 404
    assert resp.status_code == 404


def test_get_posts_by_user():
    """用例3：带查询参数的请求（相当于平台上的入参配置）"""
    # params 参数会被拼接到 url 上：/posts?userId=1
    resp = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        params={"userId": 1},
    )

    assert resp.status_code == 200
    body = resp.json()

    # 返回的是一个列表（userId=1 的所有帖子）
    # 校验1：返回的是列表类型（type() 函数取类型）
    assert isinstance(body, list)
    # 校验2：每一篇帖子的 userId 都是 1（过滤生效）
    for post in body:
        assert post["userId"] == 1

def test_get_user_detail():
    """用例5：带请求头参数的请求（相当于平台上的请求头配置）"""
    resp = requests.get(
        "https://jsonplaceholder.typicode.com/users/1",
    )

    assert resp.status_code == 200
    body5 = resp.json()
    assert body5["name"] is not None
    assert body5["name"] != ""
    assert "@" in body5["email"]


def test_get_comments_by_post():
    """用例6：带请求头参数的请求（相当于平台上的请求头配置）"""
    resp = requests.get(
        "https://jsonplaceholder.typicode.com/comments",
        params={"postId": 1}
    )
    assert resp.status_code == 200
    body6 = resp.json()
    assert len(body6) == 5
