FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 DAT_RUNTIME_ROOT=/app/runtime
RUN apt-get update && apt-get install -y --no-install-recommends fonts-dejavu-core && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY product-research/runtime/v3.1.1/requirements-tested.txt /app/requirements-runtime.txt
COPY product-research/mcp/requirements.txt /app/requirements-mcp.txt
RUN pip install --no-cache-dir -r requirements-runtime.txt -r requirements-mcp.txt
COPY product-research/runtime/v3.1.1 /app/runtime
COPY product-research/mcp/server.py product-research/mcp/oauth_resource.py /app/
RUN python /app/runtime/install.py --verify-only && useradd --system --uid 10001 dat
USER 10001
EXPOSE 8787
CMD ["python","/app/server.py"]
