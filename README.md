# Flask Docker App

This project is a simple Flask web app containerized with Docker.
It uses environment variables for configuration and automates builds using GitHub Actions.

## Features
- Flask app with `/` and `/health` routes
- Dockerfile + docker-compose support
- GitHub Actions workflow for build automation
- Dependabot for dependency management

## Environment Variables
- `APP_MESSAGE`: Message displayed on homepage
- `APP_HEALTH`: Health status displayed on `/health` route

## Run Locally
```bash
docker compose up --build
```

## Author
Jashandeep Singh
Lambton College – Computer Programming
