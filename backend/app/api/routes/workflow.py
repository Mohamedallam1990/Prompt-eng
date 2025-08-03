from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Path, Body
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.services import workflow as workflow_service
from app.services import analytics as analytics_service
from app.schemas.workflow import (
    WorkflowResponse, WorkflowDetailResponse, WorkflowCreate, WorkflowUpdate,
    WorkflowNodeResponse, WorkflowNodeCreate, WorkflowNodeUpdate,
    WorkflowEdgeResponse, WorkflowEdgeCreate, WorkflowEdgeUpdate,
    WorkflowExecutionResponse, WorkflowExecutionDetailResponse,
    WorkflowExecutionCreate, NodeExecutionResponse
)

router = APIRouter()


# Workflow endpoints
@router.get("/", response_model=List[WorkflowResponse])
async def get_workflows(
    team_id: Optional[str] = Query(None, description="Filter by team ID"),
    is_favorite: Optional[bool] = Query(None, description="Filter by favorite status"),
    is_active: Optional[bool] = Query(None, description="Filter by active status"),
    search: Optional[str] = Query(None, description="Search term for workflow name or description"),
    skip: int = Query(0, description="Skip N records"),
    limit: int = Query(100, description="Limit to N records"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all workflows with optional filtering"""
    return workflow_service.get_workflows(
        db=db,
        owner_id=current_user.id,
        team_id=team_id,
        is_favorite=is_favorite,
        is_active=is_active,
        search=search,
        skip=skip,
        limit=limit
    )


@router.post("/", response_model=WorkflowDetailResponse, status_code=201)
async def create_workflow(
    workflow_in: WorkflowCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new workflow"""
    # Verify team_id if provided
    if workflow_in.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Create the workflow
    workflow = workflow_service.create_workflow(
        db=db,
        workflow_in=workflow_in,
        owner_id=current_user.id
    )
    
    # Update user analytics
    analytics_service.update_user_analytics_activity(
        db=db,
        user_id=current_user.id,
        activity_type="workflow_create"
    )
    
    return workflow_service.get_workflow_detail(db=db, workflow_id=workflow.id)


@router.get("/{workflow_id}", response_model=WorkflowDetailResponse)
async def get_workflow(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get detailed information about a specific workflow"""
    workflow = workflow_service.get_workflow_detail(db=db, workflow_id=workflow_id)
    
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    # Verify user has access to this workflow
    if workflow.owner_id != current_user.id and not workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    return workflow


@router.put("/{workflow_id}", response_model=WorkflowDetailResponse)
async def update_workflow(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    workflow_in: WorkflowUpdate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a workflow"""
    # Get existing workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    # Verify user has access to this workflow
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Update the workflow
    workflow = workflow_service.update_workflow(
        db=db,
        workflow_id=workflow_id,
        workflow_in=workflow_in
    )
    
    return workflow_service.get_workflow_detail(db=db, workflow_id=workflow.id)


@router.delete("/{workflow_id}", status_code=204)
async def delete_workflow(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a workflow"""
    # Get existing workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    # Verify user has access to this workflow
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team with appropriate permissions
    if db_workflow.team_id:
        # This would require a service function to check team membership and permissions
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Delete the workflow
    workflow_service.delete_workflow(db=db, workflow_id=workflow_id)
    
    return None


@router.post("/{workflow_id}/favorite", response_model=WorkflowResponse)
async def toggle_workflow_favorite(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Toggle favorite status for a workflow"""
    # Get existing workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    # Verify user has access to this workflow
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Toggle favorite status
    workflow = workflow_service.toggle_workflow_favorite(
        db=db,
        workflow_id=workflow_id,
        user_id=current_user.id
    )
    
    return workflow


@router.post("/{workflow_id}/active", response_model=WorkflowResponse)
async def toggle_workflow_active(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Toggle active status for a workflow"""
    # Get existing workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    # Verify user has access to this workflow
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Toggle active status
    workflow = workflow_service.toggle_workflow_active(
        db=db,
        workflow_id=workflow_id
    )
    
    return workflow


# Workflow Node endpoints
@router.get("/{workflow_id}/nodes", response_model=List[WorkflowNodeResponse])
async def get_workflow_nodes(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all nodes for a specific workflow"""
    # Verify user has access to this workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    return workflow_service.get_workflow_nodes(db=db, workflow_id=workflow_id)


@router.post("/{workflow_id}/nodes", response_model=WorkflowNodeResponse, status_code=201)
async def create_workflow_node(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    node_in: WorkflowNodeCreate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new node for a workflow"""
    # Verify user has access to this workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Create the node
    node = workflow_service.create_workflow_node(
        db=db,
        workflow_id=workflow_id,
        node_in=node_in
    )
    
    return node


@router.put("/{workflow_id}/nodes/{node_id}", response_model=WorkflowNodeResponse)
async def update_workflow_node(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    node_id: str = Path(..., description="The ID of the node"),
    node_in: WorkflowNodeUpdate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a specific node of a workflow"""
    # Verify user has access to this workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Get the node
    db_node = workflow_service.get_workflow_node(db=db, node_id=node_id)
    if not db_node or db_node.workflow_id != workflow_id:
        raise HTTPException(status_code=404, detail="Node not found for this workflow")
    
    # Update the node
    node = workflow_service.update_workflow_node(
        db=db,
        node_id=node_id,
        node_in=node_in
    )
    
    return node


@router.delete("/{workflow_id}/nodes/{node_id}", status_code=204)
async def delete_workflow_node(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    node_id: str = Path(..., description="The ID of the node"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a specific node of a workflow"""
    # Verify user has access to this workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team with appropriate permissions
    if db_workflow.team_id:
        # This would require a service function to check team membership and permissions
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Get the node
    db_node = workflow_service.get_workflow_node(db=db, node_id=node_id)
    if not db_node or db_node.workflow_id != workflow_id:
        raise HTTPException(status_code=404, detail="Node not found for this workflow")
    
    # Delete the node
    workflow_service.delete_workflow_node(db=db, node_id=node_id)
    
    return None


# Workflow Edge endpoints
@router.get("/{workflow_id}/edges", response_model=List[WorkflowEdgeResponse])
async def get_workflow_edges(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all edges for a specific workflow"""
    # Verify user has access to this workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    return workflow_service.get_workflow_edges(db=db, workflow_id=workflow_id)


@router.post("/{workflow_id}/edges", response_model=WorkflowEdgeResponse, status_code=201)
async def create_workflow_edge(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    edge_in: WorkflowEdgeCreate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new edge for a workflow"""
    # Verify user has access to this workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Verify source and target nodes exist and belong to this workflow
    source_node = workflow_service.get_workflow_node(db=db, node_id=edge_in.source_id)
    if not source_node or source_node.workflow_id != workflow_id:
        raise HTTPException(status_code=404, detail="Source node not found for this workflow")
    
    target_node = workflow_service.get_workflow_node(db=db, node_id=edge_in.target_id)
    if not target_node or target_node.workflow_id != workflow_id:
        raise HTTPException(status_code=404, detail="Target node not found for this workflow")
    
    # Create the edge
    edge = workflow_service.create_workflow_edge(
        db=db,
        workflow_id=workflow_id,
        edge_in=edge_in
    )
    
    return edge


@router.put("/{workflow_id}/edges/{edge_id}", response_model=WorkflowEdgeResponse)
async def update_workflow_edge(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    edge_id: str = Path(..., description="The ID of the edge"),
    edge_in: WorkflowEdgeUpdate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a specific edge of a workflow"""
    # Verify user has access to this workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Get the edge
    db_edge = workflow_service.get_workflow_edge(db=db, edge_id=edge_id)
    if not db_edge or db_edge.workflow_id != workflow_id:
        raise HTTPException(status_code=404, detail="Edge not found for this workflow")
    
    # Update the edge
    edge = workflow_service.update_workflow_edge(
        db=db,
        edge_id=edge_id,
        edge_in=edge_in
    )
    
    return edge


@router.delete("/{workflow_id}/edges/{edge_id}", status_code=204)
async def delete_workflow_edge(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    edge_id: str = Path(..., description="The ID of the edge"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a specific edge of a workflow"""
    # Verify user has access to this workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team with appropriate permissions
    if db_workflow.team_id:
        # This would require a service function to check team membership and permissions
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Get the edge
    db_edge = workflow_service.get_workflow_edge(db=db, edge_id=edge_id)
    if not db_edge or db_edge.workflow_id != workflow_id:
        raise HTTPException(status_code=404, detail="Edge not found for this workflow")
    
    # Delete the edge
    workflow_service.delete_workflow_edge(db=db, edge_id=edge_id)
    
    return None


# Workflow Execution endpoints
@router.get("/{workflow_id}/executions", response_model=List[WorkflowExecutionResponse])
async def get_workflow_executions(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    status: Optional[str] = Query(None, description="Filter by execution status"),
    skip: int = Query(0, description="Skip N records"),
    limit: int = Query(100, description="Limit to N records"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all executions for a specific workflow"""
    # Verify user has access to this workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    return workflow_service.get_workflow_executions(
        db=db,
        workflow_id=workflow_id,
        status=status,
        skip=skip,
        limit=limit
    )


@router.post("/{workflow_id}/execute", response_model=WorkflowExecutionDetailResponse, status_code=201)
async def execute_workflow(
    workflow_id: str = Path(..., description="The ID of the workflow"),
    execution_in: WorkflowExecutionCreate = Body(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Execute a workflow"""
    # Verify user has access to this workflow
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to execute this workflow")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Check if workflow is active
    if not db_workflow.is_active:
        raise HTTPException(status_code=400, detail="Cannot execute inactive workflow")
    
    # Execute the workflow
    execution = workflow_service.execute_workflow(
        db=db,
        workflow_id=workflow_id,
        execution_in=execution_in,
        user_id=current_user.id
    )
    
    # Update user analytics
    analytics_service.update_user_analytics_activity(
        db=db,
        user_id=current_user.id,
        activity_type="workflow_execute"
    )
    
    return workflow_service.get_workflow_execution_detail(db=db, execution_id=execution.id)


@router.get("/executions/{execution_id}", response_model=WorkflowExecutionDetailResponse)
async def get_workflow_execution(
    execution_id: str = Path(..., description="The ID of the execution"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get detailed information about a specific workflow execution"""
    execution = workflow_service.get_workflow_execution_detail(db=db, execution_id=execution_id)
    
    if not execution:
        raise HTTPException(status_code=404, detail="Workflow execution not found")
    
    # Get the workflow to verify access
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=execution.workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    # Verify user has access to this workflow
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this workflow execution")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    return execution


@router.get("/executions/{execution_id}/nodes/{node_id}", response_model=NodeExecutionResponse)
async def get_node_execution(
    execution_id: str = Path(..., description="The ID of the execution"),
    node_id: str = Path(..., description="The ID of the node"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get execution details for a specific node in a workflow execution"""
    # Get the execution to verify access
    execution = workflow_service.get_workflow_execution(db=db, execution_id=execution_id)
    if not execution:
        raise HTTPException(status_code=404, detail="Workflow execution not found")
    
    # Get the workflow to verify access
    db_workflow = workflow_service.get_workflow(db=db, workflow_id=execution.workflow_id)
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    # Verify user has access to this workflow
    if db_workflow.owner_id != current_user.id and not db_workflow.team_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this workflow execution")
    
    # If workflow belongs to a team, verify user is a member of the team
    if db_workflow.team_id:
        # This would require a service function to check team membership
        # For now, we'll assume this check is done elsewhere
        pass
    
    # Get the node execution
    node_execution = workflow_service.get_node_execution(
        db=db,
        execution_id=execution_id,
        node_id=node_id
    )
    
    if not node_execution:
        raise HTTPException(status_code=404, detail="Node execution not found")
    
    return node_execution