FROM python:3.14.10-slim-trixie

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "rss_reader/manage.py", "runserver", "0.0.0.0:8000"]
