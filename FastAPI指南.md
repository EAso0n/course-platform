# FastAPI指南

## 一、FastAPI

#### 入门案例

**示例：**

**from fastapi import FastAPI**            #`FastAPI` 是一个为你的 API 提供了所有功能的 Python 类。

**app = FastAPI()**       		#创建FastAPI实例，所有 API 的主要交互对象

 **@app.get("/")**       #创建一个**路径操作装饰器**，「路径」指的是 URL 中从第一个 `/`​ 起的后半部分，也叫「端点」或「路由」，开发 API 时，「路径」是用来分离「关注点」和「资源」的主要手段。  
**async def root():			#** 定义一个**路径操作函数，** 每当 **FastAPI** 接收一个使用 `GET`​ 方法访问 URL「`/`​」的请求时这个函数会被调用。  
    **return {"message": "Hello World"}**

运行程序后，控制台输入 **fastapi dev 文件名.py**

**浏览器访问** [http://127.0.0.1:8000](http://127.0.0.1:8000/)

**交互式 API 文档**：[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)自动生成的交互式 API 文档（由 [Swagger UI](https://github.com/swagger-api/swagger-ui)提供）

**可选的 API 文档**：[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

**原始的 OpenAPI 模式**：FastAPI 自动生成了包含所有 API 描述的 JSON（模式）[http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json)

 **@app.get("/")  操作「操作」指的是一种 HTTP「方法」。包括post get delete put等**

- `POST`：创建数据。
- `GET`：读取数据。
- `PUT`：更新数据。
- `DELETE`：删除数据。

  `@app.get("/")`​ 告诉 **FastAPI** 在它下方的函数负责处理如下访问请求：

  - 请求路径为 `/`
  - 使用 `get` 操作

#### 路径参数

1. **可以使用与 Python 字符串格式化相同的语法声明路径“参数”或“变量”  （f-string，%）**
2. **from fastapi import FastAPI**

   **app = FastAPI()**

    **@app.get("/items/{item_id}")      
   async def read_item(item_id):
       return {"item_id": item_id}**

   **路径参数** **​`item_id`​**​ **的值会作为参数** **​`item_id`​**​ **传递给你的函数，URL 传来的一定是字符串**  
   运行示例并访问 http://127.0.0.1:8000/items/foo        {"item_id":"foo"}
3. **声明路径参数的类型**

   from fastapi import FastAPI

   app = FastAPI()

   @app.get("/items/{item_id}")  
   async def read_item(item_id: int):    #把 `item_id`​ 的类型声明为 `int`。类型声明将为函数提供错误检查、代码补全等编辑器支持。  
       return {"item_id": item_id}

   运行示例并访问 [http://127.0.0.1:8000/items/3](http://127.0.0.1:8000/items/3)     {"item_id":3}  

   函数接收并返回的值是 `3`​（ `int`​），不是 `"3"`​（`str`​）。**FastAPI** 通过类型声明自动进行请求的解析，将http请求的字符串转换。
4. 定义的顺序很重要

   比如要使用 `/users/me`​ 获取当前用户的数据。然后还要使用 `/users/{user_id}`​，通过用户 ID 获取指定用户的数据。由于***路径操作***​**是按顺序依次运行的**，因此，一定要在 `/users/{user_id}`​ 之前声明 `/users/me`​否则，`/users/{user_id}`​ 将匹配 `/users/me`​，FastAPI 会**认为**正在接收值为 `"me"`​ 的 `user_id`​ 参数。  
   **不能重复定义一个路径操作**：由于路径首先匹配，始终会使用第一个定义的。
5. **预设值使用枚举类进行路径参数的校验**

   导入 `Enum`​ 并创建继承自 `str`​ 和 `Enum` 的子类。

   通过从 `str`​ 继承，API 文档就能把值的类型定义为**字符串**，并且能正确渲染

   ‍

   from enum import Enum

   from fastapi import FastAPI

   class ModelName(str, Enum):  
       alexnet = "alexnet"  
       resnet = "resnet"  
       lenet = "lenet"

   app = FastAPI()

   @app.get("/models/{model_name}")  
   async def get_model(model_name: ModelName):  
       if model_name is ModelName.alexnet:  
           return {"model_name": model_name, "message": "Deep Learning FTW!"}

       if model_name.value == "lenet":  
           return {"model_name": model_name, "message": "LeCNN all the images"}

       return {"model_name": model_name, "message": "Have some residuals"}
6. **包含路径的路径参数：使用路径转换器，Starlette 的选项声明包含路径的路径参数 /files/{file_path:path}，** 数名为 `file_path`​，**结尾部分的**  **​`:path`​**​  说明该参数应匹配路径。  
     

   包含 `/home/johndoe/myfile.txt`​ 的路径参数要以斜杠（`/`）开头。

   本例中的 URL 是 `/files//home/johndoe/myfile.txt`​。注意，`files`​ 和 `home`​ 之间要使用双斜杠（`//`）。

   ‍

   from fastapi import FastAPI

   app = FastAPI()

   @app.get("/files/{file_path:path}")  
   async def read_file(file_path: str):  
       return {"file_path": file_path}

‍

#### 查询参数

1. **定义：查询参数就是 URL 里**  **​`?`​** ​ **后面那一串** **​`key=value`​**​，**函数参数里没出现在路径中的，自动就是查询参数。**

   @app.get("/users/{user_id}")          # user_id 在路径里 → 路径参数  
   async def get_user(user_id: int,      # ← 路径参数（在 URL 路径中定义了）  
                      page: int = 1,     # ← 查询参数（路径里没有，自动识别）  
                      size: int = 10):   # ← 查询参数  
       return {"user_id": user_id, "page": page, "size": size}
2. **查询参数没有默认值就必填**
3. **类型注解本身就完成了校验和转换**，查询参数传过来都是字符串，但 FastAPI 能自动转：都能正确转为布尔值

   @app.get("/items/")  
   async def list_items(in_stock: bool = False):  
       return {"in_stock": in_stock}

   |访问|`in_stock`的值|
   | ------| ----------|
   |`/items/`|`False`|
   |`/items/?in_stock=true`|`True`|
   |`/items/?in_stock=1`|`True`|
   |`/items/?in_stock=yes`|`True`|
   |`/items/?in_stock=false`|`False`|
   |`/items/?in_stock=0`|`False`|
4. **Optional 类型:**​`Optional[X]`​ 本质就是 `Union[X, None]`​。意思是：这个变量要么是 `X`​ 类型，要么是 `None`。  
     

   from typing import Optional, Union

   以下三种写法完全等价

   x: Optional[int]  
   x: Union[int, None]

   新写法 (3.10+)

   X: int | None \= None     #不用import  
     

   |写法|语义|使用场景|
   | ------| ---------------------------| -----------------------------|
   |`x: int`|必填，必须是整数|必须有意义的值|
   |`x: int = 0`|可选，默认 0，必须是整数|有合理默认值的参数|
   |`x: int = None`|可选，但类型声明不够严格|不推荐，检查器会报警|
   |`x: Optional[int] = None`|可选，可以是整数或 None|标准写法，表达"可空"|
   |`x: int \| None = None`|与上一行完全等价（3.10+）|新项目推荐|
   |`x: Optional[int]`|必填，但可以是 None|很少用，前端必须显式传 null|

   from typing import Optional

   @app.get("/users/")  
   async def get_users(name: Optional[str] = None):   # 既可选，又可以为 None  
       if name:  
           return {"filtered_by": name}  
       return {"all_users": True}

#### Pydantic 模型（数据校验）

1. **Pydantic 模型就是定义字段长什么样、是什么类型、有什么约束，然后自动帮你校验和转换数据。**
2. **三个作用：数据校验，类型转换，结果转化**  
     

   from pydantic import BaseModel

   class Book(BaseModel):  
       title: str  
       author: str  
       price: float  
       year: int | None = None  
       tags: list[str] = []  
     

   |你写的|Pydantic 自动做的|
   | --------| --------------------------------------------------------------|
   |`title: str`|必须是字符串，不传或类型不对就报错，并告诉你哪个字段出了问题|
   |`price: float`|必须是浮点数，传`"29.99"`​字符串会自动转成`29.99`|
   |`year: int \| None = None`|可以不传，不传就是`None`；传了就必须是整数|
   |`tags: list[str]`|必须是字符串组成的列表，默认空列表|

   book = Book(title="FastAPI 入门", author="张三", price="39.9")  
   print(book.price)       # 39.9（float，不是字符串 "39.9"）  
   print(type(book.price)) # <class 'float'>  
     
   传字符串 `"39.9"`​，Pydantic 自动帮你转成 `float`​。路由里 `book_id: int`​ 把 URL 字符串转成 `int` 是同样的道理。

   book = Book(title="FastAPI 入门", author="张三", price=39.9)

   转成字典

   print(book.model_dump())   # {'title': 'FastAPI 入门', 'author': '张三', 'price': 39.9, ...}

   转成 JSON 字符串

   print(book.model_dump_json())  # '{"title":"FastAPI 入门",...}'

   点语法访问，编辑器有自动补全

   print(book.title)  # IDE 输入 book. 会弹出 title、author、price、year、tags

#### 请求体Request Body

1. **请求体是客户端发送给 API 的数据（JSON），在 FastAPI 中用 Pydantic 模型来定义结构，框架自动完成校验、转换和文档生成。常见于 POST、PUT、PATCH 请求。**
2. **请求体 + 路径参数 + 查询参数，三者混合**  
   @app.put("/items/{item_id}")  
   async def update_item(  
       item_id: int,              # ← 在路径 {} 中 → 路径参数  
       item: Item,                # ← 是 Pydantic 模型 → 请求体  
       force: bool = False,       # ← 都不是 → 查询参数  
   ):  
       return {"item_id": item_id, "force": force, "item": item}
3. |你在函数里写的|FastAPI 的判断|
   | --------------------------| ----------------|
   |参数名在路径`{}`里|→ 路径参数|
   |参数类型是 Pydantic 模型|→ 请求体|
   |以上都不是|→ 查询参数|

#### 参数校验

1. **类型注解只能管"是不是这种类型"，现在要用** **​`Query`​**​ **给查询参数加上"值的约束"——长度够不够、大小合不合理、格式对不对。**
2. **​`Query`​**​ **的基本作用：给查询参数附加校验规则**

   from fastapi import FastAPI, Query

   app = FastAPI()

   @app.get("/items/")  
   async def list_items(  
       q: str | None = Query(default=None, min_length=3, max_length=50),  
   ):  
       return {"q": q}
3. ‍

   |参数|作用|
   | ------| ----------------------------------------------|
   |`min_length`|最小长度|
   |`max_length`|最大长度|
   |`pattern`|正则表达式匹配（Pydantic v2 中替代了旧的`regex`）|
   |`description`|在 Swagger 文档里显示的参数说明|
   |`deprecated=True`|标记为"已废弃"，文档里会灰显|
4. **查询参数的数值校验用** **​`Query`​**​ **，路径参数的数值校验用** **​`Path`​**​ **，两者参数一模一样**

   from fastapi import Path

   @app.get("/items/{item_id}")  
   async def get_item(  
       item_id: int = Path(gt=0, le=1000),   # 必须大于 0 且小于等于 1000  
       q: str | None = Query(default=None, min_length=3),  
   ):  
       return {"item_id": item_id, "q": q}  
     

   |参数|含义|数学符号|
   | ------| ----------| ----------|
   |`gt`|大于|`> `|
   |`ge`|大于等于|`>=`|
   |`lt`|小于|`<`|
   |`le`|小于等于|`<=`|
5. **没有默认值的参数必须排在有默认值的参数前面**
6. ##### **​`Query`​**​ **的进阶用法：列表参数和别名**

   **接收多个同名参数（列表）**   
   @app.get("/items/")  
   async def list_items(  
       tags: list[str] | None = Query(default=None),  
   ):  
       return {"tags": tags}  
   访问 `/items/?tags=python&tags=fastapi&tags=web`​，`tags`​ 就是 `["python", "fastapi", "web"]`​。  
   **参数别名**  
   @app.get("/items/")  
   async def list_items(  
       q: str | None = Query(default=None, alias="search-query"),  
   ):  
       return {"q": q}  
   客户端用 `?search-query=hello`​ 访问，但函数内部用 `q` 这个变量名——当查询参数名是 Python 关键字或带连字符时很有用
7. **​`Field`​**​ **就是 Pydantic 版的** **​`Query`​**​  **/**  **​`Path`​**​ **：给模型字段加校验约束、默认值和元信息。**

   |工具|作用对象|在哪声明|
   | ------| -------------------| ----------------|
   |`Query`|查询参数|函数参数里|
   |`Path`|路径参数|函数参数里|
   |`Field`|Pydantic 模型字段|类的字段定义里|

   class Item(BaseModel):  
       name: str = Field(  
           ...,                          # ① 必填标记（Pydantic v2 也可省略）  
           min_length=1,  
           max_length=50,  
           pattern="^[a-zA-Z\u4e00-\u9fa5]",  # ② 正则  
           default="未命名",              # ③ 默认值（和 ... 二选一）  
           description="商品名称",         # ④ 文档说明  
           examples=["Switch", "PS5"],    # ⑤ 示例值，显示在 /docs  
       )  
       tags: list[str] = Field(  
           default_factory=list,         # ⑥ 可变默认值必须用这个  
           max_length=10,                # 列表最多 10 个元素  
       )  
     

   |参数|作用|关键点|
   | ----------------| ------------------------| ------------------------------------|
   |`...`（省略号）|标记"必填，没有默认值"|没有默认值时用，表示"必须传"|
   |`default=值`|设置默认值|和`...`互斥|
   |`default_factory`|用函数生成可变默认值|列表、字典这类不能直接`= []`​，必须用`default_factory=list`|
   |`min_length`​/`max_length`|字符串或列表长度|字符串管字符数，列表管元素个数|
   |`pattern`|正则校验|Pydantic v2 用`pattern`​，v1 用`regex`|
   |`gt`​/`ge`​/`lt`​/`le`|数值大小|和`Query`​、`Path`一样|
   |`description`|字段说明|显示在`/docs`文档里|
   |`examples`|示例值|Swagger 里会展示|
8. 可变默认值，**默认值是"可变的"（list、dict、set）就用** **​`default_factory`​**​ **，是"不可变的"（int、str、None、tuple）直接写** **​`default`​**​ **或**  **​`= 值`​**。  
     

   ❌ 错误：所有实例共享同一个列表（Python 的经典陷阱）

   class Bad(BaseModel):  
       tags: list[str] = []              # Pydantic 直接报错，不让你这么写

   ✅ 正确：用 default_factory 每次新建一个空列表

   class Good(BaseModel):  
       tags: list[str] = Field(default_factory=list)

   ✅ 正确：固定值可以直接写 default

   class Good2(BaseModel):  
       status: str = Field(default="draft")   # 不可变值，直接写没问题
9. **​`return`​**​ **后面的**  **​`{}`​** ​ **，FastAPI 看到你返回字典，就帮你转成 JSON，FastAPI 拿到你返回的字典后，会自动用** **​`jsonable_encoder`​**​ **把它转成 JSON，塞进 HTTP 响应体返回给客户端。所以你写** **​`return {...}`​** ​ **，客户端浏览器收到的就是 JSON 数据。**

   返回字符串 → 客户端收到 "hello"（仍是 JSON 里的字符串）

   @app.get("/str")  
   async def return_str():  
       return "hello"

   返回列表 → 客户端收到 [1, 2, 3]

   @app.get("/list")  
   async def return_list():  
       return [1, 2, 3]

   返回 Pydantic 模型 → 自动转 JSON

   @app.get("/model")  
   async def return_model():  
       return Book(title="测试", price=29.9)   # 你练习里写的 PetCreate 也一样

   返回字典（最常用）

   @app.get("/dict")  
   async def return_dict():  
       return {"message": "hello"}  
   返回 Pydantic 模型时，FastAPI 会自动调 `model_dump()`​ 转成字典再转 JSON，效果和手写 `return book.model_dump()` 一样。

#### Response Model

1. **控制返回给客户端的数据形状，返回的数据里哪些字段该给客户端看，哪些该藏起来。**
2. **输入模型和输出模型分离，定义两个模型，一个管接收，一个管返回，用** **​`response_model`​**​ **声明返回的形状，FastAPI 做的事：拿到你 return 的对象，按** **​`response_model=UserOut`​**​ **的字段列表过滤，只保留** **​`UserOut`​**​ **里有的字段，多出来的全部丢弃。**

   class UserIn(BaseModel):  
       username: str  
       password: str  
       email: str

   class UserOut(BaseModel):  
       username: str  
       email: str          # 注意：没有 password 字段

   @app.post("/users/", response_model=UserOut)  
   async def create_user(user: UserIn):  
       return user         # 返回的是 UserIn（含密码），但 FastAPI 按 UserOut 过滤，`password` 被 FastAPI 自动剥离
3. **return返回的东西和 response_model 不一样也没关系，**​**​`response_model`​**​ **的核心价值**：**不管你内部 return 什么，对外只暴露声明的形状**。

   @app.get("/users/{user_id}", response_model=UserOut)  
   async def get_user(user_id: int):  
       # 返回一个字典，FastAPI 也会按 UserOut 过滤  
       return {  
           "username": "john",  
           "password": "不应该出现",    # 会被过滤掉  
           "email": "john@x.com",  
           "extra_field": "也会被过滤",  # 会被过滤掉  
       }
4. **response_model 的精细控制，在同一模型基础上临时排除或包含某些字段：**   
     

   |参数|作用|例子|
   | ------| ----------------------------------------------| ------|
   |`response_model_exclude`|排除指定字段|`{"secret_code"}`|
   |`response_model_include`|只包含指定字段|`{"name", "price"}`|
   |`response_model_exclude_unset`|不返回未传值的字段（只返回客户端实际传了的）|`True`|
   |`response_model_exclude_defaults`|不返回等于默认值的字段|`True`|
   |`response_model_exclude_none`|不返回值为`None`的字段|`True`|

   class Item(BaseModel):  
       name: str  
       price: float  
       description: str | None = None  
       secret_code: str        # 内部编码，不想返回

   @app.get("/items/{item_id}", response_model=Item, response_model_exclude={"secret_code"})  
   async def get_item(item_id: int):  
       return {"name": "Switch", "price": 299.9, "secret_code": "INT-001"}
5. **一个实体多个模型**  
     

   class UserBase(BaseModel):  
       username: str  
       email: str

   class UserCreate(UserBase):     # 创建时用，接收密码  
       password: str

   class UserOut(UserBase):        # 返回时用，不含密码  
       id: int

   class UserInDB(UserBase):       # 存数据库时用，含哈希密码  
       hashed_password: str  
     
   @app.post("/users/", response_model=UserOut)  
   async def create_user(user: UserCreate):  
       # 把明文密码哈希，存进数据库（假装有数据库）  
       hashed = hash_password(user.password)  
       db_user = UserInDB(  
           username=user.username,  
           email=user.email,  
           hashed_password=hashed,  
           id=1,  
       )  
       return db_user     # 返回 UserInDB，但 response_model=UserOut 过滤掉 hashed_password

#### get\put\post\delete区分

1. **核心区分标准：这个请求是"取数据"还是"改数据"。取数据用 GET,改数据(创建、修改、删除)用 POST/PUT/DELETE。**
2. **GET:读取数据,不改服务器状态**

   **GET 的特征**:

   - 参数都放在 URL 里(查询参数 `?key=value`、路径参数)
   - **没有请求体**,你不能用 GET 传一个 JSON 对象
   - 安全语义:同样的 GET 请求发十次,结果一样,服务器数据不变
   - 可以被缓存、可以被浏览器收藏夹保存、可以被搜索引擎抓取
   - URL 长度有浏览器限制(通常 2KB\~8KB),别用 GET 传大段数据
3. **POST:创建数据,或触发"会改变状态"的动作**

   **POST 的特征**:

   - 数据放在请求体里(JSON、表单、文件),不放在 URL
   - 服务器状态会改变(新增了数据)
   - 同样的 POST 发十次,可能创建出十条记录(所以浏览器会提示"重新提交表单?")
   - 不缓存、不收藏、不抓取
   - 没有长度限制,适合传大量数据
4. |方法|语义|幂等?|典型场景|FastAPI 写法|
   | ------| ----------| -----------| --------------------------| --------------|
   |**GET**|读取|✅ 幂等|查列表、查详情、搜索|`@app.get()`|
   |**POST**|创建|❌ 不幂等|新建资源、提交表单、登录|`@app.post()`|
   |**PUT**|整体替换|✅ 幂等|更新整个资源(覆盖式)|`@app.put()`|
   |**DELETE**|删除|✅ 幂等|删除资源|`@app.delete()`|

   **幂等"是关键概念**:发一次和发十次效果一样,叫幂等。GET 查十次数据不变(幂等),POST 建十次会多出十条记录(不幂等),DELETE 删十次和删一次效果一样(幂等)。
5. **操作单个资源时,路径带**  **​`{pet_id}`​** ​ **;操作集合(创建、查列表)时,路径是**  **​`/pets/`​**
6. ###### 查列表 —— GET,不改数据

   @app.get("/pets/")  
   async def list_pets(): ...

   ###### 查详情 —— GET,不改数据

   @app.get("/pets/{pet_id}")  
   async def get_pet(pet_id: int): ...

   ###### 创建 —— POST,数据放请求体

   @app.post("/pets/")  
   async def create_pet(pet: PetCreate): ...

   ###### 整体更新 —— PUT,数据放请求体,指定 ID

   @app.put("/pets/{pet_id}")  
   async def update_pet(pet_id: int, pet: PetCreate): ...

   ###### 删除 —— DELETE,通常不需要请求体

   @app.delete("/pets/{pet_id}")  
   async def delete_pet(pet_id: int): ...
7. **原则:搜索条件能放进 URL 就用 GET(可缓存、可收藏),结构太复杂放不下才用 POST。**
8. **PUT:整体替换,客户端要传所有字段(没传的字段会被清空),PATCH:局部更新,只传要改的字段(没传的保持不变),实际项目里 PATCH 比 PUT 更常用,因为前端通常只想改一两个字段,不想把整个对象重新传一遍。FastAPI 支持**  **​`@app.patch()`​** ​ **。**
9. **凡是涉及密码、敏感数据、会改变服务器状态的,一律用 POST,不要用 GET**。**登录绝对不要用 GET,账号密码会暴露在 URL 里,还会被浏览器历史记录、服务器日志留存**
10. - **这个请求会改变服务器上的数据吗?**

      - 不会 → GET
      - 会 → POST / PUT / PATCH / DELETE
    - **数据放哪?**

      - 放 URL(查询参数、路径参数)→ GET
      - 放请求体(JSON)→ POST / PUT / PATCH

#### Body进阶

1. **在请求体里嵌入单个值（Body 的核心用途），想让** **​`查询参数`​**​ **也放在 JSON 请求体里，而不是 URL 上，就要用** **​`Body()`​** ​ **，**​**​`Body()`​** ​ **的作用：告诉 FastAPI"这个参数虽然是个普通类型，但也要从请求体里读"** 。

   from fastapi import Body

   @app.put("/items/{item_id}")  
   async def update_item(  
       item_id: int,  
       item: Item,  
       importance: int = Body(),       # ← Body() 强制它成为请求体的一部分  
   ):  
       return {"item_id": item_id, "item": item, "importance": importance}
2. **Body 嵌入层级控制（embed），只有一个请求体参数时（一个请求里多个请求体参数，** FastAPI 会用**参数名作为 JSON 顶层 key** 来区分 **），FastAPI 默认不包装，直接把模型字段作为 JSON 顶层。但有时你想要它被包一层：，什么时候需要** **​`embed=True`​**​ **？当你想让 JSON 结构更明确、或前端约定了要带参数名作为 key 时。**   
     

   class Item(BaseModel):  
       name: str  
       price: float

   默认行为：不包装

   @app.put("/items/{item_id}")  
   async def update_item(item_id: int, item: Item):  
       ...

   客户端发: {"name": "Switch", "price": 299.9}

   用 embed=True：强制包装一层

   @app.put("/items2/{item_id}")  
   async def update_item2(item_id: int, item: Item = Body(embed=True)):  
       ...

   客户端发: {"item": {"name": "Switch", "price": 299.9}}
3. **Examples —— 给文档加示例三种方式**  
   方式一：写在字段旁边        → 每个字段单独给示例  
   方式二：写在模型类内部       → 整个模型一次性给一个完整示例  
   方式三：写在路由函数参数上   → 不动模型，在接口这一层临时给示例  
     

   |场景|用哪个|
   | --------------------------------------------| ------------|
   |只想给一两个字段加示例|方式一：`Field(examples=[...])`|
   |想给整个模型配一份完整示例，且所有接口共用|方式二：`model_config`|
   |同一个模型在不同接口里要配不同示例|方式三：`Annotated + Body`|
4. **方式一：在 Field 里加**  
   class Item(BaseModel):  
       name: str = Field(examples=["Switch"])  
       price: float = Field(examples=[299.9])
5. **方式二：写在模型类里（model_config）,我不想每个字段单独写示例，我想直接写一个完整的 JSON 示例贴在模型上**  
   class Item(BaseModel):  
       model_config = {  
           "json_schema_extra": {  
               "examples": [  
                   {  
                       "name": "Switch",  
                       "price": 299.9,  
                       "description": "游戏主机"  
                   }  
               ]  
           }  
       }  
       name: str  
       price: float  
       description: str | None = None  
   ​**​`model_config`​**​ **是什么？这个字典里的所有配置，都是针对"整个模型"的,每个模型类都能写的一个特殊配置字典。你往里面放键值对**  
   ​**​`json_schema_extra`​**​ **是什么？FastAPI 会自动把你的 Pydantic 模型转成一份 JSON Schema（就是**  **​`/docs`​**​ **里展示的那个接口数据结构说明）。**​**​`json_schema_extra`​**​ **的意思是："在自动生成的 Schema 基础上，我再额外塞点东西进去"。**   
   ​**​`examples`​**​ **是什么？它是一个列表，每个元素是一个完整的 JSON 示例**
6. **方式三：写在路由参数上（Annotated + Body）:我不想改模型本身，只想在某个具体接口上临时给个示例**  
     

   ###### 接口一：创建宠物，示例是一只猫

   @app.post("/pets/")  
   async def create_pet(  
       pet: Annotated[PetCreate, Body(  
           examples=[{"name": "小橘", "age": 3, "type": "cat"}]  
       )]  
   ):  
       return pet

   ###### 接口二：更新宠物，示例是一只狗

   @app.put("/pets/{pet_id}")  
   async def update_pet(  
       pet_id: int,  
       pet: Annotated[PetCreate, Body(  
           examples=[{"name": "大黄", "age": 5, "type": "dog"}]  
       )]  
   ):  
       return pet

   **​`Annotated`​**​ **在这里干什么？作用是"把一个类型和额外信息绑在一起"：**   
     

   ###### 普通类型注解

   pet: PetCreate

   ###### 用 Annotated 绑定额外信息

   pet: Annotated[PetCreate, Body(examples=[...])]

‍

#### 错误处理（单个接口出错怎么办）

1. **HTTPException：**​**​`HTTPException`​**​ **是 FastAPI 提供的标准异常，抛出它会直接中断函数执行，返回一个带状态码和详情的 HTTP 错误响应。**

   from fastapi import HTTPException

   pets_db = {1: {"name": "小橘"}, 2: {"name": "大黄"}}

   @app.get("/pets/{pet_id}")  
   async def get_pet(pet_id: int):  
    **if pet_id not in pets_db:
           raise HTTPException(status_code=404, detail="宠物不存在")**   
       return pets_db[pet_id]

   **响应体里的** **​`detail`​**​ **字段就是你的错误信息。FastAPI 自动把它包成标准格式。**​**​`detail`​**​ **可以放任意内容**，不只是字符串：  
     
   raise HTTPException(  
       status_code=404,  
       detail={  
           "error": "not_found",  
           "message": "宠物不存在",  
           "pet_id": pet_id,  
           "suggestion": "请检查 ID 是否正确"  
       }  
   )
2. **raise 和 return 的区别**

   - `return`：正常返回，函数结束
   - `raise`​：抛出异常，函数**立即中断**，后面的代码全部跳过
3. **自定义异常 + 异常处理器，定义自己的业务异常类，用统一的处理器拦截。**

     
   class PetNotFound(Exception):  
       def __init__(self, pet_id: int):  
           self.pet_id = pet_id  
     
     

   from fastapi import Request  
   from fastapi.responses import JSONResponse

   @app.exception_handler(PetNotFound)  
   async def pet_not_found_handler(request: Request, exc: PetNotFound):  
       return JSONResponse(  
           status_code=404,  
           content={  
               "error": "pet_not_found",  
               "message": f"ID 为 {exc.pet_id} 的宠物不存在",  
               "path": str(request.url)  
           }  
       )

   @app.get("/pets/{pet_id}")  
   async def get_pet(pet_id: int):  
       if pet_id not in pets_db:  
           raise PetNotFound(pet_id)       # 不用再写状态码和 JSON 格式了  
       return pets_db[pet_id]

   {  
       "error": "pet_not_found",  
       "message": "ID 为 999 的宠物不存在",  
       "path": "http://127.0.0.1:8000/pets/999"  
   }
4. **覆盖默认异常处理器**

   **改 422 校验错误的格式**

   当请求体校验失败时，FastAPI 默认返回的 422 错误格式比较"技术化"，前端不好用。你可以覆盖它：  
     

   from fastapi.exceptions import RequestValidationError  
   from fastapi.encoders import jsonable_encoder

   @app.exception_handler(RequestValidationError)  
   async def validation_exception_handler(request: Request, exc: RequestValidationError):  
       return JSONResponse(  
           status_code=422,  
           content={  
               "code": 422,  
               "error": "参数校验失败",  
               "details": exc.errors(),       # 原始的错误详情  
               "body": exc.body               # 客户端发来的原始数据  
           }  
       )

#### 常用 HTTP 状态码速查

|状态码|含义|什么时候用|
| --------| ------------| ------------------------------------|
|200|成功|正常返回|
|201|已创建|POST 创建资源成功|
|400|请求错误|参数格式对但逻辑不对（如密码太弱）|
|401|未认证|没登录或 token 失效|
|403|无权限|登录了但没权限操作|
|404|找不到|资源不存在|
|409|冲突|资源已存在、状态冲突（如重复领养）|
|422|校验失败|Pydantic 类型/约束校验不过|
|500|服务器错误|代码 bug、数据库挂了|

#### Middleware & CORS：在所有请求前后统一做处理（中间件和跨域）

**中间件 = 所有请求进来时先过一遍你的代码，出去时再过一遍。CORS = 用中间件在响应头里告诉浏览器"允许跨域"。**

1. **中间件**  
     

   import time  
   from fastapi import FastAPI, Request

   app = FastAPI()

   @app.middleware("http")  
   async def add_time(request: Request, call_next):  
       start = time.time()  
       response = await call_next(request)  
       duration = time.time() - start  
       response.headers["X-Time"] = str(duration)  
       return response
2.  **@app.middleware("http")：装饰器**作用就是"把下面这个函数注册到 FastAPI 的中间件列表里，所有请求都要经过他，`"http"` 这个参数表示这是处理 HTTP 请求的中间件
3. **async def add_time(request: Request, call_next):**

   -1.定义了一个**异步函数**叫 `add_time`​，普通函数（`def`​）和异步函数（`async def`​）。异步函数里可以用 `await`​ 关键字**等待**某个操作完成，等待期间不卡住整个程序，可以去干别的事。FastAPI 本身是异步框架，中间件也要异步  
   -2.**​`request`​**​ **是一个变量名，**​**​`Request`​**​ **是它的类型。这个对象里装着当前请求的所有信息，理解为快递包裹，包含全部信息**  
     

   |属性|含义|例子|
   | ------| --------------| ----------|
   |`request.method`|HTTP 方法|`GET`​、`POST`|
   |`request.url`|完整 URL|[http://localhost:8000/pets/1](http://localhost:8000/pets/1)|
   |`request.url.path`|URL 路径部分|`/pets/1`|
   |`request.headers`|请求头|`{user-agent:Chrome, ...}`|
   |`request.client.host`|客户端 IP|`127.0.0.1;`<br />|

   -3.**​`call_next`​**​ 它是一个**函数**。意思是"调用下一步"，我不处理这个请求

   下一步"可能是：

   - 另一个中间件（如果你添加了多个中间件）
   - 或者最终是你写的接口函数（比如 `async def get_pet(...)`）
4. **response = await call_next(request)：**   
   ​**​`await`​**​ — 等待下一步处理完，`await`​ 是 Python 异步的专用关键字，意思是"**等待这个操作完成，在此期间不阻塞**，拿到结果后再往下走  
   ​`await call_next(request)`​ 就是**暂停在这一行，等接口处理完**，拿到接口返回的 `response`​ 对象  
     
   ​**​`response`​**​  **— 拿到接口返回的响应对象**

   接口执行完后，返回的东西被包成一个 `response` 对象。这个对象包含：

   - `response.status_code` — 状态码（200、404 等）
   - `response.headers` — 响应头（一个类似字典的东西，可以往里加键值对）
   - `response.body` — 响应体（接口返回的 JSON 数据）
5. **response.headers["X-Time"] = str(duration)：**   
     

   `response.headers` — 响应头

   HTTP 协议里，响应分成两部分：​**响应头**​（headers）和​**响应体**（body）。

   响应头是一堆 `键: 值`​ 对，告诉客户端一些元信息。比如 `content-type: application/json` 告诉客户端"我返回的是 JSON 格式"。

   `response.headers`​ 在代码里就像一个​**字典**（dict），你可以往里面添加键值对。  
     

   `"X-Time"` — 自定义的响应头名

   以 `X-`​ 开头的头是约定俗成的"自定义头"，不是 HTTP 标准规定的，是开发者自己加的。你写 `X-Time`​、`X-Request-ID`​、`X-Anything`​ 都可以，只要以 `X-` 开头。

   这行的效果是：在响应头里加一条 `X-Time: 0.0032`，客户端在浏览器开发者工具里就能看到。
6. **return response：把"加工过"的响应对象返回。FastAPI 拿到它后，作为 HTTP 响应发给客户端**
7. **多个中间件的执行顺序**  
     

   @app.middleware("http")  
   async def middleware_A(request, call_next):  
       print("A 前半段")  
       response = await call_next(request)  
       print("A 后半段")  
       return response

   @app.middleware("http")  
   async def middleware_B(request, call_next):  
       print("B 前半段")  
       response = await call_next(request)  
       print("B 后半段")  
       return response

   B 前半段  
   A 前半段  
   （接口执行）  
   A 后半段  
   B 后半段

   **后注册（写在文件后面的）的中间件在外面，最先接触请求**。

   **记忆方法：先注册的 A 被"包"在里面，后注册的 B "包"在外面。请求从外往里进（B→A→接口），响应从里往外出（接口→A→B）。**
8. **跨域（CORS）**

   浏览器规定了​**同源策略**：

   - 如果你在 A 楼里贴一张纸条，派人送到 A 楼的另一个房间——没问题（同源）
   - 如果你在 A 楼里贴一张纸条，派人送到 B 楼——门卫会说："等一下，A 楼和 B 楼不是同一个地方，我先问问 B 楼允不允许"  
      **"源"（origin）** 由三部分组成,三部分**完全一样**才算"同源"

     |组成部分|例子|
     | ---------------| --------------|
     |协议|`http://`​或`https://`|
     |域名（或 IP）|`localhost`​或`example.com`|
     |端口|`:3000`​、`:8000`​、`:80`|
9. ‍

   from fastapi.middleware.cors import CORSMiddleware

   app.add_middleware(  
       CORSMiddleware,  
       allow_origins=["http://localhost:3000"],  # 允许来自 3000 端口的请求  
       allow_credentials=True,                     # 允许带 Cookie 一起发  
       allow_methods=[" *"],                        # 允许什么 GET/POST 等方法*  
       *allow_headers=["* "],                        # 允许什么请求头  
   )
10. **from fastapi.middleware.cors import CORSMiddleware:** 导入 CORS 中间件。`CORSMiddleware` 是 FastAPI 已经帮你写好的一个中间件类，你不用自己写跨域逻辑，直接用就行。
11. **app.add_middleware(...):**​`add_middleware`​ 是 FastAPI 提供的方法，用来**添加一个中间件**。和 `@app.middleware("http")`​ 的效果一样，只是写法不同——**自己的中间件**用装饰器 `@app.middleware`​，**FastAPI 内置的中间件**用 `app.add_middleware`。
12. **allow_origins=["http://localhost:3000"]:** "我允许来自 [http://localhost:3000](http://localhost:3000) 的前端访问我"。如果写成 `["*"]`，意思是"不管谁来我都允许",多个逗号分隔
13. **allow_credentials=True：**

    `credentials`​ 是"凭证"的意思——Cookie、`Authorization` 头（你在后面学 JWT 时会用到）都属于凭证。

    设成 `True`​，就是告诉浏览器"前端可以带 Cookie 一起发请求"，**如果设为** **​`True`​**​ **，**​**​`allow_origins`​**​ **就不能写**  **​`["*"]`​** ​ **，** 必须写具体的域名
14. **allow_methods=["*"]：**

    `methods`​ 就是 HTTP 方法——`GET`​、`POST`​、`PUT`​、`DELETE` 等。

    `["*"]` 表示所有方法都允许。你也可以只开放某几个：
15. **allow_headers=["*"]：**

    `headers`​ 就是请求头。前端可能在请求头里加各种自定义信息（比如 `Authorization` 放 token）。

    `["*"]` 表示什么请求头都允许。

#### 依赖注入 \= 把重复的准备逻辑抽出来，哪个接口需要就"注入"给它

1. **​`Depends`​**​ — 从 `fastapi` 导入的一个特殊类。把它包在一个函数外面传给 FastAPI，这个参数的值，不是从客户端直接传的。你要先调这个函数，把函数的返回值作为这个参数的值。  
     

   from fastapi import Depends

   这就是一个依赖函数——普通函数，返回字典

   def common_pagination(skip: int = 0, limit: int = 10):  
       return {"skip": skip, "limit": limit}

   接口里用 Depends 注入

   @app.get("/items/")  
   async def list_items(pagination: dict = Depends(common_pagination)):  
       return pagination

   @app.get("/users/")  
   async def list_users(pagination: dict = Depends(common_pagination)):  
       return pagination  
     

   FastAPI 对依赖函数的参数处理方式，和接口函数的参数处理方式​**完全一致**：

   - 有类型注解 → 自动校验
   - 有默认值 → 可选
   - 可以用 `Query(docs=...)` 加校验

   **依赖函数本身的参数，也是从请求里自动提取的**。这就形成了一个链条：  
   客户端传 ?skip=5&limit=20  
           ↓  
   FastAPI 解析出 skip=5, limit=10(默认值)  
           ↓  
   传给 common_pagination(skip=5, limit=10)  
           ↓  
   返回 {"skip": 5, "limit": 10}  
           ↓  
   赋给 pagination
2. **返回一个类或Pydantic 模型**

   class Pagination:  
       def __init__(self, skip: int = 0, limit: int = 10):  
           self.skip = skip  
           self.limit = limit

   def common_pagination(skip: int = 0, limit: int = 10) -> Pagination:  
       return Pagination(skip=skip, limit=limit)

   @app.get("/items/")  
   async def list_items(p: Pagination = Depends(common_pagination)):  
       return {"skip": p.skip, "limit": p.limit}       # p. 有自动补全
3. **类本身直接作为依赖**  
   不写中间的函数，直接把类当成依赖：

   class Pagination:  
       def __init__(self, skip: int = 0, limit: int = 10):  
           self.skip = skip  
           self.limit = limit

   @app.get("/items/")  
   async def list_items(p: Pagination = Depends(Pagination)):  
       return {"skip": p.skip, "limit": p.limit}  
     

   `Depends(Pagination)`​ 里的 `Pagination`​ 是一个​**类名**，不是函数。

   FastAPI 看到 `Depends(一个类)`，会这样做：

   1. 创建这个类的实例：`Pagination(skip=..., limit=...)`
   2. 构造函数 `__init__`​ 的参数（`skip`​, `limit`）自动从查询参数里提取
   3. 把创建出来的实例赋给 `p`
4. **依赖可以依赖另一个依赖（嵌套依赖）**   
   **同一个请求内，同一个依赖只执行一次。**  如果 A 依赖 B，C 也依赖 B，B 只被调一次，结果缓存起来复用。这避免了对同一件事（比如获取当前用户）重复查询。  
     

   最底层的依赖：读取公共查询参数

   def common_query(q: str | None = None):  
       return {"q": q}

   上层的依赖：依赖 common_query，并加上分页逻辑

   def common_pagination(  
       query: dict = Depends(common_query),  # ← 依赖里引用依赖  
       skip: int = 0,  
       limit: int = 10,  
   ):  
       return {"q": query["q"], "skip": skip, "limit": limit}

   接口只依赖最上层

   @app.get("/items/")  
   async def list_items(params: dict = Depends(common_pagination)):  
       return params
5. **小结**  
     

   |概念|一句话|
   | --------------| ----------------------------------------------------|
   |`Depends`|告诉 FastAPI "这个参数的值，先调这个函数/类来获取"|
   |函数作为依赖|函数参数自动从请求里提取，返回值注入给接口|
   |类作为依赖|FastAPI 自动创建实例，构造函数参数自动提取|
   |嵌套依赖|一个依赖可以声明它也需要另一个依赖，链式解析|
   |单次缓存|同一个请求内，同一个依赖只执行一次|
6. **yield依赖**

   1. **​`yield`​**​ **之前的代码在接口执行前跑（准备资源），**​**​`yield`​**​ **之后的代码在接口执行后跑（清理资源）** 。yield：交出值，函数暂停，接口执行完后再从暂停处继续
   2. def get_db():  
          db = connect_to_database()     # ① 打开连接  
          try:  
              yield db                    # ② 交给接口（在这里暂停）  
          finally:  
              db.close()                  # ③ 接口执行完后自动执行这里，关闭连接
   3. |步骤|代码|时机|
      | ------| ------| --------------------------------------------|
      |①|`db = connect_to_database()`|请求进来，依赖开始执行|
      |②|`yield db`|把`db`​注入给接口，依赖在这里​**暂停**，等接口执行|
      |③|`db.close()`|接口返回响应后，依赖​**恢复执行**，执行清理代码|
   4. 【return 依赖】  
      请求进来 → 执行依赖 (return db) → 依赖结束 → 接口执行 → 响应返回  
                                          ↑ 依赖已退出，没法清理

      【yield 依赖】  
      请求进来 → 执行依赖 (yield db) → 接口执行 → 响应返回 → 恢复依赖 → 执行清理 → 依赖结束  
                                          ↑ 依赖在暂停中                              ↑ 这时候才结束
   5. ###### 标准模板：yield 必须包在 try-finally 里

      def get_db():  
          db = open_connection()  
          try:  
              yield db           # 正常情况走这  
          finally:  
              db.close()         # 不管接口正常返回还是抛异常，这行都执行

      ###### 更完整的模板：区分正常和异常

      def get_db():  
          db = open_connection()  
          try:  
              yield db  
          except Exception:  
              db.rollback()      # 接口出错时回滚事务  
              raise              # 重新抛出异常，让异常处理器能收到  
          finally:  
              db.close()         # 无论正常或异常，都关闭连接

#### Security：依赖注入实战，保护api

1. **密码哈希：直接用 bcrypt**

   1. 安装依赖：pip install bcrypt pyjwt python-multipart  
        

      |包|替代谁|用途|
      | ------| ----------------------| --------------------|
      |`bcrypt`|替代`passlib`|密码哈希和验证|
      |`pyjwt`|替代`python-jose`|JWT 令牌签发与验证|
      |`python-multipart`|FastAPI 表单解析所需|登录接口用`OAuth2PasswordRequestForm`需要它|
   2. import bcrypt

      def hash_password(password: str) -> str:  
          """把明文密码变成哈希，存数据库用"""  
          salt = bcrypt.gensalt()                          # 生成随机"盐"  
          hashed = bcrypt.hashpw(password.encode("utf-8"), salt)   # 加盐哈希  
          return hashed.decode("utf-8")                    # bytes 转字符串，方便存

      def verify_password(plain: str, hashed: str) -> bool:  
          """验证用户输入的密码和数据库里的哈希是否匹配"""  
          return bcrypt.checkpw(  
              plain.encode("utf-8"),  
              hashed.encode("utf-8")  
          )  
      h1 = hash_password("123456")  
      h2 = hash_password("123456")  
      print(h1)  # $2b$12$...每次不一样  
      print(h2)  # $2b$12$...和上面不同  
      print(verify_password("123456", h1))  # True  
      print(verify_password("wrong", h1))   # False
   3. `bcrypt.gensalt()` — 生成随机"盐"。

      盐是什么？假设两个人密码都是 `"123456"`​，如果直接哈希，两个人的哈希值一模一样，黑客一眼就知道"这两个人是同一个密码"。加盐就是给每个密码掺一把**随机数**再哈希——同一个密码，不同盐，结果完全不同。gensalt 就是生成这把随机数。

      `password.encode("utf-8")`​ — bcrypt 只处理字节（bytes），不接受字符串。`.encode("utf-8")`​ 把 `"123456"`​ 转成 `b"123456"`​。哈希结果是字节，`.decode("utf-8")` 转回字符串，方便存数据库。

      `bcrypt.checkpw(...)` — 内部逻辑是"把明文用同一个盐重新哈希一遍，比对结果"。所以不需要你手动提取盐，bcrypt 把盐嵌在哈希值里了。
2. **JWT 令牌：登录后发一张"通行证"**

   1. **标准做法是：登录成功 → 服务端签发一个 JWT 令牌 → 客户端存起来 → 后续请求带上这个令牌 → 服务端验证令牌有效**
   2. JWT 的结构：JWT 是一串用 `.`​ 分隔的字符串，分三部分  
      **eyJhbGciOi...  .  eyJzdWIiOi...  .  SflKxwRJ...
         头部           载荷（数据）        签名**  
        

      |部分|内容|作用|
      | ------| ------------------------------------| ------------------------------------|
      |头部|{"alg": "HS256"}|告诉服务端用什么算法验证签名|
      |载荷|{"sub": "john", "exp": 1712345678}|存放用户标识和过期时间|
      |签名|用密钥对前两部分算出的哈希|防止篡改——任何修改都会让签名失效|
   3. **JWT 令牌——用 PyJWT**  
        

      import jwt  
      from datetime import datetime, timedelta, timezone

      SECRET_KEY = "change-me-in-production"    # 生产环境用环境变量，别硬编码  
      ALGORITHM = "HS256"  
      ACCESS_TOKEN_EXPIRE_MINUTES = 30

      def create_access_token(data: dict) -> str:  
          """签发 JWT 令牌"""  
          to_encode = data.copy()  
          expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)  
          to_encode.update({"exp": expire})  
          return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

      def verify_access_token(token: str) -> dict | None:  
          """验证 JWT 令牌，有效返回载荷，无效返回 None"""  
          try:  
              payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])  
              return payload  
          except jwt.InvalidTokenError:    # PyJWT 的异常基类，覆盖过期、签名错误等所有情况  
              return None
   4. `data.copy()` — 复制一份传入的数据，避免修改原始字典
   5. `datetime.now(timezone.utc)` — 获取当前 UTC 时间。UTC 是世界标准时间，避免时区混乱
   6. `timedelta(minutes=30)` — 表示"30 分钟"的时间间隔
   7. `to_encode.update({"exp": expire})`​ — 把过期时间塞进数据里，`exp` 是 JWT 标准字段名
   8. `jwt.encode(...)`​ — 用 `SECRET_KEY` 对数据签名，生成最终的令牌字符串
   9. `jwt.decode(token, SECRET_KEY, ...)` 做的事：

      - 用 `SECRET_KEY` 验证签名
      - 检查 `exp` 是否过期
   10. 如果都通过，返回载荷里的数据
3. **用依赖注入封装"获取当前用户"**   
     

   from fastapi import FastAPI, Depends, HTTPException  
   from fastapi.security import OAuth2PasswordBearer

   app = FastAPI()

   ###### OAuth2PasswordBearer 自动从请求头里提取 token

   oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

   ###### 模拟用户数据库

   fake_users_db = {  
       "john": {  
           "username": "john",  
           "hashed_password": pwd_context.hash("secret"),  # 假装已存好的哈希  
       }  
   }

   ###### 核心依赖：获取当前用户

   async def get_current_user(token: str = Depends(oauth2_scheme)):  
       # ① 从请求头拿到 token  
       # ② 验证 token 是否有效  
       try:  
           payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])  
           username: str = payload.get("sub")  
           if username is None:  
               raise HTTPException(status_code=401, detail="令牌无效")  
       except JWTError:  
           raise HTTPException(status_code=401, detail="令牌无效或已过期")

       # ③ 从数据库查出用户  
       user = fake_users_db.get(username)  
       if user is None:  
           raise HTTPException(status_code=401, detail="用户不存在")

       return user   # ④ 返回用户对象，注入给接口

   ###### 需要登录的接口，只需加一行 Depends

   @app.get("/users/me")  
   async def read_current_user(current_user: dict = Depends(get_current_user)):  
       return current_user

   1. **​`OAuth2PasswordBearer(tokenUrl="token")`​** ​ **是什么**

      这是一个 FastAPI 内置的工具，告诉 FastAPI："从请求头 `Authorization: Bearer xxx`​ 里提取 `xxx`​ 作为 token"。  
      前端登录后拿到 token，后续每个请求带上这个头：FastAPI 看到这个头，`OAuth2PasswordBearer`​ 自动提取 `eyJhbGciOi...`​ 这部分，传给 `get_current_user`​ 的 `token` 参数。
4. **​`OAuth2PasswordRequestForm`​**

   这是 FastAPI 提供的表单数据模型。登录时客户端用 `application/x-www-form-urlencoded`​ 格式（不是 JSON）发送：username\=john&password\=secret

   1. **​`Depends()`​** ​ **为什么没参数**async def login(form_data: OAuth2PasswordRequestForm = Depends()):  
      ​`Depends()`​ 没传参数时，FastAPI 会自动识别 `form_data`​ 的类型 `OAuth2PasswordRequestForm`​，然后创建它的实例。等价于 `Depends(OAuth2PasswordRequestForm)`。这是 FastAPI 的语法糖。
   2. import bcrypt  
      import jwt  
      from datetime import datetime, timedelta, timezone  
      from fastapi import FastAPI, Depends, HTTPException  
      from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

      app = FastAPI()

      ###### ===== 配置 =====

      SECRET_KEY = "change-me-in-production"  
      ALGORITHM = "HS256"  
      ACCESS_TOKEN_EXPIRE_MINUTES = 30

      ###### ===== 密码工具 =====

      def hash_password(password: str) -> str:  
          salt = bcrypt.gensalt()  
          return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")

      def verify_password(plain: str, hashed: str) -> bool:  
          return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))

      ###### ===== JWT 工具 =====

      def create_access_token(data: dict) -> str:  
          to_encode = data.copy()  
          expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)  
          to_encode.update({"exp": expire})  
          return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

      def verify_access_token(token: str) -> dict | None:  
          try:  
              return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])  
          except jwt.InvalidTokenError:  
              return None

      ###### ===== 安全依赖 =====

      oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

      async def get_current_user(token: str = Depends(oauth2_scheme)):  
          payload = verify_access_token(token)  
          if payload is None:  
              raise HTTPException(status_code=401, detail="令牌无效或已过期")

          username = payload.get("sub")  
          if username is None:  
              raise HTTPException(status_code=401, detail="令牌无效")

          user = fake_users_db.get(username)  
          if user is None:  
              raise HTTPException(status_code=401, detail="用户不存在")

          return user

      ###### ===== 模拟数据库 =====

      fake_users_db = {  
          "john": {  
              "username": "john",  
              "hashed_password": hash_password("secret"),  
          }  
      }

      ###### ===== 登录接口 =====

      @app.post("/token")  
      async def login(form_data: OAuth2PasswordRequestForm = Depends()):  
          user = fake_users_db.get(form_data.username)  
          if not user or not verify_password(form_data.password, user["hashed_password"]):  
              raise HTTPException(status_code=401, detail="用户名或密码错误")

          token = create_access_token(data={"sub": user["username"]})  
          return {"access_token": token, "token_type": "bearer"}

      ###### ===== 受保护接口 =====

      @app.get("/users/me")  
      async def read_current_user(current_user: dict = Depends(get_current_user)):  
          return {"username": current_user["username"]}

#### SQL Databases：数据库

1. **sqlite**  
     

   ||MySQL|SQLite|
   | ------------| ------------------------------------| --------------------------------|
   |是什么|一个独立的服务程序，监听 3306 端口|一个`.db`文件，程序直接读写|
   |需要安装吗|需要装 MySQL Server|Python 自带，不需要装任何东西|
   |连接方式|通过网络连`localhost:3306`|直接打开文件`pets.db`|
   |适合场景|生产环境、高并发|开发学习、小型项目、嵌入式应用|
2. **pip install sqlalchemy:**

   SQLAlchemy 是 Python 里最成熟的 ORM（对象关系映射）框架。ORM 是什么？

   **没有 ORM 时**：你写原始 SQL 字符串，手动拼接、手动防注入：**有 ORM 时**：你用 Python 类和对象来操作数据库，SQLAlchemy 帮你翻译成 SQL：
3. from fastapi import FastAPI, Depends, HTTPException  
   from sqlalchemy import create_engine, Column, Integer, String  
   from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase  
   from pydantic import BaseModel, Field

   ###### ==================== 一、数据库核心配置 ====================

   ###### SQLite 连接串：sqlite:///  +  文件路径

   ###### ./pets.db 意思是"当前目录下的 pets.db 文件"

   DATABASE_URL = "sqlite:///./pets.db"

   ###### 引擎 —— 数据库的总入口，管理连接池

   ###### check_same_thread=False 是 SQLite 特有的配置：

   ###### FastAPI 可能在不同线程里用同一个连接，SQLite 默认不允许

   ###### 加上这个参数就允许了

   engine = create_engine(  
       DATABASE_URL,  
       connect_args={"check_same_thread": False},  
   )

   ###### SessionLocal —— 一个工厂函数

   ###### 每调一次 SessionLocal()，就生成一个独立的数据库会话

   ###### autocommit=False：不自动提交，你手动调 db.commit()

   ###### autoflush=False：不自动刷新，你手动控制何时同步

   ###### bind=engine：告诉这个工厂"用上面创建的引擎"

   SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

   ###### Base —— 所有数据库表模型的基类

   ###### 继承它，SQLAlchemy 就知道"这个类的子类对应数据库里的一张表"

   class Base(DeclarativeBase):  
       pass

   ###### ==================== 二、数据库表模型（SQLAlchemy Model） ====================

   class Pet(Base):  
       """这个类对应数据库里的 pets 表"""  
       __**tablename__**  = "pets"      # 表名

       # 字段定义  
       id = Column(Integer, primary_key=True, autoincrement=True, index=True)  
       name = Column(String(50), nullable=False)  
       age = Column(Integer, nullable=False)  
       type = Column(String(20), nullable=False)

   1. `primary_key=True` — 主键，唯一标识每一行，自动建索引
   2. `index=True` — 单独建索引，加速按这个字段查询
   3. `nullable=False` — 不允许 NULL

   ###### ==================== 三、Pydantic 模型（API 的数据形状） ====================

   class PetCreate(BaseModel):  
       """创建或更新宠物时，客户端传过来的数据形状"""  
       name: str = Field(min_length=1, max_length=50, examples=["小橘"])  
       age: int = Field(ge=0, le=30, examples=[3])  
       type: str = Field(examples=["cat"])

   class PetOut(PetCreate):  
       """返回给客户端的数据形状 —— 比 PetCreate 多一个数据库生成的 id"""  
       id: int

       # 这个配置是关键：  
       # Pydantic 默认只能从字典或 JSON 读取数据  
       # from_attributes=True 让它也能从对象的属性读取  
       # 这样 SQLAlchemy 对象可以直接转成 Pydantic 对象  
       model_config = {"from_attributes": True}

   ###### ==================== 四、依赖：数据库会话管理 ====================

   def get_db():  
       """  
       每个请求调用一次，创建独立的数据库会话。  
       请求结束时自动关闭，不会泄漏连接。

       这就是之前学的 yield 依赖：  
         yield db 之前 → 请求进来，开会话  
         yield db 之后 → 请求结束，关会话  
       """  
       db = SessionLocal()  
       try:  
           yield db  
       finally:  
           db.close()

   ###### ==================== 五、FastAPI 应用 + 接口 ====================

   app = FastAPI(title="宠物管理 API", description="FastAPI + SQLite 完整 CRUD 示例")

   ###### 应用启动时自动建表（表已存在则跳过）

   @app.on_event("startup")  
   def create_tables():  
       Base.metadata.create_all(bind=engine)

   ###### ==================== 创建 — POST /pets/ ====================

   @app.post("/pets/", response_model=PetOut, status_code=201)  
   def create_pet(pet: PetCreate, db: Session = Depends(get_db)):  
       """  
       创建一只宠物。  
       status_code=201 表示"资源已创建"。  
       """  
       # ① 把 Pydantic 数据转成 SQLAlchemy 对象  
       db_pet = Pet(name=pet.name, age=pet.age, type=pet.type)

       # ② 把对象加入 SQLAlchemy 的"待提交队列"（此时还没写进数据库）  
       db.add(db_pet)

       # ③ 提交事务 —— 真正执行 SQL，写入 pets.db 文件  
       db.commit()

       # ④ 刷新对象 —— 从数据库重读这条记录  
       #    因为 id 是数据库自动生成的，commit 之后才能拿到  
       db.refresh(db_pet)

       return db_pet

   ###### ==================== 查询列表 — GET /pets/ ====================

   @app.get("/pets/", response_model=list[PetOut])  
   def list_pets(  
       skip: int = 0,  
       limit: int = 10,  
       db: Session = Depends(get_db),  
   ):  
       """  
       查询宠物列表，支持分页。  
       /pets/?skip=0&limit=5   → 返回第 0 到第 4 条  
       /pets/?skip=5&limit=5   → 返回第 5 到第 9 条  
       """  
       pets = db.query(Pet).offset(skip).limit(limit).all()  
       return pets

   ###### ==================== 查询单条 — GET /pets/{pet_id} ====================

   @app.get("/pets/{pet_id}", response_model=PetOut)  
   def get_pet(pet_id: int, db: Session = Depends(get_db)):  
       """  
       根据 ID 查单只宠物。  
       找不到就返回 404。  
       """  
       pet = db.query(Pet).filter(Pet.id == pet_id).first()  
       if pet is None:  
           raise HTTPException(status_code=404, detail="宠物不存在")  
       return pet

   ###### ==================== 更新 — PUT /pets/{pet_id} ====================

   @app.put("/pets/{pet_id}", response_model=PetOut)  
   def update_pet(pet_id: int, pet_data: PetCreate, db: Session = Depends(get_db)):  
       """  
       更新宠物信息。  
       先查出旧记录，把新数据覆盖上去，再提交。  
       """  
       pet = db.query(Pet).filter(Pet.id == pet_id).first()  
       if pet is None:  
           raise HTTPException(status_code=404, detail="宠物不存在")

       # 逐个字段覆盖  
       pet.name = pet_data.name  
       pet.age = pet_data.age  
       pet.type = pet_data.type

       db.commit()  
       db.refresh(pet)  
       return pet

   ###### ==================== 删除 — DELETE /pets/{pet_id} ====================

   @app.delete("/pets/{pet_id}")  
   def delete_pet(pet_id: int, db: Session = Depends(get_db)):  
       """  
       删除宠物。  
       成功返回确认消息，找不到返回 404。  
       """  
       pet = db.query(Pet).filter(Pet.id == pet_id).first()  
       if pet is None:  
           raise HTTPException(status_code=404, detail="宠物不存在")

       db.delete(pet)  
       db.commit()  
       return {"message": f"宠物「{pet.name}」已删除"}
4. **​`db.add()`​** ​ **和** **​`db.commit()`​** ​ **为什么是两步**

   SQLAlchemy 用"工作单元"模式管理数据。`add`​ 把对象标记为"待写入"，`commit`​ 才一次性执行 SQL。两步的好处是：你可以连续 add 好几个对象，最后一并 commit，这组操作要么全成功、要么全失败。这叫**事务**。
5. **​`db.refresh()`​** ​ **为什么需要**

   建表时 `id`​ 设了 `autoincrement=True`​——id 值是 MySQL/SQLite 在 INSERT 那一刻自动生成的。`commit`​ 之后数据库里有了 id，但 Python 内存里的 `db_pet`​ 对象还没有。`refresh`​ 从数据库重新读一行，更新 Python 对象。这样 `return db_pet` 时 id 不为空。
6. **​`model_config = {"from_attributes": True}`​** 

   FastAPI 拿到你 `return db_pet`​（一个 SQLAlchemy 对象）后，要用 `response_model=PetOut`​ 过滤字段。Pydantic 默认只认识字典，不认识 SQLAlchemy 对象。`from_attributes=True` 告诉 Pydantic："它可以从对象的属性读数据"。

   没有这个配置，FastAPI 会报错找不到 `name` 字段。
7. **​`check_same_thread=False`​**

   SQLite 的设计假设是"一个连接只在一个线程里用"。FastAPI 可能在多个线程里复用同一个连接，SQLite 默认会拒绝并报错。这个参数告诉 SQLite："别检查线程，我保证不会同时写"。对于学习项目没问题，生产环境用 SQLite 才需要关注。
8. |SQLAlchemy|等价 SQL|
   | ------------| ----------|
   |`db.query(Pet).filter(Pet.id == id).first()`|`SELECT * FROM pets WHERE id = ? LIMIT 1`|
   |`db.query(Pet).offset(0).limit(10).all()`|`SELECT * FROM pets LIMIT 10 OFFSET 0`|
   |`db.delete(pet)`​+`db.commit()`|`DELETE FROM pets WHERE id = ?`|

#### Bigger Applications：多文件项目结构

1. E:\AI-Learning\1.2-FastAPI  
   │  
   ├── app  
   │   ├── __init__.py              ← 空文件  
   │   ├── main.py                  ← FastAPI 入口，组装路由  
   │   ├── database.py              ← 引擎、Session、Base、get_db  
   │   ├── models.py                ← SQLAlchemy 表模型（Pet）  
   │   ├── schemas.py               ← Pydantic 模型（PetCreate, PetOut）  
   │   ├── crud.py                  ← 数据库增删改查函数  
   │   └── routers  
   │       ├── __init__.py          ← 空文件  
   │       └── pets.py              ← 宠物相关路由（APIRouter）  
   │  
   └── pets.db                      ← SQLite 数据库文件（自动生成）
2. **​`app/database.py`​**​  **—— 只管数据库连接**  
     

   from sqlalchemy import create_engine  
   from sqlalchemy.orm import sessionmaker, DeclarativeBase

   DATABASE_URL = "sqlite:///./pets.db"

   engine = create_engine(  
       DATABASE_URL,  
       connect_args={"check_same_thread": False},  
   )

   SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

   class Base(DeclarativeBase):  
       pass

   ###### yield 依赖：每个请求拿一个独立会话

   def get_db():  
       db = SessionLocal()  
       try:  
           yield db  
       finally:  
           db.close()
3. **​`app/models.py`​**​  **—— 只管 SQLAlchemy 表结构**  
   ​`from app.database import Base`​ —— 继承同一个 `Base`​。SQLAlchemy 通过 `Base`​ 的子类发现所有表。如果不同文件各建一个 `Base`，它们互不认识，建表时只有一半的表被创建。

   from sqlalchemy import Column, Integer, String  
   from app.database import Base

   class Pet(Base):  
       **tablename** = "pets"

       id = Column(Integer, primary_key=True, autoincrement=True, index=True)  
       name = Column(String(50), nullable=False)  
       age = Column(Integer, nullable=False)  
       type = Column(String(20), nullable=False)
4. **​`app/schemas.py`​**​  **—— 只管 Pydantic 请求/响应模型**  
     

   from pydantic import BaseModel, Field

   class PetCreate(BaseModel):  
       name: str = Field(min_length=1, max_length=50, examples=["小橘"])  
       age: int = Field(ge=0, le=30, examples=[3])  
       type: str = Field(examples=["cat"])

   class PetOut(PetCreate):  
       id: int  
       model_config = {"from_attributes": True}
5. **​`app/crud.py`​**​  **—— 只管数据库增删改查**  
   接收 `db: Session`​ 和 `schemas.PetCreate`​，返回 `models.Pet`。接口层不直接写 SQLAlchemy 查询，只调 crud 函数。这样的好处是：换数据库、改查询逻辑，只改 crud.py，接口层不动。

   from sqlalchemy.orm import Session  
   from app import models, schemas

   def create_pet(db: Session, pet: schemas.PetCreate) -> models.Pet:  
       db_pet = models.Pet(name=pet.name, age=pet.age, type=pet.type)  
       db.add(db_pet)  
       db.commit()  
       db.refresh(db_pet)  
       return db_pet

   def get_pet(db: Session, pet_id: int) -> models.Pet | None:  
       return db.query(models.Pet).filter(models.Pet.id == pet_id).first()

   def list_pets(db: Session, skip: int = 0, limit: int = 10) -> list[models.Pet]:  
       return db.query(models.Pet).offset(skip).limit(limit).all()

   def update_pet(db: Session, pet_id: int, pet_data: schemas.PetCreate) -> models.Pet | None:  
       db_pet = get_pet(db, pet_id)  
       if db_pet:  
           db_pet.name = pet_data.name  
           db_pet.age = pet_data.age  
           db_pet.type = pet_data.type  
           db.commit()  
           db.refresh(db_pet)  
       return db_pet

   def delete_pet(db: Session, pet_id: int) -> models.Pet | None:  
       db_pet = get_pet(db, pet_id)  
       if db_pet:  
           db.delete(db_pet)  
           db.commit()  
       return db_pet
6. **​`app/routers/pets.py`​**​  **—— 只管路由**  
     

   from fastapi import APIRouter, Depends, HTTPException  
   from sqlalchemy.orm import Session  
   from app import crud, schemas  
   from app.database import get_db

   router = APIRouter(  
       prefix="/pets",     # 所有路由都自动加 /pets 前缀  
       tags=["pets"],      # 在 /docs 里归到 "pets" 分组  
   )

   @router.post("/", response_model=schemas.PetOut, status_code=201)  
   def create_pet(pet: schemas.PetCreate, db: Session = Depends(get_db)):  
       return crud.create_pet(db=db, pet=pet)

   @router.get("/", response_model=list[schemas.PetOut])  
   def list_pets(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):  
       return crud.list_pets(db, skip=skip, limit=limit)

   @router.get("/{pet_id}", response_model=schemas.PetOut)  
   def get_pet(pet_id: int, db: Session = Depends(get_db)):  
       db_pet = crud.get_pet(db, pet_id)  
       if db_pet is None:  
           raise HTTPException(status_code=404, detail="宠物不存在")  
       return db_pet

   @router.put("/{pet_id}", response_model=schemas.PetOut)  
   def update_pet(pet_id: int, pet: schemas.PetCreate, db: Session = Depends(get_db)):  
       db_pet = crud.update_pet(db, pet_id, pet)  
       if db_pet is None:  
           raise HTTPException(status_code=404, detail="宠物不存在")  
       return db_pet

   @router.delete("/{pet_id}")  
   def delete_pet(pet_id: int, db: Session = Depends(get_db)):  
       db_pet = crud.delete_pet(db, pet_id)  
       if db_pet is None:  
           raise HTTPException(status_code=404, detail="宠物不存在")  
       return {"message": f"宠物「{db_pet.name}」已删除"}  
     

   **​`APIRouter`​**​ **的两个关键参数**：

   - `prefix="/pets"`​ — 路由器内部写 `@router.get("/")`​ 就相当于 `@app.get("/pets/")`​。前缀统一加，不用每个路由重复写 `/pets`。
   - `tags=["pets"]`​ — `/docs` 里这些接口会归到"pets"分组下，和其他资源（比如 users）的接口分开显示。
7. **​`app/main.py`​**​  **—— 入口，组装一切**  
     

   from fastapi import FastAPI  
   from app.database import engine, Base  
   from app.routers import pets

   ###### 建表（实际项目建议用 Alembic 管理表结构，这个后面 Testing 章节讲）

   Base.metadata.create_all(bind=engine)

   app = FastAPI(title="宠物管理 API")

   ###### 挂载路由器

   app.include_router(pets.router)

   @app.get("/")  
   def root():  
       return {"message": "欢迎来到宠物管理 API"}
8. ###### 启动方式：

   方式一：从项目根目录启动，指定模块路径

   fastapi dev app.main:app

   ###### 方式二：进到 app 目录后启动

   cd app  
   fastapi dev main.py

#### Testing：测试

1. **测试的目标是：写完一次，以后每次改代码跑一条命令，所有接口自动验证，三秒钟就知道有没有改坏东西。**
2. **pip install httpx pytest**
3. 不启动服务器也能调接口：FastAPI 提供了 `TestClient`​，它直接调用你的 `app` 对象，不需要真的跑一个服务器监听端口  
     

   from fastapi.testclient import TestClient  
   from app.main import app

   client = TestClient(app)       # 把 app 包进 TestClient

   ###### 发 GET 请求

   response = client.get("/pets/")

   ###### 检查结果

   print(response.status_code)    # 200  
   print(response.json())         # [{"id": 1, "name": "小橘", ...}, ...]  
     

   `client.get()`​ 返回的 `response` 对象和 HTTP 响应一样，有：

   - `response.status_code` — 状态码
   - `response.json()` — 响应体，转成 Python 字典
   - `response.headers` — 响应头
4. **测试不能污染真实数据库，解决办法是依赖覆盖：测试时把真实的** **​`get_db`​**​ **替换成一个连接内存 SQLite 的依赖，测试结束数据自动消失。**
5. 修改 `app/database.py`​：支持切换数据库，给 `database.py` 加一个创建引擎的函数，测试时可以传不同的数据库 URL：  
     

   from sqlalchemy import create_engine  
   from sqlalchemy.orm import sessionmaker, DeclarativeBase

   DATABASE_URL = "sqlite:///./pets.db"

   def create_db_engine(url: str | None = None):  
       """创建数据库引擎，可传入不同 URL 用于测试"""  
       target_url = url or DATABASE_URL  
       kwargs = {}  
       if "sqlite" in target_url:  
           kwargs["connect_args"] = {"check_same_thread": False}  
       return create_engine(target_url, **kwargs)

   engine = create_db_engine()

   SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

   class Base(DeclarativeBase):  
       pass

   def get_db():  
       db = SessionLocal()  
       try:  
           yield db  
       finally:  
           db.close()
6. ###### 建测试文件 `app/tests/test_pets.py`

   在 `app/`​ 下新建 `tests/`​ 文件夹，里面新建 `__init__.py`​（空文件）和 `test_pets.py`：  
   app/  
   └── tests/  
       ├── __init__.py  
       └── test_pets.py
7. from fastapi.testclient import TestClient  
   import pytest  
   from sqlalchemy import create_engine  
   from sqlalchemy.orm import sessionmaker  
   from app.main import app  
   from app.database import Base, get_db, create_db_engine

   ###### ==================== 一、创建测试用的内存数据库 ====================

   TEST_DATABASE_URL = "sqlite:///:memory:"     # :memory:  = 内存数据库，只存在于本次测试

   test_engine = create_db_engine(TEST_DATABASE_URL)  
   TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

   def override_get_db():  
       """替代真实 get_db 的测试版依赖"""  
       db = TestSessionLocal()  
       try:  
           yield db  
       finally:  
           db.close()

   ###### 把 get_db 替换成测试版 —— 后续所有接口都用内存数据库

   app.dependency_overrides[get_db] = override_get_db

   ###### 创建测试客户端

   client = TestClient(app)

   ###### ==================== 二、pytest fixture：每个测试前重建数据库 ====================

   @pytest.fixture(autouse=True)  
   def setup_db():  
       """  
       每个测试函数执行前，自动：  
         1. 创建全新的空表  
         2. 测试执行  
         3. 测试结束后删掉所有表  
       保证每个测试之间互不干扰  
       """  
       Base.metadata.create_all(bind=test_engine)  
       yield  
       Base.metadata.drop_all(bind=test_engine)

   ###### ==================== 三、测试用例 ====================

   class TestCreatePet:  
       """测试创建宠物"""

       def test_create_valid_pet(self):  
           response = client.post("/pets/", json={  
               "name": "小橘",  
               "age": 3,  
               "type": "cat",  
           })  
           assert response.status_code == 201  
           data = response.json()  
           assert data["name"] == "小橘"  
           assert data["age"] == 3  
           assert data["type"] == "cat"  
           assert "id" in data                     # 数据库自动生成了 id

       def test_create_pet_without_name_returns_422(self):  
           response = client.post("/pets/", json={  
               "age": 3,  
               "type": "cat",  
           })  
           assert response.status_code == 422      # Pydantic 校验拦截

   class TestListPets:  
       """测试查询列表"""

       def test_empty_list(self):  
           response = client.get("/pets/")  
           assert response.status_code == 200  
           assert response.json() == []

       def test_list_with_data(self):  
           # 先创建两条宠物  
           client.post("/pets/", json={"name": "小橘", "age": 3, "type": "cat"})  
           client.post("/pets/", json={"name": "大黄", "age": 5, "type": "dog"})

           response = client.get("/pets/")  
           assert response.status_code == 200  
           data = response.json()  
           assert len(data) == 2  
           assert data[0]["name"] == "小橘"  
           assert data[1]["name"] == "大黄"

       def test_pagination(self):  
           # 创建 5 条宠物  
           for i in range(5):  
               client.post("/pets/", json={"name": f"宠物{i}", "age": i, "type": "cat"})

           # 只取前 2 条  
           response = client.get("/pets/?skip=0&limit=2")  
           assert response.status_code == 200  
           assert len(response.json()) == 2

           # 跳过前 2 条，取后面  
           response = client.get("/pets/?skip=2&limit=2")  
           assert response.status_code == 200  
           assert response.json()[0]["name"] == "宠物2"

   class TestGetPet:  
       """测试查询单条"""

       def test_get_existing_pet(self):  
           client.post("/pets/", json={"name": "小橘", "age": 3, "type": "cat"})  
           response = client.get("/pets/1")  
           assert response.status_code == 200  
           assert response.json()["name"] == "小橘"

       def test_get_nonexistent_pet_returns_404(self):  
           response = client.get("/pets/999")  
           assert response.status_code == 404  
           assert response.json()["detail"] == "宠物不存在"

   class TestUpdatePet:  
       """测试更新宠物"""

       def test_update_existing_pet(self):  
           client.post("/pets/", json={"name": "小橘", "age": 3, "type": "cat"})

           response = client.put("/pets/1", json={  
               "name": "大橘",  
               "age": 4,  
               "type": "cat",  
           })  
           assert response.status_code == 200  
           data = response.json()  
           assert data["name"] == "大橘"  
           assert data["age"] == 4

       def test_update_nonexistent_pet_returns_404(self):  
           response = client.put("/pets/999", json={  
               "name": "不存在",  
               "age": 1,  
               "type": "cat",  
           })  
           assert response.status_code == 404

   class TestDeletePet:  
       """测试删除宠物"""

       def test_delete_existing_pet(self):  
           client.post("/pets/", json={"name": "小橘", "age": 3, "type": "cat"})

           response = client.delete("/pets/1")  
           assert response.status_code == 200  
           # 确认真的删了  
           response = client.get("/pets/1")  
           assert response.status_code == 404

       def test_delete_nonexistent_pet_returns_404(self):  
           response = client.delete("/pets/999")  
           assert response.status_code == 404
8. **1.**  **​`sqlite:///:memory:`​** 

   SQLite 的特殊语法。`/pets.db`​ 是磁盘文件，`/:memory:` 是纯内存——数据库只在程序运行期间存在，程序结束自动消失，不留任何痕迹。测试用它天然隔离。

   **2.**  **​`app.dependency_overrides[get_db] = override_get_db`​**

   这是 FastAPI 提供的依赖覆盖机制。`dependency_overrides`​ 是一个字典，键是原始依赖函数，值是替代函数。设置之后，所有接口里的 `Depends(get_db)`​ 都会被替换成 `Depends(override_get_db)`。

   你之前学的依赖注入在这里展现了真正威力：**业务代码一行不改，只改一行覆盖配置，整个测试环境就切到内存数据库了。**

   **3.**   **​`@pytest.fixture(autouse=True)`​** 

   `fixture`​ 是 pytest 的核心理念——"测试夹具"。一个 fixture 函数会在每个用到它的测试之前执行。`autouse=True` 表示不需要显式声明，每个测试自动用它。

   `yield`​ 之前的 `create_all`​ 在每个测试前执行（建空表），`yield`​ 之后的 `drop_all` 在每个测试后执行（删表，清理干净）。这样每个测试函数都从空数据库开始，互不影响。

   **4. 测试类的命名**

   `TestCreatePet`​、`TestListPets`​ 这些类名以 `Test`​ 开头，pytest 会自动发现它们。每个类里以 `test_` 开头的方法会被当作独立测试用例执行。

   **5.**  **​`assert`​**​ **断言**

   `assert` 是 Python 关键字，意思是"我断言后面这个条件一定为真；如果为假，测试失败，pytest 报告这里出错"。
9. 终端在项目根目录（`E:\AI-Learning\1.2-FastAPI\`）下执行：pytest

#### Deployment：把代码送上生产环境

1.  **配置管理——代码和环境分离，解决硬编码**  
   **用环境变量 +**  **​`pydantic-settings`​**​ **。：pip install pydantic-settings**  
   在项目根目录（`E:\AI-Learning\1.2-FastAPI\`​）新建 `.env` 文件：开发环境的配置  
   DATABASE_URL=sqlite:///./pets.db  
   SECRET_KEY=开发环境的密钥，生产环境换掉  
     

   **干什么用：**  把"会变的值"（数据库地址、密钥、环境名）从代码里抽出来，程序运行时从外部读取，而不是写死在代码里。

   **为什么需要：**  开发时用 SQLite，上线时用 MySQL，密钥也不同。如果写死在代码里，每次换环境都要改代码。抽出来后，改配置文件就行，代码一行不动。  
     

   变量名要​**大写**​，并且和 `config.py`​ 里的字段名对应（`database_url`​ 对应 `DATABASE_URL`​）。`pydantic-settings` 自动把大写环境变量名映射到小写的字段名。

   `.env`​ 文件不提交到 Git（在 `.gitignore`​ 里加 `.env`），因为里面可能有敏感信息。
2. **在** **​`app/`​** ​ **下新建** **​`config.py`​**  
     

   from pydantic_settings import BaseSettings

   class Settings(BaseSettings):  
       database_url: str = "sqlite:///./pets.db"    # 默认值，会被 .env 或环境变量覆盖  
       secret_key: str = "change-me"  
       app_title: str = "宠物管理 API"

       model_config = {"env_file": ".env"}

   settings = Settings()
3. **​`pydantic-settings`​**​ **的加载优先级**：环境变量（最优先） > .env 文件 > 代码里的默认值（最后兜底），开发时用 `.env`​，生产服务器上设置真正的环境变量覆盖掉 `.env`​ 里的值。代码里始终从 `settings` 读配置，不改一行代码。  
     

   `from pydantic_settings import BaseSettings`​ — 导入 Pydantic 的配置基类。它和 Pydantic 的 `BaseModel`​ 类似，但多了"从环境变量和 `.env` 文件读取"的能力。

   `class Settings(BaseSettings):` — 定义一个配置类，里面列出所有配置项。

   `database_url: str = "sqlite:///./pets.db"`​ — 配置项。`str`​ 是类型，`"sqlite:///./pets.db"` 是默认值。如果外部没提供值，就用这个默认值。

   `model_config = {"env_file": ".env"}`​ — 告诉 Settings："启动时去读 `.env` 文件，里面有值就覆盖默认值"。

   `settings = Settings()`​ — 实例化。这一步会触发读取：先看环境变量，再看 `.env`​ 文件，最后用默认值兜底。整个程序里其他地方用 `settings.database_url`​ 就能拿到最终值。  
   开发时用 `.env`​ 文件，生产时在服务器上设环境变量（环境变量优先级最高，会覆盖 `.env`）。
4. 然后修改 `app/database.py`​ 和 `app/main.py`​ 引用 `settings`：  
     

   ###### app/database.py 里的改动

   from app.config import settings

   DATABASE_URL = settings.database_url      # 不再硬编码，从 settings 读取  
     

   ###### app/main.py 里的改动

   from app.config import settings

   app = FastAPI(title=settings.app_title)   # 标题也从配置读
5. **Docker 容器化——把整个环境打包：把代码、Python 解释器、依赖包打包成一个镜像，任何装了 Docker 的机器都能跑。**
6. **在项目根目录新建** **​`Dockerfile`​**​**打包指令：**   
     

   FROM python:3.13-slim

   WORKDIR /app

   COPY requirements.txt .  
   RUN pip install --no-cache-dir -r requirements.txt

   COPY . .

   CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]  
     

   **​`FROM python:3.13-slim`​**

   `FROM` — 基础镜像，"从哪个镜像开始构建"。

   `python:3.13-slim` — 官方 Python 3.13 的精简版。精简版去掉了编译工具、文档等不必要的东西，镜像体积小（约 150MB vs 完整版 900MB+）。

   这一步等于"在一个干净的 Linux 里装好了 Python 3.13"。

   **​`WORKDIR /app`​**

   `WORKDIR`​ — 设置工作目录。后续所有命令（COPY、RUN）都在 `/app` 目录下执行。

   相当于 Linux 的 `cd /app`，但如果目录不存在会自动创建。

   **​`COPY requirements.txt .`​** 

   `COPY` — 把本机文件复制到容器里。

   格式是 `COPY 源 目标`​。`requirements.txt`​ 是本机文件，`.`​ 是容器里的当前目录（即 `/app`）。

   所以这行等于"把本机的 requirements.txt 复制到容器的 /app/ 目录"。

   **为什么单独复制 requirements.txt，不和代码一起复制？**

   因为 Docker 构建有缓存机制。如果你只改了代码没改依赖，Docker 会发现 `requirements.txt`​ 没变，`RUN pip install` 这一步直接用缓存跳过，构建很快。如果把代码和依赖一起复制，每次改代码都触发重新装依赖，构建很慢。

   **​`RUN pip install --no-cache-dir -r requirements.txt`​**

   `RUN` — 在容器里执行一条命令。

   `pip install -r requirements.txt` — 按清单安装所有依赖。

   `--no-cache-dir` — pip 默认会缓存下载的包，但容器里不需要缓存（缓存会增大镜像体积），加上这个参数避免缓存。

   **​`COPY . .`​** 

   把本机当前目录的**所有文件**复制到容器的 `/app` 目录。

   `.`​ 是 Dockerfile 的构建上下文目录（你运行 `docker build -t pets-api .`​ 时的那个 `.`）。

   注意：`.dockerignore` 里列出的文件不会被复制。

   **​`CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]`​** 

   `CMD` — 容器启动时默认执行的命令。

   格式是 JSON 数组：`["命令", "参数1", "参数2", ...]`。

   等价于在容器里执行：

   bash

   下载复制

   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000

   ```

   `--host 0.0.0.0`​ 是关键——默认 `127.0.0.1`​ 只允许容器内部访问，`0.0.0.0` 允许容器外部（你的浏览器）访问。

     
   **干什么用：**  告诉 Docker "怎么把我的代码打包成一个可运行的镜像"。Docker 读这个文件，一步步执行，最终生成一个包含 Python + 依赖 + 你的代码的完整环境。
7. **在项目根目录新建** **​`requirements.txt 依赖清单`​**​ **：一行一个包，把所有** **​`pip install`​**​ **过的包列出来。Docker 构建镜像时，用这个文件一次性安装所有依赖**  
   fastapi  
   uvicorn  
   sqlalchemy  
   pydantic-settings  
   bcrypt  
   PyJWT  
   python-multipart
8. **新建**  **​`.dockerignore`​**​ **：这些文件不打包进镜像。** ​  
   **pycache**  
   *.pyc  
   pets.db  
   .env  
   *.egg-info

   |排除项|为什么排除|
   | ---------| ----------------------------------------------------|
   |`__pycache__`​/`*.pyc`|Python 缓存文件，容器里会重新生成|
   |`pets.db`|本地开发数据库，容器里会创建自己的|
   |`.env`|敏感配置，不能打包进镜像（生产环境用环境变量注入）|
9. **构建镜像 + 运行：在项目根目录执行**

   ‍

   docker build -t pets-api .  
   docker run -p 8000:8000 pets-api  
     

   打开 [http://localhost:8000/docs](http://localhost:8000/docs)，和 `fastapi dev` 效果一样，但现在跑在 Docker 容器里了。

   `docker build -t pets-api .`​ — `-t`​ 是 tag（给镜像取名字），`.` 是当前目录（找 Dockerfile）。

   `docker run -p 8000:8000 pets-api`​ — `-p 8000:8000`​ 的意思是"把本机的 8000 端口映射到容器的 8000 端口"。这样浏览器访问 `localhost:8000` 能被转发到容器里。
10. **Gunicorn + Uvicorn Workers——生产级服务器**  
      

    `uvicorn`​ 本身是单进程、单线程的，一次只能处理一个请求。`fastapi dev`​ 里的 reload 还有额外开销。生产环境要用 ​**Gunicorn**​（进程管理器）启动多个 ​**Uvicorn Workers**（每个 worker 一个进程），充分利用多核 CPU：

    code

    客户端请求 → Gunicorn（管理多个 worker）  
                         ├─ Uvicorn Worker 1（处理请求 A）  
                         ├─ Uvicorn Worker 2（处理请求 B）  
                         ├─ Uvicorn Worker 3（处理请求 C）  
                         └─ Uvicorn Worker 4（处理请求 D）
11. **修改 Dockerfile 的最后一行：**   
    FROM python:3.13-slim

    WORKDIR /app

    COPY requirements.txt .  
    RUN pip install --no-cache-dir -r requirements.txt

    COPY . .

    CMD ["gunicorn", "app.main:app", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "-b", "0.0.0.0:8000"]  
      

    |参数|含义|
    | ------| ----------------------------------------------------------------------------------------------------|
    |`gunicorn`|进程管理器，负责启动和管理多个 worker|
    |`app.main:app`|和 uvicorn 一样，指定 FastAPI 应用对象|
    |`-w 4`|启动 4 个 worker 进程（通常设为 CPU 核数 × 2）|
    |`-k uvicorn.workers.UvicornWorker`|每个 worker 用 Uvicorn 的 ASGI worker（因为 FastAPI 是异步的，不能用 Gunicorn 默认的 WSGI worker）|
    |`-b 0.0.0.0:8000`|监听 8000 端口|

    `gunicorn`​ 在 `requirements.txt` 里加一行就行：gunicorn
12. ###### Nginx 反向代理——应用的"门面"

    生产环境中，Gunicorn + Uvicorn 后面还要加一层 ​**Nginx**。原因：

    - Nginx 处理 HTTPS 证书（你用 FastAPI 裸跑是 HTTP）
    - Nginx 响应静态文件（图片、CSS、JS），Uvicorn 处理这些浪费资源
    - Nginx 做负载均衡（多个 app 实例时分发请求）
    - Nginx 做限流和防攻击（限制单个 IP 的请求频率）  
      浏览器 → Nginx（80/443 端口） → Gunicorn + Uvicorn（8000 端口，仅内网访问）
13. **用 Docker Compose 把 Nginx 和 app 一起管理。在项目根目录新建 docker-compose.yml-多容器编排：**

    version: "3.9"

    services:  
      nginx:  
        image: nginx:alpine  
        ports:  
          - "80:80"  
        volumes:  
          - ./nginx.conf:/etc/nginx/conf.d/default.conf:ro  
        depends_on:  
          - app

      app:  
        build: .  
        expose:  
          - "8000"  
    **干什么用：**  你的应用需要 app 容器 + Nginx 容器两个服务配合。手动启动两个容器、配网络很麻烦。`docker-compose.yml` 用一个文件描述所有容器和它们的关系，一条命令全部启动。  
      

    **​`version: "3.9"`​** 

    docker-compose 配置文件的语法版本。3.9 是较新的版本，支持大部分功能。

    **​`services:`​** 

    下面定义所有容器（服务）。这里有两个：`nginx`​ 和 `app`。

    **nginx 服务：**

    `image: nginx:alpine` — 直接用官方 Nginx 镜像（alpine 版，体积小）。不需要自己写 Dockerfile。

    `ports: - "80:80"`​ — 端口映射。本机 80 端口 → 容器 80 端口。浏览器访问 [http://localhost](http://localhost)（默认 80 端口）就到 Nginx 了。

    `volumes: - ./nginx.conf:/etc/nginx/conf.d/default.conf:ro`​ — 文件挂载。把本机的 `nginx.conf`​ 挂载到容器里的 Nginx 配置目录。`:ro` 表示只读（read-only），容器内不能修改这个文件。

    `depends_on: - app` — 启动顺序：先启动 app，再启动 nginx。Nginx 要转发请求给 app，所以 app 得先起来。

    **app 服务：**

    `build: .`​ — 不用现成镜像，用当前目录的 Dockerfile 构建一个镜像。`.` 就是找 Dockerfile 的位置。

    `expose: - "8000"`​ — 暴露 8000 端口给**同一 docker-compose 网络内的其他容器**访问。注意 `expose`​ 和 `ports` 的区别：

    ||`ports`|`expose`|
    | ----------| -------------------------| ------------------------------------|
    |谁能访问|本机浏览器 + 同网络容器|仅同网络容器|
    |用在哪|Nginx（要对外）|app（只让 Nginx 访问，不直接对外）|

    所以 app 的 8000 端口只有 Nginx 能访问，浏览器不能直接访问 `localhost:8000`，必须走 Nginx 的 80 端口。
14. **新建** **​`nginx.conf`​**​-Nginx 配置 **（和** **​`docker-compose.yml`​**​ **同一目录）：**

    server {  
        listen 80;

        location / {  
            proxy_pass http://app:8000;  
            proxy_set_header Host $host;  
            proxy_set_header X-Real-IP $remote_addr;  
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;  
        }  
    }  
      

    逐行解释：

    **​`server {`​** 

    定义一个服务器块。Nginx 可以配置多个 server，每个监听不同端口或域名。

    **​`listen 80;`​** 

    监听 80 端口。浏览器访问 [http://localhost](http://localhost) 默认就是 80。

    **​`location / {`​** 

    匹配 URL 路径。`/` 表示"匹配所有路径"。任何请求都会进这个块。

    **​`proxy_pass http://app:8000;`​** 

    把请求转发到 [http://app:8000](http://app:8000)。`app`​ 是 docker-compose 里 app 服务的名字——Docker 内部 DNS 会把 `app`​ 解析成 app 容器的 IP。这就是为什么 `docker-compose.yml`​ 里 app 服务名叫 `app`——Nginx 靠这个名字找到它。

    **​`proxy_set_header`​**​ **三行**

    转发请求时，往请求头里塞一些信息，让后端知道原始请求的来源：

    |头|含义|
    | ------| ----------------------|
    |`Host $host`|客户端原始访问的域名|
    |`X-Real-IP $remote_addr`|客户端真实 IP|
    |`X-Forwarded-For $proxy_add_x_forwarded_for`|请求经过的代理链|

    不加这些的话，后端收到的请求"来源 IP"全是 Nginx 容器的内部 IP，拿不到用户真实 IP。
15. **启动整套服务：docker-compose up -d**  
    浏览器访问 [http://localhost](http://localhost)（不写端口号，Nginx 接管了 80 端口），背后数据流是：  
    浏览器 → localhost:80 → Nginx 容器 → app:8000（docker-compose 内部域名）→ Gunicorn → Uvicorn
16. E:\AI-Learning\1.2-FastAPI  
    │  
    ├── app/  
    │   ├── __init__.py  
    │   ├── main.py  
    │   ├── config.py          ← 新增：配置管理  
    │   ├── database.py  
    │   ├── models.py  
    │   ├── schemas.py  
    │   ├── crud.py  
    │   ├── routers/  
    │   │   ├── __init__.py  
    │   │   └── pets.py  
    │   └── tests/  
    │       ├── __init__.py  
    │       └── test_pets.py  
    │  
    ├── .env                   ← 新增：开发环境配置  
    ├── .dockerignore          ← 新增：忽略文件  
    ├── requirements.txt       ← 新增：依赖清单  
    ├── Dockerfile             ← 新增：容器构建脚本  
    ├── docker-compose.yml     ← 新增：多容器编排  
    ├── nginx.conf             ← 新增：Nginx 配置  
    └── pets.db
17. **完整请求流程图**  
    浏览器访问 http://localhost  
            │  
            ▼  
    Docker 把 80 端口的请求转给 Nginx 容器  
            │  
            ▼  
    Nginx 读 nginx.conf，location / 匹配  
            │  
            ▼  
    proxy_pass → 转发到 http://app:8000  
            │  
            ▼  
    Docker 内部 DNS 把 "app" 解析成 app 容器的 IP  
            │  
            ▼  
    Gunicorn 收到请求，分给某个 Uvicorn Worker  
            │  
            ▼  
    FastAPI 处理请求，操作数据库，返回响应  
            │  
            ▼  
    响应原路返回：Worker → Gunicorn → Nginx → 浏览器

#### 补充

1. **relationship**  
   ​`from sqlalchemy.orm import relationship`

   ---

   #### **先忘掉代码，想一个生活场景**

   张三是一个讲师，他创建了两门课程：《Python 入门》和《FastAPI 实战》。

   现在有两个问题：

   **问题 1**：给你一门课《FastAPI 实战》，你怎么知道它是谁创建的？

   **问题 2**：给你一个人张三，你怎么知道他创建过哪些课？

   ---

   #### **数据库怎么解决**

   数据库的做法是存一个 ID：

   ```
   Course 表:
     id=1  title=FastAPI实战  instructor_id=5    ← 5 就是张三的 ID
     id=2  title=Python入门   instructor_id=5

   User 表:
     id=5  username=张三  role=instructor
   ```

   所以：

   - 问题 1 的答案：查 `course.instructor_id` = 5，再去 User 表查 id=5 的人
   - 问题 2 的答案：去 Course 表里找所有 `instructor_id=5` 的记录

   但每次都要手动查两次，很麻烦。

   ---

   #### **relationship 帮你省掉第二次查询**

   `relationship`​ 就是告诉 SQLAlchemy：**这个字段存的是另一张表的 ID，你帮我自动关联过来。**

   ```python
   # Course 表里写：
   instructor = relationship("User")
   ```

   意思是：`instructor`​ 这个属性，不要存普通值，而是**自动去 User 表里查**，把对应的 User 对象拿过来。

   效果：

   ```python
   course = db.query(Course).first()

   # 没有 relationship 时：
   print(course.instructor_id)        # 输出: 5（一个数字，没用）

   # 有了 relationship 后：
   print(course.instructor.username)  # 输出: 张三（直接拿到对象）
   print(course.instructor.email)     # 输出: zhangsan@qq.com
   ```

   这就是 `relationship`​ 的全部作用——**把 ID 变成对象，省掉手动第二次查询**。

   ---

   #### **back_populates 解决反向问题**

   上面只解决了**正向**：从课程找到讲师。

   但反过来呢？给你张三这个人，你想知道他创建过哪些课？目前做不到，因为 User 表里没有写 relationship。

   所以需要在 User 表也写一个：

   ```python
   # User 表里写：
   courses = relationship("Course")
   ```

   意思是：`courses`​ 这个属性，自动去 Course 表里找所有 `instructor_id` 等于我 ID 的课程。

   效果：

   ```python
   user = db.query(User).filter(User.username == "张三").first()

   print(user.courses)
   # 输出: [<Course id=1 title=FastAPI实战>, <Course id=2 title=Python入门>]

   for course in user.courses:
       print(course.title)
   ```

   ---

   #### **那 back_populates 是干嘛的？**

   现在两边各写了一个 relationship：

   ```python
   # Course 表
   instructor = relationship("User")

   # User 表
   courses = relationship("Course")
   ```

   它们各自能工作，但 SQLAlchemy 不知道**这两个是配对的**。它可能以为是两组独立的关系。`back_populates`​ 就是告诉它：**这两个是一对，互相绑定。**

   ```python
   # Course 表
   instructor = relationship("User", back_populates="courses")
   #                              告诉它：我在 User 那边的对应属性叫 "courses"

   # User 表
   courses = relationship("Course", back_populates="instructor")
   #                                告诉它：我在 Course 那边的对应属性叫 "instructor"
   ```

   配对后有个好处：**修改一边，另一边自动更新**。

   ```python
   user = db.query(User).filter(User.id == 5).first()
   course = db.query(Course).filter(Course.id == 1).first()

   # 把课程关联到张三
   course.instructor = user
   db.commit()

   # 因为有 back_populates，user.courses 会自动包含这门课，不需要手动加
   print(course in user.courses)  # True，自动同步了
   ```

   ---

   #### **总结成一句话**

   |概念|一句话理解|
   | ------| ------------------------------------------------------|
   |`relationship("User")`|把外键 ID 变成可访问的对象，省掉手动查询|
   |`back_populates="xxx"`|告诉 SQLAlchemy 这两个 relationship 是一对，双向同步|

   配对规则就一条：**A 表的** **​`back_populates`​**​ **填 B 表的属性名，B 表的** **​`back_populates`​**​ **填 A 表的属性名**。

2.

### **ForeignKey 和 relationship 详解**

这两个概念是 SQLAlchemy ORM 的核心，搞懂了后面四张表就是套模板。

---

#### **ForeignKey（外键）—— 数据库层面的关系**

外键就是"在当前表里存一个字段，指向另一张表的主键"。它在数据库层面建立约束，确保引用的数据真实存在。

语法：

```python
from sqlalchemy import ForeignKey

# 在 Course 表里
instructor_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
```

拆解：

- `"user.id"`​ —— 字符串格式，`表名.字段名`​。注意是**表名**（小写 `user`​），不是类名（大写 `User`）
- 它的作用：数据库层面强制约束，这个 `instructor_id`​ 的值必须在 `user.id` 里存在

---

#### **relationship（关系）—— Python 层面的捷径**

`relationship`​ 做的事情是：让你在代码里**直接用对象访问关联数据**，而不用手动写 JOIN 查询。

**没有 relationship 的情况**：

```python
# 查询课程，想拿到讲师信息
course = db.query(Course).first()
# 只能拿到 instructor_id（一个数字）
print(course.instructor_id)  # 输出: 1

# 想拿讲师名字？得再查一次
instructor = db.query(User).filter(User.id == course.instructor_id).first()
print(instructor.username)
```

**有了 relationship**：

```python
# Course 模型里定义
instructor = relationship("User", back_populates="courses")

# 查询时直接一步到位
course = db.query(Course).first()
print(course.instructor.username)   # 直接拿到讲师对象！
print(course.instructor.email)      # 讲师邮箱
```

`relationship` 会在背后自动执行 JOIN 查询，把关联的 User 对象加载进来。

---

#### **back_populates（双向绑定）**

`back_populates`​ 的作用是让关系**双向可访问**。它告诉 SQLAlchemy：两边的 `relationship` 是一对配对关系，互相指。

```python
# User 表
courses = relationship("Course", back_populates="instructor")
#  ↑ 让 User 能反向访问 Course：user.courses

# Course 表
instructor = relationship("User", back_populates="courses")
#  ↑ 让 Course 能正向访问 User：course.instructor
```

配对规则：**两边的** **​`back_populates`​**​ **值必须互相指向对方的属性名**。

```python
# User 表写 courses，back_populates 指向 "instructor"
courses = relationship("Course", back_populates="instructor")
#  属性名                关联的类        指向 Course 的属性

# Course 表写 instructor，back_populates 指向 "courses"
instructor = relationship("User", back_populates="courses")
#  属性名              关联的类       指向 User 的属性
```

这样配对后：

- `course.instructor` → 拿到讲师的 User 对象
- `user.courses` → 拿到该讲师创建的所有课程列表

---

#### **在课程平台里的完整映射**

User 被 Course、Enrollment、Review 三张表引用，所以 User 表需要**三个** relationship：

```python
class User(Base):
    __tablename__ = "user"
    
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    # ... 其他字段
    
    # 三个 relationship，对应三张引用它的表
    courses = relationship("Course", back_populates="instructor")
    # 讲师创建的课程列表（1对多）
    
    enrollments = relationship("Enrollment", back_populates="student")
    # 学生的报名记录列表（1对多）
    
    reviews = relationship("Review", back_populates="student")
    # 学生的评价列表（1对多）
```

注意一个细节：虽然 User 有 `role`​ 字段区分讲师和学生，但 SQLAlchemy 的 `relationship`​ 不区分角色——**所有 User 都同时拥有** **​`courses`​**​ **、**​**​`enrollments`​**​ **、**​**​`reviews`​**​ **三个属性**。只是业务逻辑层（CRUD 和路由）会通过 `role` 来限制谁能做什么。

---

#### **字段定义语法补充**

你刚才代码里用的是 `Column`，这里用两种风格对比一下，你选一种：

**传统风格（Column）** ：

```python
from sqlalchemy import Column, Integer, String, DateTime

class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
```

**新风格（mapped_column + Mapped）** ：

```python
from sqlalchemy.orm import Mapped, mapped_column

class User(Base):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
```

两种都能用，传统风格更简洁，新风格类型提示更清晰。建议你用**传统 Column 风格**，和宠物项目保持一致，减少认知负担。

---

#### **动手前的最后梳理**

现在你掌握的三块积木：

|积木|作用|层面|
| -----------| ---------------------------| --------|
|`Column`​ / `mapped_column`|定义字段|数据库|
|`ForeignKey("user.id")`|建立引用约束|数据库|
|`relationship("User", back_populates="xxx")`|Python 里直接访问关联对象|ORM|

现在试着写 **User 表**，只需要写 `id`​、`username`​、`email`​、`hashed_password`​、`role`​、`created_at`​ 这六个字段加上三个 `relationship`。写完贴过来。

3.

### **单字段唯一 vs 联合唯一的区别**

这个问题问得好，这是数据库设计里的核心概念。

---

#### **单字段唯一（unique=True）是什么意思**

如果你这样写：

```python
student_id = Column(Integer, ForeignKey("user.id"), unique=True)
course_id = Column(Integer, ForeignKey("course.id"), unique=True)
```

它的意思是：

- `student_id`​ **整个列**不能有重复值 → 一个学生**一辈子只能报名一次**，不管哪门课
- `course_id`​ **整个列**不能有重复值 → 一门课**只能被一个人报名**

用表格来看就明白了：

```
 Enrollment 表（单字段唯一的结果）：

 id | student_id | course_id
----|------------|----------
 1  | 张三(5)    | Python(1)     ✅ 允许
 2  | 李四(8)    | Python(1)     ❌ 报错！course_id=1 已经存在了
 3  | 张三(5)    | FastAPI(2)    ❌ 报错！student_id=5 已经存在了
```

这完全不是我们要的。我们要的是"张三只能报名 Python 一次，但可以报名 FastAPI；李四也可以报名 Python"。

---

#### **联合唯一（UniqueConstraint）是什么意思**

```python
__table_args__ = (UniqueConstraint("student_id", "course_id"),)
```

它的意思是：**​`student_id`​**​ **和** **​`course_id`​**​ **的组合不能重复**，但单独一个字段可以重复。

```
 Enrollment 表（联合唯一的结果）：

 id | student_id | course_id
----|------------|----------
 1  | 张三(5)    | Python(1)     ✅ 允许
 2  | 李四(8)    | Python(1)     ✅ 允许（course_id 重复了，但 student_id 不同）
 3  | 张三(5)    | FastAPI(2)    ✅ 允许（student_id 重复了，但 course_id 不同）
 4  | 张三(5)    | Python(1)     ❌ 报错！(5, 1) 这个组合已经存在了
```

数据库会检查的是 `(student_id, course_id)`​ 这个**组合**是否重复，而不是单独检查某一个字段。

---

#### **生活类比**

|约束类型|类比|
| -----------------| --------------------------------------------------|
|`student_id` 单字段唯一|一个人一辈子只能买一件商品|
|`course_id` 单字段唯一|一件商品一辈子只能被一个人买|
|联合唯一|一个人可以买多件不同商品，但同一件商品不能买两次|

---

####  **​`__table_args__`​** ​ **的语法**

`__table_args__`​ 是 SQLAlchemy 用来存放"表级别约束"的地方，因为 `Column` 只能定义字段级别的约束。

```python
class Enrollment(Base):
    __tablename__ = "enrollment"
    
    # 字段定义...
    student_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("course.id"), nullable=False)
    
    # 表级别约束写在这里
    __table_args__ = (
        UniqueConstraint("student_id", "course_id"),
    )
```

注意末尾的逗号——`__table_args__`​ 接收的是一个**元组**，即使只有一个约束也要带逗号，否则 Python 会把它当成普通括号表达式而不是元组。

---

Review 表的逻辑完全一样：一个学生对同一门课只能评价一次，但可以评价不同课程，不同学生可以评价同一门课程。所以也是 `UniqueConstraint("student_id", "course_id")`。

现在理解了的话，就开始写三张表吧。

### 4.**schemas哪些模型需要校验**

---

**当前这批只有** **​`UserCreate`​**​ **需要加校验**，因为它是用户输入的入口。其他几个模型的情况：

|模型|需要校验吗|原因|
| ------| ------------| ----------------------------------------|
|`RoleEnum`|✅ 已有|Enum 本身就是约束，只能选两个值|
|`CategoryEnum`|✅ 已有|同上|
|`UserBrief`|❌ 不需要|输出模型，数据从数据库来，已经校验过了|
|`UserCreate`|✅ **需要**|用户输入入口，必须校验|
|`UserOut`|❌ 不需要|输出模型，数据从数据库来|

---

**​`UserCreate`​**​ **需要校验的字段**：

```python
class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    #                      ↑ 必填，最少3个字符，最多50个字符

    email: str = Field(..., pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
    #                     ↑ 正则校验邮箱格式，必须是 xxx@xxx.xxx 结构

    password: str = Field(..., min_length=6, max_length=128)
    #                       ↑ 最少6位，最多128位

    role: RoleEnum
    #     ↑ Enum 本身就是校验，传非法值会自动 422
```

几个要点：

- `Field(...)`​ 里的 `...`​ 表示**必填**，不传就报 422 错误
- `min_length`​ / `max_length` 是字符串专用的校验参数
- `pattern` 接收正则表达式字符串，匹配不上就报错
- `role`​ 不需要 `Field`​，因为 `RoleEnum` 已经限制了取值范围
- 邮箱正则不用死记，这是通用格式，直接用就行
- ‍

---

5.**哪个模型需要从 ORM 对象读取数据，就在哪个类里写** **​`model_config`​**​。`UserCreate` 是输入模型，不需要它。输出模型内添加

### **ORM 对象 vs 普通字典的区别**

这个问题直击核心。理解了它，你就明白 `from_attributes` 为什么必须加。

---

#### **先看两种数据形态**

假设数据库里有一条课程记录，现在你要把它返回给前端。数据从数据库取出来时，是一个 **SQLAlchemy ORM 对象**：

```python
# 这是数据库查出来的 ORM 对象
course = db.query(Course).first()
print(type(course))  # <class 'app.models.Course'>

print(course.id)       # 1
print(course.title)    # "FastAPI 实战"
print(course.instructor.username)  # "张三"（通过 relationship 关联过来的）
```

而 Pydantic 模型期望接收的数据是**字典**或**带属性的对象**。它默认的工作方式是：你传一个字典进来，它按 key 取值：

```python
# Pydantic 默认期望这样接收数据
data = {
    "id": 1,
    "title": "FastAPI 实战",
    "instructor": {"id": 5, "username": "张三", "email": "...", "role": "instructor"}
}

course_detail = CourseDetail(**data)  # 用 ** 解包字典
```

---

#### **问题出在哪**

你在路由里实际写的是这样：

```python
@router.get("/courses/{course_id}")
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == course_id).first()
    # course 是 ORM 对象，不是字典！

    return course
    # ↑ 直接返回 ORM 对象，FastAPI 要用 CourseDetail 模型去转换它
```

如果没有 `from_attributes`​，Pydantic 会把 `course`​ 当字典处理，尝试用 `course["id"]`​ 这种方式取值。但 ORM 对象不支持 `[]` 语法，直接报错。

---

#### **​`from_attributes=True`​**​ **做了什么**

加上这个配置后，Pydantic 的取值方式从"当字典用 `[]`​ 取"变成"当对象用 `.` 取"：

```python
# 没有 from_attributes 时，Pydantic 这样取值：
course["id"]           # ❌ ORM 对象不支持，报错
course["title"]        # ❌
course["instructor"]   # ❌

# 有 from_attributes=True 后，Pydantic 这样取值：
course.id              # ✅ ORM 对象支持属性访问
course.title           # ✅
course.instructor      # ✅ 能拿到关联的 User 对象
course.instructor.username  # ✅ 能递归取嵌套属性
```

一句话总结：**​`from_attributes=True`​**​ **让 Pydantic 知道"传入的不是字典而是对象，请用**  **​`.`​** ​ **属性方式取值"。**

---

#### **用一张图对比**

```
没有 from_attributes：
  ORM 对象 ──→ Pydantic 尝试 course["id"] ──→ ❌ 报错

有 from_attributes：
  ORM 对象 ──→ Pydantic 尝试 course.id ──→ ✅ 成功
                        course.title ──→ ✅ 成功
                        course.instructor ──→ ✅ 拿到 User 对象
                        course.instructor.username ──→ ✅ 递归取值成功
```

---

#### **嵌套场景为什么特别需要它**

`CourseDetail`​ 里有 `instructor: UserBrief` 这个嵌套字段。当 Pydantic 处理嵌套时：

```python
course = db.query(Course).first()

# Pydantic 发现 CourseDetail 有个 instructor 字段，类型是 UserBrief
# 它需要从 course 对象上拿到 instructor 的数据
# course.instructor 是一个 User ORM 对象（relationship 提供的）
# 再用 UserBrief 去 from_attributes 方式读取它
# 取 course.instructor.id, course.instructor.username, course.instructor.email ...
```

如果没有 `from_attributes`，这个递归属性访问在第一步就断了。

---

#### **什么时候需要加，什么时候不需要**

|模型类型|例子|需要 `from_attributes` 吗|
| ----------------------------| ----------| --------------------------|
|输入模型（用户传 JSON）|`UserCreate`​、`CourseCreate`|❌ 不需要，数据是字典|
|输出模型（从数据库返）|`UserOut`​、`CourseDetail`|✅ 需要，数据是 ORM 对象|
|嵌套子模型（从关联数据取）|`UserBrief`|✅ 需要，数据是 ORM 对象|

判断标准就一条：**这个模型的数据来源是"用户传的 JSON 字典"还是"数据库查出的 ORM 对象"？**

### **PATCH 部分更新详解**

---

#### **PUT vs PATCH 的本质区别**

假设数据库里有一门课程：

```
id=1  title="FastAPI实战"  description="从零到部署"  category="programming"  price=99.0
```

现在用户想**只改标题**，把价格和分类保持不变。

**用 PUT（全量替换）** ，前端必须把所有字段都传过来：

```json
PUT /courses/1
{
    "title": "FastAPI进阶",        ← 要改的
    "description": "从零到部署",    ← 没改但也得传
    "category": "programming",     ← 没改但也得传
    "price": 99.0                  ← 没改但也得传
}
```

如果前端只传了 `{"title": "FastAPI进阶"}`​，PUT 的语义是"其他字段你没传，那就设为默认值"，结果 `description`​、`category`​、`price` 全部被清空。这不是我们想要的。

**用 PATCH（部分更新）** ，前端只传要改的字段：

```json
PATCH /courses/1
{
    "title": "FastAPI进阶"
}
```

结果只有 `title` 被更新，其他字段原封不动。

---

#### **实现 PATCH 的核心：model_dump(exclude_unset=True)**

Pydantic 模型有一个方法 `model_dump()`，把模型转成字典。它有三个关键参数：

```python
# 假设前端传了 {"title": "FastAPI进阶"}
update_data = CourseUpdate(title="FastAPI进阶", description=None, category=None, price=None)

# 1. 普通 dump —— 全部字段都出来
update_data.model_dump()
# {"title": "FastAPI进阶", "description": None, "category": None, "price": None}
# 问题：把 None 写进数据库，其他字段被清空了！

# 2. exclude_unset=True —— 只拿出用户明确传了的字段
update_data.model_dump(exclude_unset=True)
# {"title": "FastAPI进阶"}
# 完美！只有 title，其他字段不会被覆盖

# 3. exclude_defaults=True —— 排除等于默认值的字段
update_data.model_dump(exclude_defaults=True)
# {"title": "FastAPI进阶"}
# 这次结果碰巧一样，但逻辑不同（见下方对比）
```

---

#### **exclude_unset vs exclude_defaults 的致命区别**

这个区别在实际开发中会坑你，必须搞清楚。

假设 `CourseUpdate` 的定义是：

```python
class CourseUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    category: CategoryEnum | None = None
    price: float | None = None
```

场景一：用户想把价格改为 **0**（免费课程）：

```json
PATCH /courses/1
{"price": 0}
```

```python
update_data = CourseUpdate(price=0)

# exclude_unset：用户明确传了 price=0，所以保留
update_data.model_dump(exclude_unset=True)
# {"price": 0}  ✅ 正确！价格被更新为 0

# exclude_defaults：0 不等于默认值 None，所以也保留
update_data.model_dump(exclude_defaults=True)
# {"price": 0}  ✅ 也对
```

场景二：用户想把描述改为空字符串 `""`：

```json
PATCH /courses/1
{"description": ""}
```

```python
update_data = CourseUpdate(description="")

# exclude_unset：用户明确传了，保留
update_data.model_dump(exclude_unset=True)
# {"description": ""}  ✅ 正确！描述被清空

# exclude_defaults："" 不等于默认值 None，也保留
update_data.model_dump(exclude_defaults=True)
# {"description": ""}  ✅ 也对
```

场景三（致命场景）：用户想把价格改回**默认值 None**——实际上不会发生，因为前端不会主动传 `null`​。但如果 `CourseUpdate`​ 的某个字段默认值是 `0`​ 而不是 `None`：

```python
# 假设错误地把默认值设为 0
class CourseUpdate(BaseModel):
    price: float | None = 0   # ← 默认值是 0，不是 None
```

```python
# 用户想改价格为 0
update_data = CourseUpdate(price=0)

# exclude_unset：用户传了，保留
update_data.model_dump(exclude_unset=True)
# {"price": 0}  ✅

# exclude_defaults：0 等于默认值 0，被排除了！
update_data.model_dump(exclude_defaults=True)
# {}  ❌ 空字典！价格没被更新！
```

**结论**：PATCH 永远用 `exclude_unset=True`​，因为它只看"用户有没有传这个字段"，不看值是什么。`exclude_defaults` 会误杀用户故意传了等于默认值的字段。

---

#### **为什么 CourseUpdate 所有字段必须是 Optional + None**

```python
class CourseUpdate(BaseModel):
    title: str | None = None          # 不传就是 None
    description: str | None = None
    category: CategoryEnum | None = None
    price: float | None = None
```

两个原因：

1. **让用户可以只传部分字段**：如果 `title` 是必填的（没有默认值），那每次 PATCH 都必须传 title，就失去"部分更新"的意义了
2. **配合 exclude_unset**：默认值设为 `None`​，这样 `exclude_unset` 能准确区分"用户没传这个字段"（排除）和"用户传了一个值"（保留）。如果默认值设成具体的值（比如 0），就会和上面场景三一样出问题

---

#### **CRUD 层怎么用**

```python
def update_course(db: Session, course_id: int, update_data: CourseUpdate) -> Course:
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise CourseNotFound()

    # 核心：只取用户实际提交的字段
    update_dict = update_data.model_dump(exclude_unset=True)
    # 如果用户只传了 {"title": "新标题"}
    # update_dict 就是 {"title": "新标题"}

    # 遍历字典，逐个更新字段
    for field, value in update_dict.items():
        setattr(course, field, value)
        # 等价于 course.title = "新标题"

    db.commit()
    db.refresh(course)
    return course
```

`setattr(obj, name, value)`​ 是 Python 内置函数，等价于 `obj.name = value`，但可以用变量动态指定属性名。

---

#### **一张图总结**

```
前端发送：
  PATCH /courses/1
  {"title": "新标题"}           ← 只传了一个字段

Pydantic 接收：
  CourseUpdate(title="新标题", description=None, category=None, price=None)
  ↑ title 是用户传的，其他三个是默认值 None

model_dump(exclude_unset=True)：
  {"title": "新标题"}           ← 只保留用户传的字段

setattr 遍历：
  course.title = "新标题"       ← 只改这一个

数据库结果：
  id=1  title="新标题"  description="从零到部署"  category="programming"  price=99.0
  ↑ title 变了，其他原封不动
```

现在理解了的话，开始写第二批 Schema（CourseCreate、CourseUpdate、CourseBrief、CourseDetail、ReviewCreate、ReviewOut、Token），写完贴过来。

### 第五步 schemas.py 错误与知识点总结

#### **二、输入模型 vs 输出模型——最核心的区分**

这是第五步的底层逻辑，你犯的所有错误几乎都和这个区分有关。

**输入模型**（用户传 JSON 进来）：

|特征|说明|
| --------------| ------------------------------------|
|数据来源|用户通过 HTTP 请求体传的 JSON 字典|
|是否需要校验|**必须校验**，因为用户不可信|
|是否需要`model_config`|**不需要**，Pydantic 默认就是从字典取值|
|例子|`UserCreate`​、`CourseCreate`​、`CourseUpdate`​、`ReviewCreate`|

**输出模型**（从数据库返回）：

|特征|说明|
| --------------| ----------------------------------|
|数据来源|数据库查出的 SQLAlchemy ORM 对象|
|是否需要校验|**不需要**，数据入库时已经校验过了|
|是否需要`model_config`|**必须加** `{&#34;from_attributes&#34;: True}`|
|例子|`UserOut`​、`CourseBrief`​、`CourseDetail`​、`ReviewOut`​、`UserBrief`|

**判断口诀**：数据是"用户传的字典"还是"数据库查的对象"？前者是输入模型，后者是输出模型。

**核心知识**：

`model_config`​ 是 Pydantic 模型的类属性，告诉 Pydantic "这个模型的数据来源是 ORM 对象，请用 `.`​ 属性方式取值，而不是用 `[]`​ 字典方式取值"。不加它，Pydantic 尝试 `course["id"]`​ 会报错；加了它，Pydantic 改用 `course.id` 就能成功。

规则：**哪个模型需要从 ORM 对象读取数据，就在哪个类里写** **​`model_config`​**。输入模型不写，输出模型写，嵌套子模型也写（因为嵌套子模型也是从 ORM 对象的关联属性读取的）。

#### **四、Field 校验——输入模型的防线**

**你犯的错误**​：最初 `UserCreate` 的字段没有任何校验约束。

**核心知识**：

`Field()` 是输入模型的校验工具，控制字段的必填性、取值范围、格式。三个关键参数：

|参数|作用|适用类型|
| ------------------| -------------------------------| -------------------|
|第一个位置参数`...`|必填，不传报 422|所有类型|
|第一个位置参数`None`|可选，默认 None|所有类型|
|`min_length`​/`max_length`|长度约束|字符串|
|`ge`​/`le`|数值范围（大于等于/小于等于）|数值（int/float）|
|`pattern`|正则匹配|字符串|

**必填与可选的写法对比**：

python

下载复制

```python
# 必填字段——用户不传就报错
title: str = Field(..., min_length=1, max_length=200)
#              ↑ ... 表示必填


# 可选字段——用户不传默认 None，传了才校验
comment: str | None = Field(None, max_length=500)
#                       ↑ None 表示可选


```

#### **五、"类型标了 | None 但没默认值"的陷阱**

这是你犯的最频繁的错误，出现了 5 次。

python

下载复制

```python
# ❌ 错误：类型标了 | None，但没给默认值，Pydantic 仍当作必填
description: str | None        # 不传会报 422！


# ✅ 正确：类型标 | None，且默认值设为 None
description: str | None = None # 不传默认 None

```

**核心规则**​：​**可选字段必须同时满足两个条件——类型标**  **​`| None`​**​ **且 默认值设为** **​`None`​**。只做其中一个，Pydantic 都会把它当必填处理。

这个规则在三种场景下反复出现：

|场景|错误写法|正确写法|
| ----------------------| ----------| ----------|
|输入模型的可选字段|`description: str \| None`|`description: str \| None = None`|
|PATCH 模型的所有字段|`title: str \| None = Field(...)`|`title: str \| None = Field(None, ...)`|
|输出模型的可空字段|`comment: str`|`comment: str \| None`|

第三种场景（输出模型）的逻辑不同：输出模型不用 `Field`​，但数据库字段 `nullable=True`​ 意味着这个值可能是 `None`​，所以输出模型的类型也必须标 `str | None`​，否则 Pydantic 从 ORM 对象读到 `None` 时会报类型错误。

#### **六、PATCH 模型的特殊设计**

**核心知识**：

`CourseUpdate` 是所有模型里最特殊的一个，有三个独特要求：

1. **所有字段可选**：因为 PATCH 是部分更新，用户可能只传 1 个字段
2. **所有字段默认 None**​：配合 `exclude_unset=True` 精确区分"用户没传"和"用户传了值"
3. **校验规则照常保留**：用户传了就校验，没传就跳过

python

下载复制

```python
class CourseUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = None
    category: CategoryEnum | None = None
    price: float | None = Field(None, ge=0)

```

执行逻辑：

code

下载复制

```text
用户没传 title  → title=None  → exclude_unset 排除它 → 不更新
用户传了 title  → title="新值" → exclude_unset 保留它 → 触发校验 → 更新

```

### **自定义异常类与异常处理器——完整知识巩固**

---

#### **一、先理解 HTTPException 的基础用法**

FastAPI 内置了 `HTTPException`，你可以直接在任何地方抛出它：

```python
from fastapi import HTTPException

@router.get("/courses/{course_id}")
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="课程不存在")
    return course
```

当 `raise HTTPException(...)` 执行时，FastAPI 会拦截这个异常，自动把它转成一个 HTTP 响应：

```json
// 响应状态码 404
{
    "detail": "课程不存在"
}
```

这就够了，为什么还要自定义异常？

---

#### **二、为什么需要自定义异常**

当项目变大，同一个错误会在多个地方出现。比如"课程不存在"这个错误：

```python
# routers/courses.py 里
course = db.query(Course).filter(Course.id == course_id).first()
if not course:
    raise HTTPException(status_code=404, detail="课程不存在")

# routers/enrollments.py 里也要查课程
course = db.query(Course).filter(Course.id == course_id).first()
if not course:
    raise HTTPException(status_code=404, detail="课程不存在")  # 重复写

# routers/reviews.py 里也要查课程
course = db.query(Course).filter(Course.id == course_id).first()
if not course:
    raise HTTPException(status_code=404, detail="课程不存在")  # 又重复写
```

问题：

1. **重复代码**：同样的 `status_code=404, detail="课程不存在"` 写了三遍
2. **不一致风险**：如果某天你想把提示文案改成 `"找不到该课程"`，你得改三个地方，漏改一个就不一致
3. **可读性差**：`HTTPException(status_code=403, detail="权限不足")`​ 不如 `PermissionDenied()` 直观

**自定义异常就是把这些重复的配置封装成一个类**：

```python
class CourseNotFound(HTTPException):
    def __init__(self):
        super().__init__(status_code=404, detail="课程不存在")
```

用的时候：

```python
raise CourseNotFound()  # 一行搞定，状态码和文案都封装好了
```

---

#### **三、自定义异常类的写法**

**基本模板**（固定值，不需要参数）：

```python
class CourseNotFound(HTTPException):
    def __init__(self):
        super().__init__(status_code=404, detail="课程不存在")
```

解析：

- 继承 `HTTPException`
- `__init__`​ 里调用 `super().__init__()`​，传入 `status_code`​ 和 `detail`
- 因为每次"课程不存在"的提示都一样，所以不需要参数

**带参数的模板**（提示文案需要动态变化）：

```python
class PermissionDenied(HTTPException):
    def __init__(self, detail: str = "权限不足"):
        super().__init__(status_code=403, detail=detail)
```

解析：

- `detail`​ 接收一个参数，给了默认值 `"权限不足"`
- 这样用：`raise PermissionDenied()` → 返回 "权限不足"
- 也可以自定义：`raise PermissionDenied("你只能修改自己的课程")` → 返回 "你只能修改自己的课程"

**两种写法的区别**：

|类型|场景|例子|
| --------| ----------------------| ------------------------------|
|固定值|每次错误提示完全一样|`CourseNotFound`​、`AlreadyEnrolled`|
|带参数|同类错误但提示不同|`PermissionDenied`（权限不足的原因有多种）|

---

#### **四、你的项目里需要的 6 个异常**

```python
from fastapi import HTTPException

class CourseNotFound(HTTPException):
    def __init__(self):
        super().__init__(status_code=404, detail="课程不存在")

class PermissionDenied(HTTPException):
    def __init__(self, detail: str = "权限不足"):
        super().__init__(status_code=403, detail=detail)

class AlreadyEnrolled(HTTPException):
    def __init__(self):
        super().__init__(status_code=400, detail="你已报名该课程")

class NotEnrolled(HTTPException):
    def __init__(self):
        super().__init__(status_code=403, detail="请先报名该课程")

class AlreadyReviewed(HTTPException):
    def __init__(self):
        super().__init__(status_code=400, detail="你已评价过该课程")

class UserNotFound(HTTPException):
    def __init__(self):
        super().__init__(status_code=404, detail="用户不存在")
```

其中只有 `PermissionDenied` 需要带参数，其余 5 个都是固定值。

---

#### **五、异常处理器（exception_handler）——进阶概念**

上面 6 个自定义异常因为继承的是 `HTTPException`​，FastAPI **天生就能处理它们**，不需要额外注册任何东西。直接 `raise` 就会自动返回对应的 HTTP 响应。

但有一种情况需要用到异常处理器：**当你继承的不是 HTTPException，而是 Python 原生异常或自定义基类时**。

```python
# 这种写法不继承 HTTPException
class CourseNotFound(Exception):  # ← 继承原生 Exception
    pass

# 这时 raise 它，FastAPI 不知道怎么处理，会返回 500 内部错误
raise CourseNotFound()  # → 500 Internal Server Error
```

为了让 FastAPI 正确处理这种异常，需要用 `@app.exception_handler` 注册一个处理器：

```python
# main.py 里
from app.exceptions import CourseNotFound

@app.exception_handler(CourseNotFound)
async def course_not_found_handler(request: Request, exc: CourseNotFound):
    return JSONResponse(
        status_code=404,
        content={"detail": "课程不存在"},
    )
```

解析：

- `@app.exception_handler(CourseNotFound)`​ 告诉 FastAPI："当 `CourseNotFound` 被抛出时，用下面这个函数处理"
- 处理函数接收两个参数：`request`​（原始请求）和 `exc`（异常实例）
- 返回一个 `JSONResponse`，自己指定状态码和响应体

---

#### **六、两种方案的对比**

|方案|继承|需要注册处理器|复杂度|适用场景|
| --------| ---------| ----------------| --------| ----------------------------------|
|方案 A|继承 `HTTPException`|❌ 不需要|低|简单项目，异常就是 HTTP 错误|
|方案 B|继承 `Exception`|✅ 需要|高|需要统一异常基类、自定义响应格式|

你的课程平台项目用**方案 A** 就够了——所有异常都继承 `HTTPException`​，直接 `raise`​ 即可，不需要写 `exception_handler`。方案 B 的知识了解一下就行，以后遇到需要统一异常基类的复杂项目再用。

---

#### **七、异常在代码里怎么用**

以课程更新接口为例，串联所有知识点：

```python
# routers/courses.py
from app.exceptions import CourseNotFound, PermissionDenied

@router.patch("/{course_id}", response_model=CourseDetail)
def update_course(
    course_id: int,
    course_update: CourseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_instructor),
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise CourseNotFound()
        # → 自动返回 404 {"detail": "课程不存在"}

    if course.instructor_id != current_user.id:
        raise PermissionDenied("你只能修改自己的课程")
        # → 自动返回 403 {"detail": "你只能修改自己的课程"}

    return crud.update_course(db, course_id, course_update)
```

关键点：

- `raise`​ 之后，函数**立即中断**，后面的代码不会执行
- FastAPI 拦截异常后自动转成 HTTP 响应返回给客户端
- `PermissionDenied`​ 传了自定义文案，其余异常直接 `raise XxxNotFound()` 无参数调用

---

#### **八、状态码选择规则**

|状态码|含义|什么时候用|
| --------| --------------------------------| -----------------------------------------|
|400|请求参数没错，但业务规则不允许|重复报名、重复评价|
|403|权限不足|学生创建课程、非创建者改课程|
|404|资源不存在|课程/用户找不到|
|401|未认证|token 无效或过期（FastAPI 自动处理）|
|422|参数校验失败|Pydantic 校验不通过（FastAPI 自动处理）|
|500|服务器内部错误|代码 bug（不应该主动抛）|

判断口诀：

- **资源存不存在** → 404
- **存在但没权限操作** → 403
- **有权限但违反业务规则** → 400

---

现在知识巩固完了，开始写 `exceptions.py` 吧。6 个异常类，你先写，写完贴过来。

### **JWT 完整知识复习**

---

#### **一、先理解"为什么需要 JWT"**

假设没有 JWT，用户登录后你怎么知道后续请求是"张三"发的？

**方案 1：服务器存 session**

```
用户登录 → 服务器在内存里存一条记录 {session_id=abc123, user=张三}
         → 把 session_id=abc123 返回给浏览器 cookie
用户后续请求 → 浏览器带上 cookie → 服务器查内存找到 session_id 对应的张三
```

问题：服务器要存所有用户的 session，用户多了内存爆炸；多台服务器还要共享 session（复杂）。

**方案 2：JWT（无状态）**

```
用户登录 → 服务器把张三的信息加密成一个字符串（JWT）→ 返回给客户端
用户后续请求 → 客户端把 JWT 字符串放进请求头 → 服务器解密就能知道是张三
```

服务器**不存任何东西**，全靠解密 JWT 来识别用户。这就是 JWT 的核心价值——无状态、可扩展。

---

#### **二、JWT 长什么样**

一个 JWT 是三段用 `.` 连接的字符串：

```
eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ6aGFuZ3NhbiIsImV4cCI6MTcyMTYwMDAwMH0.aBcDeFgHiJkLmN
|_________|. |______________________________________________|. |____________|
  Header                      Payload                         Signature
  头部                        载荷                            签名
```

**第一段 Header**：说明用什么算法加密（HS256）

**第二段 Payload**：你实际要存的数据，比如用户名、过期时间。注意这里是 **Base64 编码，不是加密**，任何人都能解码看到内容，所以**不要存密码**。

**第三段 Signature**：用 `SECRET_KEY` + 算法生成的签名。这是防篡改的关键——如果有人改了 Payload 里的用户名，签名就对不上了。

---

#### **三、签发 Token（create_access_token）**

签发就是"把用户信息 + 过期时间加密成 JWT 字符串"。

```python
import jwt
from datetime import datetime, timezone, timedelta

def create_access_token(data: dict) -> str:
    # 1. 复制一份 data，不能直接修改原字典
    to_encode = data.copy()
    
    # 2. 计算过期时间：当前时间 + 60 分钟
    expire = datetime.now(timezone.utc) + timedelta(minutes=60)
    
    # 3. 把过期时间加进 payload（必须是时间戳，不是 datetime 对象）
    to_encode["exp"] = expire
    
    # 4. 用 SECRET_KEY 和算法编码成字符串
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return token
```

逐步解析：

**第 1 步为什么要 copy？**  因为 `data`​ 是传入的字典（比如 `{"sub": "zhangsan"}`​），如果直接往里面加 `exp`，会污染原始数据。Python 字典是引用传递，不 copy 会改掉调用方的字典。

**第 2 步过期时间怎么算？**  `datetime.now(timezone.utc)`​ 拿到当前 UTC 时间，`timedelta(minutes=60)` 创建一个"60 分钟"的时间差，两者相加就是"60 分钟后的时间"。

**第 3 步** **​`exp`​**​ **是什么？**  这是 JWT 的标准字段，表示"过期时间"。`jwt.decode()`​ 时如果发现当前时间已经超过 `exp`​，会自动抛出 `ExpiredSignatureError`​ 异常。`exp`​ 的值必须是**时间戳**（一个数字），不是 datetime 对象，所以用 `.timestamp()` 转换。

**第 4 步** **​`jwt.encode`​**​ **做了什么？**  把 `{"sub": "zhangsan", "exp": 1721600000}`​ 这个字典，用 `SECRET_KEY`​ 和 `HS256` 算法编码成那个三段式字符串。

**​`sub`​**​ **是什么？**  JWT 标准字段，表示"subject"（主体），通常存用户标识（用户名或用户 ID）。

实际调用：

```python
# 登录时
token = create_access_token({"sub": user.username})
# 返回给客户端：{"access_token": "eyJhbG...", "token_type": "bearer"}
```

---

#### **四、验证 Token（decode_access_token）**

验证就是"把 JWT 字符串解密回字典，提取用户信息"。

```python
import jwt

def decode_access_token(token: str) -> dict | None:
    try:
        # 用同样的 SECRET_KEY 和算法解码
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        # 解码成功，返回 payload 字典，比如 {"sub": "zhangsan", "exp": 1721600000}
        return payload
    except jwt.PyJWTError:
        # token 无效、过期、被篡改都会抛异常
        return None
```

逐步解析：

**为什么用 try-except？**  因为 `jwt.decode()` 在以下情况都会抛异常：

- token 过期 → `ExpiredSignatureError`
- token 被篡改（签名不对）→ `InvalidSignatureError`
- token 格式不对 → `DecodeError`

这些都是 `PyJWTError`​ 的子类。捕获后返回 `None`，调用方判断"返回 None 就说明 token 无效，返回 401"。

**​`algorithms`​**​ **为什么是列表？**  `jwt.decode` 要求传一个算法列表（即使只有一个），这是安全机制——防止攻击者通过 Header 里声明弱算法来绕过验证。

---

#### **五、完整链路：从登录到验证**

```
【登录阶段】
客户端 → POST /auth/login {username, password}
服务端 → 查数据库，验证密码
       → 密码正确 → create_access_token({"sub": username})
       → 返回 {"access_token": "eyJhbG...", "token_type": "bearer"}

【后续请求阶段】
客户端 → GET /auth/me
         Header: Authorization: Bearer eyJhbG...（把 token 放这里）
         
服务端 → oauth2_scheme 从 Header 提取 token
       → decode_access_token(token) → {"sub": "zhangsan", "exp": ...}
       → 从 payload 取 "sub" 拿到用户名
       → 查数据库找到张三
       → 返回张三的信息
```

---

#### **六、SECRET_KEY 的作用**

`SECRET_KEY` 是整个安全体系的钥匙：

- **签发时**：用它加密生成签名
- **验证时**：用它验证签名是否匹配

如果 `SECRET_KEY` 泄露，任何人都可以伪造合法的 JWT，冒充任何用户。所以生产环境必须用随机长字符串，不能硬编码。

```python
# 开发环境（你的 config.py）
secret_key = "ffffoooeee"  # 随便写

# 生产环境
secret_key = "a3f7b2c9e1d4f8a6b0c3e5d7f9a1b3c5e7d9f1a3b5c7e9d1f3a5b7c9e1d3f5"  # 64位随机
```

---

#### **七、一张图总结两个函数**

```
create_access_token(data)              decode_access_token(token)
        |                                      |
  data.copy()                          jwt.decode(token, KEY, [ALG])
        |                                      |
  加 exp 过期时间                      成功 → return payload
        |                              失败 → return None
  jwt.encode(to_encode, KEY, ALG)             |
        |                              payload = {"sub": "zhangsan", "exp": ...}
  return token字符串                   username = payload["sub"]
```

---

现在知识巩固完了，开始写第一批代码吧——`hash_password`​、`verify_password`​、`create_access_token`​、`decode_access_token`​ 四个函数，加上常量定义和 `oauth2_scheme`。写完贴过来。

### **OAuth2PasswordBearer 完整复习**

---

#### **一、先理解 OAuth2PasswordBearer 解决什么问题**

用户登录后拿到一个 JWT token，后续每次请求都要把这个 token 放在请求头里：

```
GET /auth/me
Authorization: Bearer eyJhbGciOiJIUzI1NiJ9...
```

服务端需要从请求头里把这个 token 字符串提取出来。你可以手动写代码提取：

```python
from fastapi import Request

@router.get("/auth/me")
def me(request: Request):
    auth_header = request.headers.get("Authorization")
    # auth_header = "Bearer eyJhbG..."
    
    token = auth_header.replace("Bearer ", "")
    # token = "eyJhbG..."
    
    payload = decode_access_token(token)
    # ...
```

但每个需要认证的接口都要写这段提取代码，太烦了。`OAuth2PasswordBearer`​ 就是帮你**自动完成这个提取工作**的。

---

#### **二、创建 scheme**

```python
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")
```

这一行做了什么：

1. **创建一个依赖项**：`oauth2_scheme`​ 本身可以当作 `Depends` 的参数使用
2. **定义提取规则**：当某个接口声明了 `Depends(oauth2_scheme)`​，FastAPI 会自动从 `Authorization: Bearer xxx` 头里提取 token 字符串
3. **​`tokenUrl`​**​ **的作用**：告诉 Swagger 文档"用户应该去哪个 URL 登录获取 token"。这个值不影响后端逻辑，只影响 `/docs`​ 页面的 Authorize 按钮行为。当你在 Authorize 弹窗里输入用户名密码，Swagger 会自动向 `tokenUrl` 指定的地址发送 POST 请求

`tokenUrl` 的值必须和你后面写的登录接口路径一致：

```python
# auth.py 里
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

# routers/auth.py 里，登录接口的路径必须和上面一致
@router.post("/login")
# 如果这个 router 在 main.py 里注册时 prefix="/auth"
# 那完整路径就是 /auth/login，和 tokenUrl 对应
```

---

#### **三、怎么用——作为依赖项注入**

`oauth2_scheme`​ 用在 `get_current_user` 函数里：

```python
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(
    token: str = Depends(oauth2_scheme),   # ← 自动提取 token
    db: Session = Depends(get_db),
) -> User:
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(status_code=401, detail="token 无效或过期")
    
    username = payload.get("sub")
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=401, detail="用户不存在")
    
    return user
```

执行流程：

```
请求进来，Header 带 Authorization: Bearer eyJhbG...
    ↓
FastAPI 看到 get_current_user 声明了 Depends(oauth2_scheme)
    ↓
oauth2_scheme 自动从 Header 提取 "eyJhbG..."（去掉 "Bearer " 前缀）
    ↓
token = "eyJhbG..." 注入给 get_current_user
    ↓
decode_access_token(token) 解码
```

如果请求头没有 `Authorization`​，`oauth2_scheme`​ 会**自动返回 401**，不需要你手动处理。

---

#### **四、Swagger 文档里的效果**

`OAuth2PasswordBearer`​ 的另一个重要价值：它让 `/docs`​ 页面出现 **Authorize 按钮**。

```
没有 OAuth2PasswordBearer：
  /docs 页面没有 Authorize 按钮
  每个接口旁边也没有小锁图标

有 OAuth2PasswordBearer：
  /docs 页面顶部出现绿色 "Authorize" 按钮
  需要认证的接口旁边出现小锁图标 🔒
  点 Authorize → 输入用户名密码 → 自动调 tokenUrl 登录 → 存 token
  之后点其他接口的 "Try it out" 会自动带上 token
```

---

#### **五、完整代码位置**

`oauth2_scheme`​ 放在 `auth.py` 里，和常量定义放在一起：

```python
# auth.py

import bcrypt
import jwt
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.config import settings
from app.database import get_db
from app.models import User

# 常量
SECRET_KEY = settings.secret_key
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

# ... 密码哈希函数 ...
# ... JWT 工具函数 ...
# ... 认证依赖函数（第二批要写的） ...
```

---

现在知识补齐了，把 `decode_access_token`​ 的 `return payload`​ 补上，加上 `oauth2_scheme` 那一行，然后我们写第二批——三个认证依赖函数。

crud 函数写 `-> User | None`​ 是因为**返回什么类型就是什么类型**，调用方需要知道；接口函数不写是因为**返回值会被** **​`response_model`​**​ **重新塑形**，写了反而可能冲突。

### **启动命令详解：**​**​`uvicorn app.main:app --reload`​**

---

#### **一、整条命令拆成四段**

```powershell
uvicorn app.main:app --reload
|_____| |__________| |_______|
  ①         ②           ③
```

**①** **​`uvicorn`​**​ **：启动什么**

这是一个 ASGI 服务器程序的名字。装 `fastapi[standard]` 时它自动被装进了你的环境。

**为什么 FastAPI 需要它？**  这里有一个关键认知：**你的** **​`main.py`​**​ **自己不具备监听网络请求的能力**。FastAPI 只是定义了"收到请求后怎么处理"的逻辑（路由、依赖、校验），但"监听 8000 端口、接收浏览器发来的 HTTP 报文、解析字节流"这种脏活，FastAPI 不管。

需要一个专门的服务器程序坐在中间：

```
浏览器发请求
    ↓ HTTP 报文（一堆字节）
uvicorn（接收、解析、转成 Python 对象）
    ↓ 调用
你的 FastAPI app（路由匹配 → 依赖注入 → 执行业务函数）
    ↓ 返回响应对象
uvicorn（把响应对象转回 HTTP 报文）
    ↓
浏览器收到响应
```

**②** **​`app.main:app`​**​ **：去哪找你的 app**

这是最容易困惑的一段。它是 `包路径.模块名:变量名` 的格式，你把它和文件路径对照着看：

```
app.main:app
|_|  |___| |_|
 ①     ②    ③

① app   = 文件夹名（app/ 这个包，对应你的 app/ 目录）
② main  = 文件名去掉 .py（app/main.py）
③ app   = main.py 里那个 FastAPI 实例的变量名（app = FastAPI(...)）
```

对照你的项目结构验证一下：

```
course-platform/
└── app/
    └── main.py      ← 这里面有一行 app = FastAPI(title=settings.app_title)
```

所以 `app.main:app`​ 翻译成人话就是： **"去** **​`app/`​** ​ **文件夹找** **​`main.py`​**​ **，在里面找叫** **​`app`​**​ **的变量"** 。

这也解释了为什么变量名不能乱起——如果你在 `main.py`​ 里写的是 `my_app = FastAPI(...)`​，启动命令就得改成 `uvicorn app.main:my_app`。uvicorn 是靠字符串按图索骥的。

**③**  **​`--reload`​**​ **：开发模式开关**

加上它，uvicorn 会**监视项目里的**  **​`.py`​**​ **文件，一有改动就自动重启**。你改完代码不用手动停掉再启动，保存文件后几秒钟服务就自己更新了。

生产环境**绝对不要加它**——不停重启意味着服务会有一瞬间不可用，而且监视文件变化本身也消耗性能。

---

#### **二、为什么会遇到** **​`ModuleNotFoundError`​**

这是启动时最常见的错误，根因只有一个：**uvicorn 是从你当前所在的目录开始找模块的**。

假设你这样执行：

```powershell
PS E:\AI-Learning> uvicorn app.main:app --reload
```

你的当前目录是 `E:\AI-Learning`​，但 `app/`​ 包在 `E:\AI-Learning\course-platform\app`​。uvicorn 在当前目录下找不到 `app` 这个包 → 报错。

所以启动的**第一守则**：

```powershell
cd E:\AI-Learning\course-platform    # 先进入项目根目录
uvicorn app.main:app --reload         # 再启动
```

项目根目录 = `app/`​ 和 `routers/` 所在的那一层。只要站对了位置，import 链条才能跑通。

---

#### **三、uvicorn 和 fastapi dev 的关系**

之前你试过 `fastapi dev app.main:app`​ 报 `Path does not exist`。这条命令是什么？

`fastapi`​ CLI 是 FastAPI 官方后来推出的命令行工具，底层**仍然是调用 uvicorn**。它额外做了两件事：

1. **自动探测 app 位置**：你只写 `fastapi dev app/main.py`，它自己推断出变量名
2. **显示漂亮的面板**：启动时那个彩色的 FastAPI logo 就是它画的

但你的版本对路径写法比较挑。既然 `uvicorn`​ 命令你已经用顺了，**继续用 uvicorn 就行**，两者效果一模一样。到第 16 步写 Docker 时，生产环境的标准启动命令也是 `uvicorn`​（不带 `--reload`​，加 `--host 0.0.0.0`）。

---

#### **四、启动成功的标志和常用参数**

成功启动后你会看到：

```
INFO:     Will watch for changes in these directories: ['E:\\AI-Learning\\course-platform']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

关键信息解读：

- `http://127.0.0.1:8000`​ → 服务地址，`127.0.0.1`​ 表示**只接受本机访问**，别人连不进来（开发时这正好）
- `Will watch for changes`​ → `--reload` 生效了
- `Application startup complete`​ → 你的 `main.py`​ 全部代码（包括 `create_all`）执行完毕，没有报错

如果 `main.py`​ 里有任何错误（导入失败、语法错误），它会在 `Waiting for application startup` 阶段就崩掉，把报错打出来。

**几个以后用得上的参数**：

```powershell
uvicorn app.main:app --reload --port 8080        # 换端口
uvicorn app.main:app --host 0.0.0.0 --port 8000  # 允许局域网内其他设备访问（部署时用）
```

---

#### **五、一张图记忆**

```
启动命令 = uvicorn + 包名.文件名:变量名 + 选项

先 cd 到项目根目录（app/ 所在的那一层）
再执行 uvicorn app.main:app --reload
看到 Application startup complete 才算成功
浏览器访问 http://127.0.0.1:8000/docs 验证
```

---

启动起来吧，然后按上一轮给你的联调清单开始测试。注册 → 登录 → Authorize → 创建课程，一步一步来，卡在哪一步把报错截图或复制过来。	

### **Docker 部署知识点全景总结**

---

#### **一、为什么需要 Docker——解决"在我机器上能跑"**

项目要在别人机器或服务器上运行，传统方式需要对方装 Python、装依赖、配环境变量，任何环节版本不一致就崩。Docker 的思路是**把整个运行环境（Python + 依赖 + 代码）打包成一个标准化产物**，任何装了 Docker 的机器，一条命令就能跑起来，环境完全一致。

---

#### **二、三个核心概念**

|概念|类比|你项目里的实体|
| -------------------| --------------| --------------------|
|Dockerfile|食谱|6 行指令的文本文件|
|镜像（Image）|冷冻盒饭|`course-platform-api:latest`​、`postgres:16`|
|容器（Container）|加热后的盒饭|`course-platform-api-1`​、`course-platform-db-1`|

关系链：**Dockerfile --(build)--> 镜像 --(run)--> 容器**。镜像是静态的模板，容器是跑起来的实例，一个镜像可以起多个容器。

---

#### **三、Dockerfile 的六个指令**

```dockerfile
FROM python:3.13-slim          # 基础镜像：在别人的镜像上继续搭建
WORKDIR /app                   # 容器内工作目录，后续命令都在这里执行
COPY requirements.txt .        # 先复制依赖清单
RUN pip install --no-cache-dir -r requirements.txt   # 构建期执行：装依赖
COPY . .                       # 再复制全部代码
EXPOSE 8000                    # 声明端口（文档作用）
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]  # 容器启动命令
```

两个必考知识点：

**分层缓存**：Docker 每条指令生成一层，输入没变就复用缓存。先 `COPY requirements.txt`​ 再 `COPY . .`，是为了让"改代码"不至于触发"重装依赖"——依赖层命中缓存，构建从几分钟变几秒钟。

 **​`--host 0.0.0.0`​**​：`127.0.0.1`​ 只接受本机连接，而容器内部就是一个独立的"本机"——监听 127.0.0.1 意味着容器外永远连不进来。`0.0.0.0`​ 接受任意来源，容器外的请求才能到达。这也是生产环境**去掉**  **​`--reload`​** 的地方。

**配套文件**  **​`.dockerignore`​**​：告诉 `COPY . .`​ 哪些文件不进镜像——`.env`​（机密泄露风险）、`courses.db`​（本地开发数据）、`__pycache__`​、`tests/`。

---

#### **四、单容器命令族**

```powershell
docker build -t course-api .     # 按 Dockerfile 构建镜像，-t 起名，. 是上下文目录
docker run -d -p 8000:8000 --name course-api course-api
docker ps                        # 查看运行中的容器
docker logs <容器名>             # 看容器内应用日志（排障第一入口）
docker stop / docker rm          # 停止 / 删除容器
docker images                    # 查看本地镜像列表
```

**端口映射**  **​`-p 8000:8000`​**​：格式是 `宿主机端口:容器端口`。左边是你 Windows 的入口，右边是容器内 uvicorn 监听的端口，含义是"访问本机 8000 → 转发进容器的 8000"。

---

#### **五、docker-compose——多容器编排**

单容器用 `docker run`​ 够了，但 API + PostgreSQL 需要**两个容器协作**：谁管网络？谁先启动？连接信息怎么传？compose 把这些写进一个 YAML 文件，一条命令整体启停。

**核心概念：容器间通信用服务名当主机名**。每个容器是独立的机器，API 容器里的 `localhost`​ 指它自己，不是数据库容器。compose 内部有 DNS，同一个 compose 文件里的服务可以**直接用服务名互相访问**——所以连接串里的主机写成 `@db`​，而不是 `@localhost`：

```
postgresql://postgres:postgres@db:5432/coursedb
```

**compose 文件四大块**：

|配置|作用|你项目里的例子|
| ------| --------------| ------------------------------------|
|`services`|定义每个容器|`db`​（官方镜像）、`api`（本地 build）|
|`environment`|注入环境变量|`DATABASE_URL=postgresql://...@db...`|
|`volumes`|数据持久化|`pgdata` 卷存 PostgreSQL 数据|
|`depends_on`|启动顺序|api 等 db 先启动|

**数据卷的意义**：容器是"用完即弃"的，删除容器里面的一切都没了。数据卷把数据库文件映射到 Docker 管理的持久存储区，容器重建、删除，数据都在。这是"SQLite 数据随容器消失"问题的正式解法。

**​`depends_on`​**​ **的局限**：它只保证 db **先启动**，不保证 db **初始化完成**。api 启动时 PostgreSQL 可能还没就绪，`create_all`​ 连接失败导致 api 退出——所以遇到这种偶发失败，`docker compose restart api` 重启一次就好（生产环境用 healthcheck 根治）。

---

#### **六、配置分层——一套代码两套环境**

这是部署部分最重要的设计思想。pydantic-settings 读取配置的优先级：

```
环境变量（最高）  >  .env 文件  >  config.py 默认值（兜底）
```

- **本地开发**：没有环境变量，命中 `.env` 里的 SQLite 地址
- **Docker 容器**：compose 的 `environment:`​ 块把 `DATABASE_URL`​ 注入成进程环境变量，直接命中最高层，`.env`​ 根本没进镜像（被 `.dockerignore` 排除）

所以切换数据库**不需要改任何配置文件**，环境自动选择配置。验证方法：

```powershell
docker compose exec api env | findstr DATABASE_URL
```

`compose exec` 是"进入运行中的容器执行命令"，是验证容器内部状态的利器。

---

#### **七、compose 命令族（与单容器命令对应）**

```powershell
docker compose up --build -d   # 构建 + 启动全部服务（--build 强制重建镜像）
docker compose ps              # 看本 compose 管理的容器状态
docker compose logs api        # 看某个服务的日志
docker compose exec api env    # 进容器执行命令
docker compose restart api     # 重启单个服务
docker compose down            # 停止并删除所有容器（数据卷保留）
```

心智模型：**进入 compose 时代后，忘掉手动** **​`docker run`​**，统一管理，避免"两套容器体系"的混乱（你当时 8000 端口被旧容器占用，就是手动容器和 compose 容器打架的结果）。

---

#### **八、排障方法论——这次实战的四个病例**

|症状|病因|解法|
| -------------------| -----------------------------------------------| -----------------------------------------------------|
|拉镜像报 `unexpected EOF`|国内访问 Docker Hub 网络中断|Settings → Docker Engine 配 `registry-mirrors` 加速器|
|显示 Pulled 却 `No such image`|Docker Desktop 的 containerd 存储命名空间问题|Settings → General 取消 containerd 勾选，或重新 `docker pull`|
|`port is already allocated`|旧的 `docker run` 容器占用 8000|`docker stop + rm` 旧容器，统一用 compose 管理|
|`invalid connection option "check_same_thread"`|SQLite 专属参数被传给了 PostgreSQL|`database.py`​ 里按 `database_url.startswith("sqlite")` 条件传参|

第四条最有普遍性：**为某个数据库写的连接参数，换数据库时必须做条件隔离**。通用排查链路记住这个顺序：

```
容器不在 → docker compose ps 看状态
启动即退 → docker compose logs <服务> 读 Traceback 最后一行
镜像问题 → docker images 确认存在性 → 网络/存储层
端口问题 → docker ps 找占用者
```

---

#### **九、一句话主线**

把这次部署压缩成一句话：**Dockerfile 定义环境 → build 成镜像 → compose 编排多容器并注入配置 → 服务名互联、数据卷持久化、环境变量覆盖配置**。掌握这条主线，以后部署任何"应用 + 数据库"的项目都是同一个套路，啊 sir。

### **在线课程平台项目：全知识点与注意点总复盘**

啊 sir，这个总结我按"知识线"和"错误线"两条线来做。知识线回答"这个项目用了什么技术"，错误线回答"你亲身踩过哪些坑"——后者才是你独有的学习资产。

---

## **一、知识线：十一层技术栈**

### **1. 配置管理（config.py + .env）**

核心是 pydantic-settings 的**三层读取优先级**：环境变量 > `.env`​ 文件 > 代码默认值。本地开发命中 `.env`​ 的 SQLite，Docker 容器里 compose 注入的 `DATABASE_URL`​ 直接命中最高层——**一套代码两套环境，不用改任何文件**。这就是"配置与代码分离"的意义。机密（SECRET_KEY）永远只放 `.env`​，且 `.env` 不进 git、不进镜像。

### **2. 数据库连接层（database.py）**

四件套：`create_engine`​（连接池）、`sessionmaker`​（会话工厂）、`DeclarativeBase`​（模型基类）、`get_db`​（依赖生成器）。`get_db`​ 用 `yield` 实现"请求开始给 session，请求结束自动关闭"，这是 FastAPI 管理资源生命周期的标准模式。

### **3. 模型层（models.py）**

`Mapped[int]`​ 类型注解声明字段，`ForeignKey`​ 建外键，`relationship`​ 建对象级关联（`course.instructor`​ 直接拿到 User 对象）。四张表的关系：User 一对多 Course、Enrollment 和 Review 是连接表。枚举用 `(str, Enum)` 双继承，让 Python 枚举值和数据库字符串无缝互转。

### **4. Schema 层（schemas.py）**

Pydantic v2 的核心是**模型拆分**：同一个"用户"概念拆成 `UserCreate`​（入参，含密码）、`UserOut`​（出参，不含密码）、`UserBrief`​（嵌套用）。`from_attributes = True`​ 让 Pydantic 能直接读取 SQLAlchemy 对象——嵌套序列化（课程详情里带出 instructor 对象）全靠它。`Field(min_length=6)`​、`EmailStr`​ 等约束在请求进入函数**之前**就拦截非法数据。

### **5. 异常层（exceptions.py）**

自定义异常把 HTTP 语义封装成业务语言：`CourseNotFound()`​（404）、`AlreadyEnrolled()`​（400）、`PermissionDenied()`（403）。路由代码读起来像业务文档，而不是到处散落的状态码数字。

### **6. 认证层（auth.py）**

三条知识链：

- **密码**：bcrypt 哈希需要 bytes↔str 双向转码，salt 自动生成，不可逆存储。
- **JWT**：签发时 `copy()`​ + 注入 `exp`​，解码时 try-except 捕获 `PyJWTError`，过期和篡改统一返回 None。
- **OAuth2**：`OAuth2PasswordBearer(tokenUrl=...)`​ 一石二鸟——自动从 `Authorization: Bearer` 头提取 token，同时让 Swagger 出现 Authorize 按钮。

最有价值的是**依赖链设计**：`get_current_user`​（你是谁）→ `get_current_instructor`​ / `get_current_student`​（你有没有角色）。接口声明一个 `Depends(get_current_instructor)`，FastAPI 自动执行整条链，每层是一道关卡。

### **7. CRUD 层（crud.py）**

最难的 `get_courses`​ 展示了 SQLAlchemy 的**动态查询构建**：`query.filter()`​ 返回新对象不立即执行，可以链式叠加搜索（`ilike`​ 模糊匹配）、过滤、排序，最后 `.all()`​ 才执行 SQL。`total = query.count()`​ 必须在 `offset/limit`​ **之前**算，否则拿到的是当前页数量而不是总数。

PATCH 语义的标准实现：`model_dump(exclude_unset=True)`​ 只取用户传了的字段 + `setattr` 循环赋值——没传的字段纹丝不动。

### **8. 路由层（routers/）**

- `APIRouter`​ 拆分模块，`main.py`​ 用 `include_router(prefix=, tags=)`​ 统一挂载，prefix 和内部路径是**拼接关系**。
- `response_model=UserOut` 是安全闸门：即使返回带密码的 ORM 对象，敏感字段也会被自动过滤。
- 权限检查的黄金顺序：**先查存在性（404），再查归属权（403）** ——顺序反了会对 None 取属性直接 500。
- 登录接口的安全细节：用户不存在和密码错误**返回同一条 401 信息**，防止攻击者探测已注册用户名。

### **9. 应用入口（main.py）**

中间件是洋葱模型：`@app.middleware("http")`​ 用于函数式中间件（计时），`app.add_middleware`​ 用于类中间件（CORS），`call_next`​ 前后分别是请求阶段和响应阶段。一个隐蔽的顺序陷阱：`Base.metadata.create_all()`​ 必须放在能**间接导入 models 的代码之后**执行，否则 metadata 是空的，一张表都建不出来。

### **10. 测试（pytest）**

- `TestClient` 不需要真启动服务器就能发请求。
- `app.dependency_overrides[get_db] = override_get_db`​ 是测试隔离的核心——测试期间把所有数据库依赖**整体换到内存库**。
- fixture 链（`client`​ → `instructor_token`​ → `course_id`）和 FastAPI 的 Depends 是同一个思想。
- 三个硬知识点：`:memory:`​ 必须配 `StaticPool`​（否则 TestClient 的线程拿到的是另一个空库）；`autouse=True`​ + 建表/删表保证用例隔离；register 用 `json=`​、login 用 `data=`（JSON 请求体 vs 表单格式，混用必 422）。

### **11. Docker 部署**

主线一句话：**Dockerfile 定义环境 → build 成镜像 → compose 编排多容器**。要点：分层缓存（先 COPY requirements 再 COPY 代码）、`--host 0.0.0.0`​（容器内 127.0.0.1 外部不可达）、容器间用**服务名**互访（`@db`​ 而非 `@localhost`​）、数据卷解决"容器删数据丢"、`depends_on` 只管启动顺序不管就绪。

---

## **二、错误线：你的个人踩坑档案**

这部分比知识线珍贵——每个坑你都真实踩过，记忆比看十遍教程都深。

### **反复发作型（同一个根因犯了 5 次）**

**方法引用 vs 方法调用**：`.first`​、`.all`​、`.asc`​、`.desc`​、`.items`​ 全部漏过括号。根因一句话：**不加括号拿到的是方法对象本身，加括号才是执行它拿结果**。这个错误你从 `auth.py`​ 一路犯到 `crud.py`，最后才根治。以后再写链式调用，条件反射检查括号。

### **逻辑反转型（最危险，能跑但结果错）**

- `decode_access_token`​ 解码成功却没 `return payload`——成功和失败都返回 None，认证系统形同虚设。
- `get_enrollment` 里"查不到就抛 AlreadyEnrolled"——条件判断完全写反，报名系统逻辑颠倒。
- 删除评价先查权限再查存在性——`None.student_id` 直接 AttributeError。

这类 bug 的共同点：**代码能跑，测试能骗过人，只有仔细想"每个分支的语义"才能发现**。应对方法是写代码时心里默念每个 if 的"是"和"否"分别意味着什么。

### **复制粘贴型（改了一半）**

`delete_enrollment`​ 和 `delete_review`​ 复制 `delete_course`​ 模板后，忘了把 `get_course`​ 换成对应的查询函数——拿报名 id 去课程表查，可能删掉一门无辜的课。教训：**复制代码后立刻检查所有函数名、参数、变量是否匹配新场景**。

### **语义混乱型（HTTP 状态码）**

创建课程写 200（应 201）、更新课程改成 201（应 200）、密码错误用 422（应 401）、评价不存在用 403（应 404）。状态码是 API 对外的语言，口诀记牢：**POST 创建 201、PATCH 更新 200、DELETE 删除 204、找不到 404、无权限 403、未认证 401、校验失败 422**。

### **环境切换型（换环境就炸）**

`check_same_thread`​ 是 SQLite 专属参数，容器里换成 PostgreSQL 后驱动直接拒连。规律：**凡是为特定环境写的配置，换环境时必须条件隔离**（`if database_url.startswith("sqlite")`）。

### **结构理解型（问出来的比错出来的好）**

你主动问过的好问题：`tuple[list[Course], int]`​ 的含义、`-> User | None`​ 为什么接口函数不写、`status_code=201`​ 的作用、为什么出现 `courses.db`​、配置要不要改。这些问题说明你在**追根因而不是死记代码**，这是从"会写"到"懂"的分水岭，保持住。

---

## **三、能力层面的三个跃迁**

最后跳出代码本身。这个项目你真正练出来的不是"会写 FastAPI"，而是三件事：

**读日志排障的能力**。从最开始 `ModuleNotFoundError`​ 不知所措，到最后能对着 `docker compose logs api`​ 的几十行 Traceback 一路读到底部揪出 `invalid connection option`——后端工程师日常一半的工作就是这个，你已经入门了。

**分层设计的思维**。路由管 HTTP、crud 管 SQL、schemas 管校验、exceptions 管语义，每层只干自己的事。你的登录接口只有五行，是因为脏活全在下面几层干完了——这就是架构的意义。

**工程化意识**。配置与代码分离、测试隔离、密码安全、异常语义化、容器编排——这些都不是语法，是决定代码能不能上生产的东西。教程里学得到语法，只有真踩过坑才学得到这些。

---

一句话收束整个项目，啊 sir：**你从"能跑就行"的单文件脚本，走到了"分层、可测、可部署"的工程级 API**。简历上那句"独立完成 FastAPI + PostgreSQL 课程平台，JWT 认证 + RBAC 权限 + 18 个 pytest 用例 + Docker Compose 编排"，每一个字都是你亲手敲出来、亲手 debug 出来的。下次想加 Alembic 迁移、Redis 缓存或者写个前端，随时回来。
