# 接口自动化测试框架（pytest + requests）

基于 pytest + requests 的接口自动化测试项目，用于个人学习与面试演示。

## 技术栈

| 组件 | 用途 |
|---|---|
| pytest | 用例管理、参数化、fixture |
| requests | 接口请求封装 |
| PyYAML | 测试数据与代码分离（数据驱动） |
| sqlite3 | 数据库断言演示（生产用 pymysql 连 MySQL） |
| pytest-html / allure-pytest | 可视化测试报告 |
| Jenkins / GitHub Actions | 持续集成（待接入） |

## 项目结构

```
python-auto/
├── lesson01/            # requests + pytest 基础用例
├── lesson02/            # 参数化 parametrize + fixture 前后置
├── lesson03/            # 四层框架：conftest / base_api / yaml数据 / 用例层
│   ├── conftest.py      # 公共 fixture（域名、会话）
│   ├── base_api.py      # 请求封装（统一 header、超时）
│   ├── data/            # yaml 测试数据
│   └── test_post_api.py
├── lesson04/            # 数据库断言：响应断言 + DB 状态校验
│   ├── conftest.py      # DB 连接生命周期管理
│   ├── mock_service.py  # 模拟被测系统（两种行为演示）
│   ├── db.py            # SQLite 初始化与连接
│   └── test_member_order.py
└── requirements.txt     # 依赖清单
```

## 核心设计

1. **四层分层**：配置层（conftest）/ 请求层（base_api）/ 数据层（yaml）/ 用例层，改环境只动一处、加用例只改数据。
2. **双层断言**：响应码断言 + DB 状态断言——模拟"接口返回成功但订单状态未翻转"的场景，验证光看响应发现不了的问题。
3. **数据驱动**：测试数据放 yaml，`@pytest.mark.parametrize` 加 `ids` 让报告显示中文用例名。

## 运行方式

```bash
pip install -r requirements.txt
pytest lesson01 lesson02 lesson03 lesson04 -v
```

生成报告：

```bash
pytest lesson01 lesson02 lesson03 lesson04 --alluredir=./allure-results --clean-alluredir
allure serve ./allure-results
```
