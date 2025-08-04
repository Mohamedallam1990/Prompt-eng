# Prompt-eng

A SaaS platform that democratizes AI prompt engineering and workflow automation for organizations of all sizes.

## Overview

Prompt-eng transforms complex AI prompt engineering and workflow automation into an accessible self-service platform. Based on the expertise of professional AI consultants, this platform enables organizations to:

- Design and optimize AI prompts for specific business use cases
- Create automated workflows integrating AI with business tools
- Train teams on prompt engineering best practices
- Track and improve AI performance metrics

## Core Modules

1. **Prompt Studio** - Create, test, and optimize AI prompts
2. **Workflow Designer** - Build automated AI workflows with no-code tools
3. **Training Center** - Learn prompt engineering through interactive tutorials
4. **Analytics Dashboard** - Track performance and get optimization insights

## Technical Architecture

- **Frontend**: React (TypeScript) + Next.js, Tailwind CSS
- **Backend**: Python (FastAPI), SQLAlchemy ORM
- **AI Core**: OpenAI GPT models, Hugging Face Transformers
- **Database**: PostgreSQL (structured data), Redis (caching)
- **Infrastructure**: Docker, Docker Compose

## Getting Started

### Prerequisites

- Docker and Docker Compose
- OpenAI API key (for AI functionality)
- Hugging Face API key (optional, for additional models)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Mohamedallam1990/Prompt-eng.git
   cd Prompt-eng
   ```

2. Create a `.env` file in the root directory with the following variables:
   ```
   # API Keys
   OPENAI_API_KEY=your_openai_api_key
   HUGGINGFACE_API_KEY=your_huggingface_api_key
   
   # Security
   SECRET_KEY=your_secret_key_here
   
   # Database
   POSTGRES_USER=postgres
   POSTGRES_PASSWORD=postgres
   POSTGRES_DB=ai_prompt_engineer
   POSTGRES_SERVER=db
   POSTGRES_PORT=5432
   
   # Redis
   REDIS_HOST=redis
   REDIS_PORT=6379
   
   # Frontend
   FRONTEND_URL=http://localhost:3000
   ```

3. Start the application using Docker Compose:
   ```bash
   docker-compose up -d
   ```

4. Access the application:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Development

### Backend Development

The backend is built with FastAPI and follows a modular architecture:

- `app/api`: API routes and dependencies
- `app/core`: Core functionality and configuration
- `app/db`: Database setup and session management
- `app/models`: SQLAlchemy ORM models
- `app/schemas`: Pydantic schemas for request/response validation
- `app/services`: Business logic services

To run migrations:

```bash
docker-compose exec backend alembic revision --autogenerate -m "description"
docker-compose exec backend alembic upgrade head
```

### Frontend Development

The frontend is built with Next.js and React:

- `src/components`: Reusable UI components
- `src/pages`: Next.js pages and routes
- `src/services`: API client services
- `src/hooks`: Custom React hooks
- `src/utils`: Utility functions

## Features

### Prompt Studio

- Create, edit, and version control prompts
- Test prompts with different AI models
- Use variables for dynamic prompt generation
- Organize prompts with categories and tags

### Workflow Designer

- Create multi-step AI workflows
- Connect prompts with conditional logic
- Transform data between workflow steps
- Execute and monitor workflow runs

### Training Center

- Learn prompt engineering best practices
- Complete interactive tutorials and exercises
- Access curated resources and examples
- Track learning progress

### Analytics Dashboard

- Monitor prompt and workflow performance
- Track token usage and response times
- Get AI-powered optimization suggestions
- View usage trends and patterns

## GitHub Integration

This project includes scripts and templates for GitHub integration:

- **GitHub Setup Scripts**: Use `github-setup.bat` (Windows) or `github-setup.sh` (Linux/macOS) to initialize a Git repository
- **GitHub Actions**: CI/CD workflows for automated testing and building
- **Issue Templates**: Structured templates for bug reports and feature requests
- **Pull Request Template**: Guidelines for submitting pull requests

The project is hosted on GitHub at: [https://github.com/Mohamedallam1990/Prompt-eng.git](https://github.com/Mohamedallam1990/Prompt-eng.git)

For detailed instructions, see the [GitHub Integration Guide](GITHUB.md).

## License

This project is licensed under the MIT License - see the LICENSE file for details.