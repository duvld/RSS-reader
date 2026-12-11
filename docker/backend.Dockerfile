FROM python:3.14.10-slim-trixie

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends sqlite3 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install -r requirements.txt

RUN groupadd --gid 1000 app \
    && useradd --uid 1000 --gid app --create-home app \
    && mkdir -p /data \
    && chown -R app:app /data

COPY . .

USER app

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
