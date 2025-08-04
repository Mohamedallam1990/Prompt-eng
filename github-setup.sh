#!/bin/bash

# Prompt-eng - GitHub Setup Script
echo "Setting up GitHub repository for Prompt-eng..."

# Check if Git is installed
if ! command -v git &> /dev/null; then
    echo "Error: Git is not installed. Please install Git first."
    exit 1
fi

# Initialize Git repository if not already initialized
if [ ! -d ".git" ]; then
    echo "Initializing Git repository..."
    git init
else
    echo "Git repository already initialized."
fi

# Add all files to Git
echo "Adding files to Git..."
git add .

# Commit changes
echo "Committing files..."
git commit -m "Initial commit of Prompt-eng"

echo ""
echo "Local Git repository setup complete!"
echo ""
echo "To push to GitHub:"
echo "1. Create a new repository on GitHub (https://github.com/new)"
echo "2. Run the following commands to connect and push to your GitHub repository:"
echo "   git remote add origin https://github.com/Mohamedallam1990/Prompt-eng.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""