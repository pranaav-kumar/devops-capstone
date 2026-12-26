
FROM python:3.12-slim

WORKDIR /app

RUN groupadd --system app && useradd --system --gid app --create-home app && mkdir -p /data && chown -R app:app /app /data

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=app:app app.py .

USER app

ENV DATA_DIR=/data

EXPOSE 5000

CMD ["python", "app.py"]
