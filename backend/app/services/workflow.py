from typing import List, Optional, Dict, Any, Tuple
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.models.workflow import (
    Workflow, WorkflowNode, WorkflowEdge, 
    WorkflowExecution, NodeExecution,
    NodeType, ExecutionStatus
)
from app.models.analytics import WorkflowAnalytics
from app.schemas.workflow import (
    WorkflowCreate, WorkflowUpdate,
    WorkflowNodeCreate, WorkflowNodeUpdate,
    WorkflowEdgeCreate, WorkflowEdgeUpdate,
    WorkflowExecutionCreate, WorkflowExecutionUpdate
)


def get_workflow(db: Session, workflow_id: str) -> Optional[Workflow]:
    return db.query(Workflow).filter(Workflow.id == workflow_id).first()


def get_workflows(
    db: Session, 
    skip: int = 0, 
    limit: int = 100,
    owner_id: Optional[str] = None,
    team_id: Optional[str] = None,
    category: Optional[str] = None,
    is_active: Optional[bool] = None,
    is_public: Optional[bool] = None,
    is_favorite: Optional[bool] = None,
    search: Optional[str] = None
) -> List[Workflow]:
    query = db.query(Workflow)
    
    if owner_id:
        query = query.filter(Workflow.owner_id == owner_id)
    
    if team_id:
        query = query.filter(Workflow.team_id == team_id)
    
    if category:
        query = query.filter(Workflow.category == category)
    
    if is_active is not None:
        query = query.filter(Workflow.is_active == is_active)
    
    if is_public is not None:
        query = query.filter(Workflow.is_public == is_public)
    
    if is_favorite is not None:
        query = query.filter(Workflow.is_favorite == is_favorite)
    
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            Workflow.name.ilike(search_term) | 
            Workflow.description.ilike(search_term)
        )
    
    return query.order_by(desc(Workflow.updated_at)).offset(skip).limit(limit).all()


def create_workflow(db: Session, workflow_in: WorkflowCreate, owner_id: str, team_id: Optional[str] = None) -> Workflow:
    # Create the workflow
    db_workflow = Workflow(
        name=workflow_in.name,
        description=workflow_in.description,
        category=workflow_in.category,
        is_active=workflow_in.is_active,
        is_public=workflow_in.is_public,
        is_favorite=workflow_in.is_favorite,
        owner_id=owner_id,
        team_id=team_id
    )
    db.add(db_workflow)
    db.flush()  # Flush to get the workflow ID
    
    # Create nodes
    node_id_map = {}  # Map frontend node IDs to database IDs
    for node in workflow_in.nodes:
        db_node = WorkflowNode(
            workflow_id=db_workflow.id,
            node_id=node.node_id,
            node_type=node.node_type,
            label=node.label,
            description=node.description,
            position_x=node.position_x,
            position_y=node.position_y,
            config=node.config,
            prompt_id=node.prompt_id
        )
        db.add(db_node)
        db.flush()
        node_id_map[node.node_id] = db_node.id
    
    # Create edges
    for edge in workflow_in.edges:
        db_edge = WorkflowEdge(
            workflow_id=db_workflow.id,
            edge_id=edge.edge_id,
            source_id=node_id_map.get(edge.source_id),
            target_id=node_id_map.get(edge.target_id),
            label=edge.label,
            condition=edge.condition
        )
        db.add(db_edge)
    
    # Create analytics record
    db_analytics = WorkflowAnalytics(workflow_id=db_workflow.id)
    db.add(db_analytics)
    
    db.commit()
    db.refresh(db_workflow)
    return db_workflow


def update_workflow(db: Session, workflow_id: str, workflow_in: WorkflowUpdate) -> Optional[Workflow]:
    db_workflow = get_workflow(db, workflow_id=workflow_id)
    if not db_workflow:
        return None
    
    # Update basic workflow properties
    update_data = workflow_in.dict(exclude_unset=True, exclude={"nodes", "edges"})
    for field, value in update_data.items():
        setattr(db_workflow, field, value)
    
    # Update nodes and edges if provided
    if workflow_in.nodes is not None:
        # Delete existing nodes (will cascade delete edges)
        db.query(WorkflowNode).filter(WorkflowNode.workflow_id == workflow_id).delete()
        
        # Create new nodes
        node_id_map = {}  # Map frontend node IDs to database IDs
        for node in workflow_in.nodes:
            db_node = WorkflowNode(
                workflow_id=workflow_id,
                node_id=node.node_id,
                node_type=node.node_type,
                label=node.label,
                description=node.description,
                position_x=node.position_x,
                position_y=node.position_y,
                config=node.config,
                prompt_id=node.prompt_id
            )
            db.add(db_node)
            db.flush()
            node_id_map[node.node_id] = db_node.id
        
        # Create new edges
        if workflow_in.edges is not None:
            for edge in workflow_in.edges:
                db_edge = WorkflowEdge(
                    workflow_id=workflow_id,
                    edge_id=edge.edge_id,
                    source_id=node_id_map.get(edge.source_id),
                    target_id=node_id_map.get(edge.target_id),
                    label=edge.label,
                    condition=edge.condition
                )
                db.add(db_edge)
    
    db.add(db_workflow)
    db.commit()
    db.refresh(db_workflow)
    return db_workflow


