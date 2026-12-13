# -*- coding: utf-8 -*-
"""
L3：框架分层后的用例层 —— 只写"调哪个接口 + 断言什么"

对比 lesson02：这里看不到 requests、看不到域名、看不到数据，
用例层变得极薄：所有公共东西都被封装层/配置层/数据层拿走了。

运行：
    pip install pyyaml
    pytest lesson03/test_post_api.py -v
"""
from pathlib import Path

import pytest
import yaml

# 用 Path 拼路径：不依赖你从哪个目录启动 pytest（比写死路径稳）
DATA_FILE = Path(__file__).parent / "data" / "post_cases.yaml"


def load_cases(key):
    """从 yaml 里取出某一组数据，返回字典列表"""
    with open(DATA_FILE, encoding="utf-8") as f:
        return yaml.safe_load(f)[key]


# ids= 让报告里显示中文用例名，而不是 [case0]、[case1]
@pytest.mark.parametrize(
    "case",
    load_cases("post_cases"),
    ids=lambda c: c["case_name"],
)
def test_post_by_id(api, case):
    """帖子查询：4 组数据 = 4 条用例"""
    # api 是 conftest.py 里的 fixture（按名字自动注入，这里没有 import 它）
    resp = api.get(f"/posts/{case['post_id']}")

    assert resp.status_code == case["expected_status"]
    if case["expected_status"] == 200:
        assert resp.json()["id"] == case["post_id"]


@pytest.mark.parametrize(
    "case",
    load_cases("user_cases"),
    ids=lambda c: c["case_name"],
)
def test_user_detail(api, case):
    """用户详情：3 组数据 = 3 条用例"""
    resp = api.get(f"/users/{case['user_id']}")

    assert resp.status_code == 200
    body = resp.json()
    assert body["name"]                 # 真值判断：挡住 None / "" / " "
    assert "@" in body["email"]
