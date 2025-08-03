from fastapi import APIRouter

from app.api.routes import (
    auth,
    user,
    prompt,
    workflow,
    analytics,
    training,
    ai
)

api_router = APIRouter()

# Include all route modules
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(user.router, prefix="/users", tags=["users"])
api_router.include_router(prompt.router, prefix="/prompts", tags=["prompts"])
api_router.include_router(workflow.router, prefix="/workflows", tags=["workflows"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
api_router.include_router(training.router, prefix="/training", tags=["training"])
api_router.include_router(ai.router, prefix="/ai", tags=["ai"])