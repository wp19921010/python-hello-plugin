# Python Hello Plugin

This is a minimal Python plugin repository for testing the `plugin-platform` Docker deployment flow.

## What it provides

- `GET /` returns a JSON greeting
- `GET /health` returns a JSON health check payload
- no third-party Python dependencies
- a repo-local `Dockerfile` so the platform can use `buildPack = dockerfile`

## Local run

```bash
python3 app.py
```

Open:

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/health`

## Docker run

```bash
docker build -t python-hello-plugin .
docker run --rm -p 18000:8000 python-hello-plugin
```

Then open:

- `http://127.0.0.1:18000/`
- `http://127.0.0.1:18000/health`

## plugin-platform suggested fields

- source type: `git`
- runtime language: `python`
- deploy mode: `docker`
- build pack: `dockerfile`
- dockerfile path: `Dockerfile`
- git ref: `main`
- detected start command: `python app.py`
- detected port: `8000`
- container port: `8000`

## Suggested target settings

- deploy path: `/opt/plugin-platform/apps/python-hello-plugin`
- container name: `python-hello-plugin`
- publish port: `18000`
- health check url: `http://YOUR_SERVER_IP:18000/health`
