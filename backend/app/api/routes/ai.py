from typing import Dict, Any, List, Optional

from fastapi import APIRouter, Depends, Body, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.services.ai import ai_service

router = APIRouter()


@router.get("/models", response_model=List[Dict[str, str]])
async def get_available_models(
    current_user: User = Depends(get_current_user)
):
    """Get a list of available AI models."""
    return ai_service.get_available_models()


@router.post("/execute")
async def execute_prompt(
    prompt_text: str = Body(..., description="The prompt text to execute"),
    model: str = Body(None, description="The AI model to use"),
    temperature: float = Body(0.7, description="The temperature parameter for the AI model"),
    max_tokens: int = Body(1000, description="The maximum number of tokens to generate"),
    variables: Optional[Dict[str, Any]] = Body(None, description="Variables to substitute in the prompt"),
    system_message: Optional[str] = Body(None, description="Optional system message for chat models"),
    history: Optional[List[Dict[str, str]]] = Body(None, description="Optional conversation history for chat models"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Execute a prompt with the specified AI model."""
    return ai_service.execute_prompt(
        prompt_text=prompt_text,
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        variables=variables,
        system_message=system_message,
        history=history
    )