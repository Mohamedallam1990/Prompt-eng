@echo off
REM AI Prompt Engineer Pro - Setup Script for Windows
echo Setting up AI Prompt Engineer Pro...

REM Check if Docker is installed
docker --version > nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo Error: Docker is not installed. Please install Docker first.
    exit /b 1
)

REM Check if Docker Compose is installed
docker-compose --version > nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo Error: Docker Compose is not installed. Please install Docker Compose first.
    exit /b 1
)

REM Check if .env file exists, create from template if not
if not exist .env (
    echo Creating .env file from template...
    if exist .env.example (
        copy .env.example .env
        echo Please edit the .env file with your API keys and configuration.
    ) else (
        echo Warning: .env.example not found. Please create a .env file manually.
    )
)

REM Build and start the containers
echo Building and starting containers...
docker-compose up -d --build

REM Wait for services to be ready
echo Waiting for services to be ready...
timeout /t 10 /nobreak > nul

REM Run database migrations
echo Running database migrations...
docker-compose exec backend alembic upgrade head

echo.
echo Setup completed successfully!
echo Frontend: http://localhost:3000
echo Backend API: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.
echo Default admin credentials:
echo Email: admin@example.com
echo Password: Check your .env file for FIRST_SUPERUSER_PASSWORD