FROM python:3.12-slim
WORKDIR /app
COPY ["cliente XML-RPC.py", "."]
RUN python -m pip install --no-cache-dir flask requests
CMD ["python", "./cliente XML-RPC.py"]
