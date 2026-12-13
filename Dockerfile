# 城市结构 · Urban Fabric —— 查询 CLI 的容器镜像
# 构建：docker build -t urban-fabric .
# 使用：docker run --rm urban-fabric --city 广州
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONIOENCODING=utf-8 \
    LANG=C.UTF-8

LABEL org.opencontainers.image.title="urban-fabric" \
      org.opencontainers.image.description="城市建筑数据集与零依赖查询/校验工具" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.source="https://github.com/chloe586321/urban-fabric"

WORKDIR /app

COPY data ./data
COPY docs ./docs
COPY examples ./examples
COPY scripts ./scripts
COPY tests ./tests
COPY README.md LICENSE ./

# 以非 root 用户运行，容器内不写入任何状态
RUN useradd --create-home --uid 10001 appuser \
    && chown -R appuser:appuser /app
USER appuser

ENTRYPOINT ["python", "examples/query.py"]
CMD ["--help"]