def delete_workflow(db: Session, workflow_id: str) -> Optional[Workflow]:
    db_workflow = get_workflow(db, workflow_id=workflow_id)
    if not db_workflow:
        return None
    
    db.delete(db_workflow)  # This will cascade delete nodes, edges, executions, and analytics
    db.commit()
    return db_workflow


def get_workflow_node(db: Session, node_id: str) -> Optional[WorkflowNode]:
    return db.query(WorkflowNode).filter(WorkflowNode.id == node_id).first()


def get_workflow_nodes(db: Session, workflow_id: str) -> List[WorkflowNode]:
    return db.query(WorkflowNode).filter(WorkflowNode.workflow_id == workflow_id).all()


def get_workflow_edge(db: Session, edge_id: str) -> Optional[WorkflowEdge]:
    return db.query(WorkflowEdge).filter(WorkflowEdge.id == edge_id).first()


def get_workflow_edges(db: Session, workflow_id: str) -> List[WorkflowEdge]:
    return db.query(WorkflowEdge).filter(WorkflowEdge.workflow_id == workflow_id).all()


def get_workflow_execution(db: Session, execution_id: str) -> Optional[WorkflowExecution]:
    return db.query(WorkflowExecution).filter(WorkflowExecution.id == execution_id).first()


def get_workflow_executions(
    db: Session, 
    workflow_id: str, 
    skip: int = 0, 
    limit: int = 100,
    status: Optional[ExecutionStatus] = None
) -> List[WorkflowExecution]:
    query = db.query(WorkflowExecution).filter(WorkflowExecution.workflow_id == workflow_id)
    
    if status:
        query = query.filter(WorkflowExecution.status == status)
    
    return query.order_by(desc(WorkflowExecution.started_at)).offset(skip).limit(limit).all()


def create_workflow_execution(db: Session, execution_in: WorkflowExecutionCreate, triggered_by_id: Optional[str] = None) -> WorkflowExecution:
    db_execution = WorkflowExecution(
        workflow_id=execution_in.workflow_id,
        status=execution_in.status,
        input_data=execution_in.input_data,
        triggered_by_id=triggered_by_id
    )
    db.add(db_execution)
    db.commit()
    db.refresh(db_execution)
    return db_execution


def update_workflow_execution(db: Session, execution_id: str, execution_in: WorkflowExecutionUpdate) -> Optional[WorkflowExecution]:
    db_execution = get_workflow_execution(db, execution_id=execution_id)
    if not db_execution:
        return None
    
    update_data = execution_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_execution, field, value)
    
    # If status is changing to completed or failed, set completed_at and duration
    if "status" in update_data and update_data["status"] in [ExecutionStatus.COMPLETED, ExecutionStatus.FAILED]:
        db_execution.completed_at = datetime.utcnow()
        if db_execution.started_at:
            db_execution.duration_seconds = (db_execution.completed_at - db_execution.started_at).total_seconds()
    
    db.add(db_execution)
    db.commit()
    db.refresh(db_execution)
    
    # Update workflow analytics
    update_workflow_analytics_after_execution(db, db_execution)
    
    return db_execution


def get_node_execution(db: Session, node_execution_id: str) -> Optional[NodeExecution]:
    return db.query(NodeExecution).filter(NodeExecution.id == node_execution_id).first()


def get_node_executions(db: Session, workflow_execution_id: str) -> List[NodeExecution]:
    return db.query(NodeExecution).filter(NodeExecution.workflow_execution_id == workflow_execution_id).all()


def create_node_execution(db: Session, workflow_execution_id: str, node_id: str) -> NodeExecution:
    db_node_execution = NodeExecution(
        workflow_execution_id=workflow_execution_id,
        node_id=node_id,
        status=ExecutionStatus.PENDING
    )
    db.add(db_node_execution)
    db.commit()
    db.refresh(db_node_execution)
    return db_node_execution


def update_node_execution(db: Session, node_execution_id: str, input_data: Optional[Dict[str, Any]] = None, 
                          output_data: Optional[Dict[str, Any]] = None, error_message: Optional[str] = None, 
                          status: Optional[ExecutionStatus] = None) -> Optional[NodeExecution]:
    db_node_execution = get_node_execution(db, node_execution_id=node_execution_id)
    if not db_node_execution:
        return None
    
    if input_data is not None:
        db_node_execution.input_data = input_data
    
    if output_data is not None:
        db_node_execution.output_data = output_data
    
    if error_message is not None:
        db_node_execution.error_message = error_message
    
    if status is not None:
        db_node_execution.status = status
        
        # If status is changing to completed or failed, set completed_at and duration
        if status in [ExecutionStatus.COMPLETED, ExecutionStatus.FAILED]:
            db_node_execution.completed_at = datetime.utcnow()
            if db_node_execution.started_at:
                db_node_execution.duration_seconds = (db_node_execution.completed_at - db_node_execution.started_at).total_seconds()
    
    db.add(db_node_execution)
    db.commit()
    db.refresh(db_node_execution)
    return db_node_execution


