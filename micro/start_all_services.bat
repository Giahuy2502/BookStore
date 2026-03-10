@echo off
echo ===================================
echo Starting BookStore Microservices
echo ===================================
echo.

cd /d %~dp0
docker compose up --build
