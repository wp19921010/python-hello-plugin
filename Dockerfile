FROM python:3.12-slim

WORKDIR /app

COPY app.py requirements.txt Procfile README.md ./

RUN python -m py_compile app.py

EXPOSE 8000

CMD ["python", "app.py"]
