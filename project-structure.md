# AI Prompt Engineer Pro - Project Structure

```
ai-prompt-engineer-pro/
├── frontend/                  # React + Next.js frontend application
│   ├── public/                # Static assets
│   ├── src/
│   │   ├── components/        # Reusable UI components
│   │   │   ├── prompt-studio/  # Prompt editing components
│   │   │   ├── workflow/       # Workflow designer components
│   │   │   ├── training/       # Training module components
│   │   │   └── analytics/      # Analytics dashboard components
│   │   ├── pages/             # Next.js pages
│   │   ├── styles/            # CSS and styling
│   │   ├── hooks/             # Custom React hooks
│   │   ├── utils/             # Utility functions
│   │   ├── context/           # React context providers
│   │   └── services/          # API client services
│   ├── package.json
│   ├── next.config.js
│   └── Dockerfile            # Frontend Docker configuration
│
├── backend/                   # Python FastAPI backend
│   ├── alembic/               # Database migration scripts
│   ├── app/
│   │   ├── api/               # API routes and dependencies
│   │   │   ├── routes/        # API endpoint definitions
│   │   │   │   ├── ai.py      # AI model endpoints
│   │   │   │   ├── analytics.py # Analytics endpoints
│   │   │   │   ├── auth.py    # Authentication endpoints
│   │   │   │   ├── prompt.py  # Prompt management endpoints
│   │   │   │   ├── training.py # Training module endpoints
│   │   │   │   ├── user.py    # User management endpoints
│   │   │   │   └── workflow.py # Workflow management endpoints
│   │   │   ├── api.py         # API router configuration
│   │   │   └── deps.py        # API dependencies
│   │   ├── core/              # Core functionality
│   │   │   ├── config.py      # Application configuration
│   │   │   └── security.py    # Security utilities
│   │   ├── db/                # Database setup
│   │   │   ├── base.py        # Base database models
│   │   │   ├── session.py     # Database session management
│   │   │   └── init_db.py     # Database initialization
│   │   ├── models/            # SQLAlchemy ORM models
│   │   │   ├── prompt.py      # Prompt model
│   │   │   ├── user.py        # User model
│   │   │   └── workflow.py    # Workflow model
│   │   ├── schemas/           # Pydantic schemas
│   │   │   ├── prompt.py      # Prompt schemas
│   │   │   ├── user.py        # User schemas
│   │   │   └── workflow.py    # Workflow schemas
│   │   └── services/          # Business logic services
│   │       ├── ai.py          # AI model service
│   │       └── workflow_engine.py # Workflow execution engine
│   ├── requirements.txt       # Python dependencies
│   └── Dockerfile            # Backend Docker configuration
│
├── .env                      # Environment variables (gitignored)
├── .env.example              # Example environment variables
├── .gitignore                # Git ignore configuration
├── docker-compose.yml        # Docker Compose configuration
├── Makefile                  # Development convenience commands
├── README.md                 # Project overview
├── CONTRIBUTING.md           # Contribution guidelines
├── LICENSE                   # MIT License
├── setup.sh                  # Linux/macOS setup script
└── setup.bat                 # Windows setup script
```

This structure organizes the project into two main components:

1. **Frontend** - React application with Next.js for server-side rendering
2. **Backend** - Python FastAPI service for API endpoints and business logic

The application is containerized using Docker and Docker Compose for easy development and deployment.

## Key Components

### Backend

- **API Routes**: Organized by feature (auth, users, prompts, workflows, etc.)
- **Models**: SQLAlchemy ORM models for database entities
- **Schemas**: Pydantic schemas for request/response validation
- **Services**: Business logic implementation
- **Database**: PostgreSQL with SQLAlchemy ORM and Alembic migrations

### Frontend

- **Components**: Reusable UI components organized by feature
- **Pages**: Next.js pages for routing
- **Services**: API client services for backend communication
- **Hooks**: Custom React hooks for shared logic
- **Context**: React context providers for state management

### Infrastructure

- **Docker**: Containerization for consistent development and deployment
- **Docker Compose**: Multi-container orchestration for local development
- **Environment Variables**: Configuration through .env files