FROM python:3.12-slim

WORKDIR /app
COPY app/ ./app
RUN pip install --no-cache-dir fastapi uvicorn[standard] loguru

# Jalankan API + tulis log JSON ke /var/log/app/app.log
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
