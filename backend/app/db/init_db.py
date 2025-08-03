import logging
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import get_password_hash
from app.db.base import Base
from app.db.session import engine
from app.models.user import User
from app.models.prompt import PromptCategory

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init_db(db: Session) -> None:
    """Initialize the database with initial data."""
    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    
    # Create initial admin user if it doesn't exist
    admin_email = settings.FIRST_SUPERUSER_EMAIL
    admin = db.query(User).filter(User.email == admin_email).first()
    
    if not admin:
        logger.info(f"Creating initial admin user: {admin_email}")
        admin = User(
            email=admin_email,
            hashed_password=get_password_hash(settings.FIRST_SUPERUSER_PASSWORD),
            full_name="Admin User",
            is_superuser=True,
            is_active=True
        )
        db.add(admin)
        db.commit()
    
    # Create default prompt categories if they don't exist
    default_categories = [
        "General",
        "Creative Writing",
        "Technical",
        "Business",
        "Academic",
        "Conversational",
        "Marketing",
        "Data Analysis"
    ]
    
    for category_name in default_categories:
        category = db.query(PromptCategory).filter(PromptCategory.name == category_name).first()
        if not category:
            logger.info(f"Creating default prompt category: {category_name}")
            category = PromptCategory(
                name=category_name,
                description=f"Default category for {category_name.lower()} prompts"
            )
            db.add(category)
    
    db.commit()
    
    logger.info("Database initialization completed")