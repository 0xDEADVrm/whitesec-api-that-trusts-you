FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLAG="whitesec{!D0R_@cc3ss_#@ck}"

EXPOSE 5000

CMD ["python", "app.py"]