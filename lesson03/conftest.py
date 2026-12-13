# -*- coding: utf-8 -*-
"""
conftest.py —— pytest 的"公共配置层"（pytest 会自动加载，无需 import）

规则：
  1. 文件名必须叫 conftest.py，pytest 自动发现
  2. 放在哪个目录，就对哪个目录（及其子目录）的用例生效
     —— 想对整个项目生效，就放项目根目录
  3. 用例参数名和这里 fixture 函数名一致，即自动注入（L2 学过的机制）

这就是上一课留的设计题答案：域名、会话这种公共东西，放这里，
不要在用例文件里重复定义 BASE_URL / BASE_URL2。
"""
import pytest

from lesson03.base_api import BaseApi

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="module")
def api():
    """每个 .py 文件共用一个请求对象（会话复用，省连接开销）"""
    client = BaseApi(BASE_URL)
    yield client                 # 交给用例使用
    client.close()               # 文件内所有用例跑完后清理


