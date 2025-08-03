# Contributing to AI Prompt Engineer Pro

Thank you for your interest in contributing to AI Prompt Engineer Pro! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment for everyone.

## How to Contribute

### Reporting Bugs

Before submitting a bug report:

1. Check the issue tracker to see if the bug has already been reported
2. If not, create a new issue with a descriptive title and detailed information:
   - Steps to reproduce the issue
   - Expected behavior
   - Actual behavior
   - Screenshots if applicable
   - Environment details (OS, browser, etc.)

### Suggesting Features

Feature suggestions are welcome! Please provide:

1. A clear description of the feature
2. The motivation behind it
3. How it would benefit users
4. Any implementation ideas you have

### Pull Requests

1. Fork the repository
2. Create a new branch from `main`
3. Make your changes
4. Run tests to ensure your changes don't break existing functionality
5. Submit a pull request with a clear description of the changes

## Development Setup

### Prerequisites

- Docker and Docker Compose
- Git

### Local Development

1. Clone your fork of the repository
2. Create a `.env` file based on `.env.example`
3. Run `docker-compose up -d` to start the development environment
4. Make your changes
5. Run tests to ensure everything works

## Coding Standards

### Backend (Python)

- Follow PEP 8 style guide
- Use type hints
- Write docstrings for functions and classes
- Include unit tests for new functionality

### Frontend (TypeScript/React)

- Follow the project's ESLint configuration
- Use functional components with hooks
- Write unit tests for components
- Follow the existing folder structure

## Testing

### Backend

Run tests with:

```bash
docker-compose exec backend pytest
```

### Frontend

Run tests with:

```bash
docker-compose exec frontend npm test
```

## Documentation

Please update documentation when making changes:

- Update README.md if necessary
- Add or update docstrings
- Update API documentation if endpoints change

## Review Process

1. All pull requests require at least one review before merging
2. Address any feedback from reviewers
3. Ensure CI checks pass
4. Once approved, a maintainer will merge your changes

## Thank You

Your contributions help make AI Prompt Engineer Pro better for everyone. We appreciate your time and effort!