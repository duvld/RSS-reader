FROM python:3.14.10-slim-trixie

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

RUN groupadd --gid 1000 app \
    && useradd --uid 1000 --gid app --create-home app \
    && mkdir -p /data \
    && chown -R app:app /data

COPY . .

USER app

CMD ["python", "rss_reader/manage.py", "runserver", "0.0.0.0:8000"]
