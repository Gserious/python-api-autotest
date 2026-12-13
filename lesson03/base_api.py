# -*- coding: utf-8 -*-
"""
请求封装层：所有接口请求的"公共动作"只在这里写一次。

好处：加超时、加日志、加 token、改公共请求头 —— 只改这一个文件，
      所有用例自动生效，用例代码一行都不用动。
"""
import requests


class BaseApi:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def get(self, path, params=None):
        """发起 GET 请求；path 只写相对路径，如 /posts/1"""
        url = self.base_url + path
        # timeout 是生产级必备：不设的话接口挂起会把用例永远卡住
        return self.session.get(url, params=params, timeout=10)

    def post(self, path, json=None, data=None):
        """发起 POST 请求（L4 演示用）"""
        url = self.base_url + path
        return self.session.post(url, json=json, data=data, timeout=10)

    def close(self):
        self.session.close()
