### 第 2 周：Python 工程化 + FastAPI

**核心认知：FastAPI 就是 Python 版的 Spring Boot——更轻量、更现代。你的 Spring Boot 经验 100% 可迁移。**

**2026 年现状：FastAPI 是目前 Python Web 框架的事实标准（最新版 0.131+）。**  核心优势：基于 Starlette 的异步性能（单进程轻松处理万级并发）、Pydantic V2 数据验证（比 V1 快 5-50 倍）、自动生成 OpenAPI/Swagger 文档、类型提示驱动开发。虽然没有"1.0"版本号，但已被 Netflix、Uber、Microsoft 等企业在生产环境大规模使用，稳定性毋庸置疑。安装：`pip install fastapi uvicorn[standard]`。

**核心资源：**

| 资源                  | 链接                                   | 用途                                                  |
| ----------------------- | ---------------------------------------- | ------------------------------------------------------- |
| FastAPI 官方文档      | `https://fastapi.tiangolo.com/zh/`                                       | 主线教程。中文版质量极好，按顺序看"教程-用户指南"部分 |
| B 站 FastAPI 快速入门 | B 站搜索"FastAPI 教程"，选播放量最高的 | 不想读文档时看视频辅助                                |

| 天数    | 内容                                           | FastAPI 官方文档对应章节  | 和 Spring Boot 的对应                                         |
| --------- | ------------------------------------------------ | --------------------------- | --------------------------------------------------------------- |
| Day 1-2 | 路由/路径参数/查询参数                         | 教程-用户指南 第 1-4 节   | `@GetMapping` → `@app.get()`                                                          |
| Day 3-4 | 请求体/Pydantic 模型                           | 教程-用户指南 第 5-7 节   | `@RequestBody` + Bean Validation → Pydantic 的 BaseModel                   |
| Day 5   | 依赖注入/中间件                                | 教程-用户指南 第 28-30 节 | Spring 的 `@Autowired` → FastAPI 的 `Depends()`                                     |
| Day 6   | 异常处理/数据库连接                            | 教程-用户指南 第 24-25 节 | SQLAlchemy 连接 MySQL——和你的 MyBatis 一样是 ORM            |
| Day 7   | 用 FastAPI 重写你 Spring Boot 项目里的一个接口 | —                        | 把你春雪食品项目的"消费流水查询接口"用 FastAPI+MySQL 重写一遍 |

**学习方法：**

- FastAPI 官方文档是中文的，写得非常好，以文档为主线
- 每看完一节，就在本地跑通代码。FastAPI 自带 Swagger（`/docs`），写完就能在浏览器测试
- 第 7 天的练习是核心——不是为了替换，是为了让你感受到：同样的业务逻辑，用 Python 写和用 Java 写的差异

**检验标准：**   用 FastAPI 写一个带数据库的 CRUD API，包含参数校验、异常处理和 Swagger 文档。能用 Postman 调通所有接口。
