FROM python:3.11.14-alpine3.23

RUN apk add --no-cache curl \
    && curl -LsSf https://astral.sh/uv/install.sh | sh \
    && mv /root/.local/bin/uv /usr/local/bin/uv

WORKDIR /App

COPY . .

RUN uv sync --frozen --no-dev

CMD ["uv", "run", "gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "--timeout", "120", "main:app"]
