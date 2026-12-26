FROM python:3.12-slim AS builder

WORKDIR /build

COPY requirements.txt .

# If a package needs compiling, install build tools here in the builder only:
# RUN apt-get update && apt-get install -y --no-install-recommends build-essential libpq-dev

RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim AS runtime

WORKDIR /app

RUN useradd --create-home appuser \
    && chown appuser:appuser /app

COPY --from=builder /install /usr/local

COPY --chown=appuser:appuser app.py .

USER appuser

EXPOSE 8000

CMD ["python", "app.py"]