# 1. 选一个基础镜像（别人的镜像是起点，就像炒菜先有锅）
#    提示：官方有 python:3.13-slim 镜像，slim 版体积小
FROM python:3.13-slim

# 2. 设置容器内的工作目录，后续命令都在这里执行
WORKDIR /app

# 3. 先只复制 requirements.txt 并安装依赖
#    （为什么先装依赖再复制代码？答案在下面）
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. 再把全部项目代码复制进去
COPY . .

# 5. 声明容器对外暴露的端口
EXPOSE 8000

# 6. 容器启动时执行的命令——想想你平时怎么启动的？
#    生产环境不要 --reload，要加 --host 0.0.0.0（为什么？看下面）
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
