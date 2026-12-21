# Stage 1: Build cross-platform React + Sigma.js Web UI
FROM node:22-slim AS web-builder
WORKDIR /app/frontend
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

# Stage 2: Python 3.12 runtime + CellWiki API + clean dual KB snapshots
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1     CELLWIKI_WEB_DIST=/app/frontend/dist

RUN apt-get update && apt-get install -y --no-install-recommends git     && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY pyproject.toml VERSION README.md schema.md ./
COPY src/ ./src/
RUN pip install --no-cache-dir .

COPY --from=web-builder /app/frontend/dist /app/frontend/dist
COPY data/CellWiki-woAB /data/CellWiki-woAB
COPY data/CellWiki-wAB /data/CellWiki-wAB

RUN for kb in /data/CellWiki-woAB /data/CellWiki-wAB; do       git -C "$kb" init -b main &&       git -C "$kb" config user.email "snapshot@cellwiki.local" &&       git -C "$kb" config user.name "CellWiki Snapshot" &&       git -C "$kb" add -A &&       git -C "$kb" commit -m "init: CellWiki snapshot" >/dev/null;     done

EXPOSE 8000
CMD ["cellwiki", "serve", "--workspace", "/data/CellWiki-wAB", "--host", "0.0.0.0", "--port", "8000", "--web"]
