FROM python:3-slim
WORKDIR /app
COPY donation ./donation
COPY main.py .
CMD ["python", "main.py"]
