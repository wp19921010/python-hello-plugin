# plugin-platform Setup Guide

This file shows a practical way to import and deploy this repository with the current `plugin-platform` Docker flow.

## 1. Push this sample to your own Git repository

Example:

```bash
cd /private/tmp/python-hello-plugin
git init
git checkout -b main
git add .
git commit -m "init python hello plugin"
git remote add origin <your-git-repo-url>
git push -u origin main
```

## 2. Create the plugin in plugin-platform

Recommended values:

- plugin name: `Python Hello Plugin`
- category: `tool`
- version: `v1.0.0`
- author: your name
- runtime language: `python`
- source type: `git`
- git url: your repository URL
- git ref: `main`
- deploy mode: `docker`
- build pack: `dockerfile`
- dockerfile path: `Dockerfile`
- detected start command: `python app.py`
- detected port: `8000`
- config description: any short README-style description
- publish status: published

Notes:

- The current platform only allows Docker deploy tasks for Git-source plugins.
- This repository includes `requirements.txt` and `Procfile`, which helps the repository analyzer identify Python and the default start command.

## 3. Add a deployment server

The current backend expects:

- SSH private key authentication
- a server with `docker` installed
- a server with `git` installed
- a server reachable by your Deploy Runner

Suggested target host prerequisites:

```bash
docker --version
git --version
mkdir -p /opt/plugin-platform/apps
```

## 4. Create a deploy target

Recommended values:

- environment: `prod`
- deploy path: `/opt/plugin-platform/apps/python-hello-plugin`
- container name: `python-hello-plugin`
- publish port: `18000`
- container port: `8000`
- health check url: `http://YOUR_SERVER_IP:18000/health`
- package type: `docker`
- deploy mode: `docker`
- set as default: yes

Optional environment variables:

```txt
PORT=8000
```

## 5. Start the Deploy Runner

The platform Web is not enough by itself. You also need:

```bash
pnpm deploy:runner
```

Recommended environment:

```txt
DEPLOY_RUNNER_MODE=ssh
MYSQL_URL=...
DEPLOY_SECRET_KEY=...
```

## 6. Trigger deployment

In the plugin deploy workspace:

1. open the plugin
2. create or select the deploy target
3. click deploy
4. watch task logs

## 7. Expected runtime behavior

With the current codebase, the Runner will:

1. connect to the target server over SSH
2. verify `docker` and `git`
3. clone the repository into a remote temporary workspace
4. run `docker build -t plugin-platform/python-hello-plugin:<task-id> -f Dockerfile .`
5. remove the old container if it exists
6. start a new container with port mapping `18000:8000`
7. call the health check URL until it returns success or times out

## 8. Troubleshooting

If deployment fails, the most likely causes are:

- the target server cannot pull Docker base images
- the target server does not have Docker or Git
- the health check URL is not reachable from the Runner machine
- the SSH key does not match the target host
- the publish port is already occupied
