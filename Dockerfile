FROM python:3.12-alpine
WORKDIR /app
COPY src/*.py ./
USER 65534:65534
