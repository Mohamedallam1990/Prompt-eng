@echo off
REM AI Prompt Engineer Pro - GitHub Setup Script for Windows
echo Setting up GitHub repository for AI Prompt Engineer Pro...

REM Check if Git is installed
git --version > nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo Error: Git is not installed. Please install Git first from https://git-scm.com/downloads
    exit /b 1
)

REM Initialize Git repository if not already initialized
if not exist .git (
    echo Initializing Git repository...
    git init
) else (
    echo Git repository already initialized.
)

REM Add all files to Git
echo Adding files to Git...
git add .

REM Commit changes
echo Committing files...
git commit -m "Initial commit of AI Prompt Engineer Pro"

echo.
echo Local Git repository setup complete!
echo.
echo To push to GitHub:
echo 1. Create a new repository on GitHub (https://github.com/new)
echo 2. Run the following commands to connect and push to your GitHub repository:
echo    git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY-NAME.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo Replace YOUR-USERNAME and YOUR-REPOSITORY-NAME with your actual GitHub username and repository name.