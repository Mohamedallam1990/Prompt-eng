# Import all the models, so that Base has them before being imported by Alembic
from app.db.session import Base
from app.models.user import User
from app.models.prompt import Prompt, PromptVersion, PromptCategory, PromptVariable
from app.models.workflow import Workflow, WorkflowNode, WorkflowEdge, WorkflowExecution
from app.models.analytics import PromptAnalytics, WorkflowAnalytics
from app.models.training import Course, Resource, UserProgress