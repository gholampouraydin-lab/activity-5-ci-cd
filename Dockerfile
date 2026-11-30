FROM python:3.12-slim
WORKDIR /app
COPY calculator.py ./
COPY tests/ ./tests/
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "-c", "from calculator import add; print('2 + 3 =', add(2, 3))"]