def update_workflow_analytics_after_execution(db: Session, execution: WorkflowExecution) -> None:
    """Update workflow analytics after a workflow execution"""
    analytics = db.query(WorkflowAnalytics).filter(WorkflowAnalytics.workflow_id == execution.workflow_id).first()
    
    if not analytics:
        return
    
    # Update execution counts
    analytics.total_executions += 1
    
    if execution.status == ExecutionStatus.COMPLETED:
        analytics.successful_executions += 1
    elif execution.status == ExecutionStatus.FAILED:
        analytics.failed_executions += 1
    
    # Update last execution time
    analytics.last_execution_at = execution.started_at
    
    # Update average execution time
    if execution.duration_seconds:
        if analytics.avg_execution_time == 0:
            analytics.avg_execution_time = execution.duration_seconds
        else:
            analytics.avg_execution_time = (
                (analytics.avg_execution_time * (analytics.total_executions - 1) + execution.duration_seconds) / 
                analytics.total_executions
            )
    
    # Update node performance
    node_executions = get_node_executions(db, execution.id)
    node_performance = analytics.node_performance or {}
    error_counts = analytics.error_counts_by_node or {}
    
    for node_execution in node_executions:
        node = get_workflow_node(db, node_execution.node_id)
        if not node:
            continue
        
        node_id = node.node_id
        
        # Initialize if not exists
        if node_id not in node_performance:
            node_performance[node_id] = {
                "avg_duration": 0,
                "execution_count": 0,
                "success_count": 0,
                "failure_count": 0
            }
        
        if node_id not in error_counts:
            error_counts[node_id] = 0
        
        # Update node stats
        node_performance[node_id]["execution_count"] += 1
        
        if node_execution.status == ExecutionStatus.COMPLETED:
            node_performance[node_id]["success_count"] += 1
        elif node_execution.status == ExecutionStatus.FAILED:
            node_performance[node_id]["failure_count"] += 1
            error_counts[node_id] += 1
        
        # Update average duration
        if node_execution.duration_seconds:
            if node_performance[node_id]["avg_duration"] == 0:
                node_performance[node_id]["avg_duration"] = node_execution.duration_seconds
            else:
                node_performance[node_id]["avg_duration"] = (
                    (node_performance[node_id]["avg_duration"] * (node_performance[node_id]["execution_count"] - 1) + 
                     node_execution.duration_seconds) / 
                    node_performance[node_id]["execution_count"]
                )
    
    analytics.node_performance = node_performance
    analytics.error_counts_by_node = error_counts
    
    # Update daily runs
    today = execution.started_at.date().isoformat()
    daily_runs = analytics.daily_runs or []
    
    # Find today's entry or create a new one
    today_entry = None
    for entry in daily_runs:
        if entry.get("date") == today:
            today_entry = entry
            break
    
    if today_entry:
        today_entry["count"] += 1
        if execution.status == ExecutionStatus.COMPLETED:
            today_entry["success_count"] = today_entry.get("success_count", 0) + 1
        elif execution.status == ExecutionStatus.FAILED:
            today_entry["failure_count"] = today_entry.get("failure_count", 0) + 1
    else:
        today_entry = {
            "date": today,
            "count": 1,
            "success_count": 1 if execution.status == ExecutionStatus.COMPLETED else 0,
            "failure_count": 1 if execution.status == ExecutionStatus.FAILED else 0
        }
        daily_runs.append(today_entry)
    
    # Keep only the last 30 days
    if len(daily_runs) > 30:
        daily_runs = sorted(daily_runs, key=lambda x: x["date"], reverse=True)[:30]
    
    analytics.daily_runs = daily_runs
    
    # Calculate optimization score based on success rate and performance
    success_rate = analytics.successful_executions / analytics.total_executions if analytics.total_executions > 0 else 0
    analytics.optimization_score = success_rate * 100  # Simple score based on success rate
    
    # Generate optimization suggestions
    suggestions = []
    
    # Suggest improvements for nodes with high failure rates
    for node_id, error_count in error_counts.items():
        if error_count > 0 and node_id in node_performance:
            failure_rate = node_performance[node_id]["failure_count"] / node_performance[node_id]["execution_count"]
            if failure_rate > 0.2:  # More than 20% failure rate
                node = db.query(WorkflowNode).filter(WorkflowNode.node_id == node_id, 
                                                    WorkflowNode.workflow_id == execution.workflow_id).first()
                if node:
                    suggestions.append(f"Node '{node.label}' has a high failure rate ({failure_rate:.0%}). Consider reviewing its configuration.")
    
    # Suggest workflow optimization if overall success rate is low
    if success_rate < 0.8 and analytics.total_executions > 5:
        suggestions.append(f"Overall workflow success rate is {success_rate:.0%}. Consider reviewing error patterns and optimizing the workflow.")
    
    # Limit to 5 suggestions
    analytics.optimization_suggestions = suggestions[:5]
    
    db.add(analytics)
    db.commit()