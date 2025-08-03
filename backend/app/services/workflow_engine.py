import logging
import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple

from sqlalchemy.orm import Session

from app.models.workflow import (
    Workflow, WorkflowNode, WorkflowEdge, 
    WorkflowExecution, NodeExecution
)
from app.schemas.workflow import NodeType, ExecutionStatus
from app.services.ai import ai_service
from app.services import workflow as workflow_service
from app.services import prompt as prompt_service
from app.services import analytics as analytics_service

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class WorkflowEngine:
    """Engine for executing workflows."""
    
    def execute_workflow(
        self,
        db: Session,
        workflow_id: str,
        user_id: str,
        input_data: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Execute a workflow with the given input data.
        
        Args:
            db: Database session
            workflow_id: ID of the workflow to execute
            user_id: ID of the user executing the workflow
            input_data: Input data for the workflow
            
        Returns:
            Dict containing the workflow execution results
        """
        # Get the workflow
        workflow = workflow_service.get_workflow(db, workflow_id=workflow_id)
        if not workflow:
            raise ValueError(f"Workflow with ID {workflow_id} not found")
        
        # Get all nodes and edges for the workflow
        nodes = workflow_service.get_workflow_nodes(db, workflow_id=workflow_id)
        edges = workflow_service.get_workflow_edges(db, workflow_id=workflow_id)
        
        # Create a new workflow execution record
        execution_id = str(uuid.uuid4())
        workflow_execution = WorkflowExecution(
            id=execution_id,
            workflow_id=workflow_id,
            user_id=user_id,
            status=ExecutionStatus.RUNNING,
            start_time=datetime.utcnow(),
            input_data=input_data or {}
        )
        db.add(workflow_execution)
        db.commit()
        
        try:
            # Find the start node(s)
            start_nodes = [node for node in nodes if node.node_type == NodeType.START]
            if not start_nodes:
                raise ValueError("Workflow has no start node")
            
            # Execute the workflow starting from the start node(s)
            results = {}
            for start_node in start_nodes:
                node_results = self._execute_node(
                    db=db,
                    node=start_node,
                    nodes=nodes,
                    edges=edges,
                    workflow_execution_id=execution_id,
                    input_data=input_data or {},
                    results=results
                )
                results.update(node_results)
            
            # Update workflow execution status to completed
            workflow_execution.status = ExecutionStatus.COMPLETED
            workflow_execution.end_time = datetime.utcnow()
            workflow_execution.output_data = results
            db.commit()
            
            # Update analytics
            analytics_service.update_workflow_analytics_after_execution(
                db=db,
                workflow_id=workflow_id,
                execution_time=(workflow_execution.end_time - workflow_execution.start_time).total_seconds(),
                successful=True
            )
            
            return {
                "execution_id": execution_id,
                "status": ExecutionStatus.COMPLETED,
                "results": results
            }
            
        except Exception as e:
            # Update workflow execution status to failed
            workflow_execution.status = ExecutionStatus.FAILED
            workflow_execution.end_time = datetime.utcnow()
            workflow_execution.error_message = str(e)
            db.commit()
            
            # Update analytics
            analytics_service.update_workflow_analytics_after_execution(
                db=db,
                workflow_id=workflow_id,
                execution_time=(workflow_execution.end_time - workflow_execution.start_time).total_seconds(),
                successful=False
            )
            
            logger.error(f"Workflow execution failed: {e}")
            raise
    
    def _execute_node(
        self,
        db: Session,
        node: WorkflowNode,
        nodes: List[WorkflowNode],
        edges: List[WorkflowEdge],
        workflow_execution_id: str,
        input_data: Dict[str, Any],
        results: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute a single node in the workflow.
        
        Args:
            db: Database session
            node: The node to execute
            nodes: All nodes in the workflow
            edges: All edges in the workflow
            workflow_execution_id: ID of the current workflow execution
            input_data: Input data for the workflow
            results: Results from previously executed nodes
            
        Returns:
            Dict containing the results of this node and its downstream nodes
        """
        # Create a node execution record
        node_execution = NodeExecution(
            id=str(uuid.uuid4()),
            workflow_execution_id=workflow_execution_id,
            node_id=node.id,
            status=ExecutionStatus.RUNNING,
            start_time=datetime.utcnow()
        )
        db.add(node_execution)
        db.commit()
        
        try:
            # Execute the node based on its type
            node_result = None
            
            if node.node_type == NodeType.START:
                # Start node just passes through the input data
                node_result = input_data
            
            elif node.node_type == NodeType.PROMPT:
                # Execute a prompt node
                if not node.prompt_id:
                    raise ValueError(f"Prompt node {node.id} has no associated prompt")
                
                # Get the prompt
                prompt = prompt_service.get_prompt(db, prompt_id=node.prompt_id)
                if not prompt:
                    raise ValueError(f"Prompt with ID {node.prompt_id} not found")
                
                # Get the latest prompt version
                prompt_version = prompt_service.get_latest_prompt_version(db, prompt_id=node.prompt_id)
                if not prompt_version:
                    raise ValueError(f"No versions found for prompt with ID {node.prompt_id}")
                
                # Prepare variables for the prompt
                variables = {}
                if node.config and "variable_mappings" in node.config:
                    for var_name, var_source in node.config["variable_mappings"].items():
                        if var_source.startswith("input."):
                            # Get variable from workflow input
                            key = var_source[6:]  # Remove "input." prefix
                            if key in input_data:
                                variables[var_name] = input_data[key]
                        elif var_source.startswith("node."):
                            # Get variable from another node's output
                            parts = var_source.split(".", 2)
                            if len(parts) >= 3:
                                node_id = parts[1]
                                output_key = parts[2]
                                if node_id in results and output_key in results[node_id]:
                                    variables[var_name] = results[node_id][output_key]
                
                # Execute the prompt
                ai_response = ai_service.execute_prompt(
                    prompt_text=prompt_version.content,
                    model=node.config.get("model") if node.config else None,
                    temperature=node.config.get("temperature", 0.7) if node.config else 0.7,
                    max_tokens=node.config.get("max_tokens", 1000) if node.config else 1000,
                    variables=variables,
                    system_message=node.config.get("system_message") if node.config else None
                )
                
                # Update prompt analytics
                analytics_service.record_prompt_execution(
                    db=db,
                    prompt_id=node.prompt_id,
                    user_id=None,  # User ID is not available at this level
                    response_time=0,  # Not tracked at this level
                    tokens_used=ai_response["usage"]["total_tokens"] if ai_response["usage"]["total_tokens"] else 0,
                    model=ai_response["model"]
                )
                
                # Store the result
                node_result = {
                    "text": ai_response["text"],
                    "model": ai_response["model"],
                    "usage": ai_response["usage"]
                }
            
            elif node.node_type == NodeType.CONDITION:
                # Execute a condition node
                if not node.config or "condition" not in node.config:
                    raise ValueError(f"Condition node {node.id} has no condition specified")
                
                # Evaluate the condition
                condition_result = self._evaluate_condition(
                    condition=node.config["condition"],
                    input_data=input_data,
                    results=results
                )
                
                # Store the result
                node_result = {"condition_result": condition_result}
            
            elif node.node_type == NodeType.TRANSFORMATION:
                # Execute a transformation node
                if not node.config or "transformation_type" not in node.config:
                    raise ValueError(f"Transformation node {node.id} has no transformation type specified")
                
                # Apply the transformation
                transformation_result = self._apply_transformation(
                    transformation_type=node.config["transformation_type"],
                    transformation_config=node.config.get("transformation_config", {}),
                    input_data=input_data,
                    results=results
                )
                
                # Store the result
                node_result = {"transformation_result": transformation_result}
            
            elif node.node_type == NodeType.END:
                # End node just collects results
                node_result = {"final_output": results}
            
            # Update node execution record
            node_execution.status = ExecutionStatus.COMPLETED
            node_execution.end_time = datetime.utcnow()
            node_execution.output_data = node_result
            db.commit()
            
            # Store the result in the results dictionary
            results[node.id] = node_result
            
            # Find and execute downstream nodes
            outgoing_edges = [edge for edge in edges if edge.source_id == node.id]
            
            for edge in outgoing_edges:
                # For condition nodes, only follow the edge if the condition matches
                if node.node_type == NodeType.CONDITION:
                    if edge.config and "condition_value" in edge.config:
                        if edge.config["condition_value"] != node_result["condition_result"]:
                            continue
                
                # Find the target node
                target_node = next((n for n in nodes if n.id == edge.target_id), None)
                if target_node:
                    # Execute the target node
                    target_results = self._execute_node(
                        db=db,
                        node=target_node,
                        nodes=nodes,
                        edges=edges,
                        workflow_execution_id=workflow_execution_id,
                        input_data=input_data,
                        results=results
                    )
                    results.update(target_results)
            
            return results
            
        except Exception as e:
            # Update node execution record to failed
            node_execution.status = ExecutionStatus.FAILED
            node_execution.end_time = datetime.utcnow()
            node_execution.error_message = str(e)
            db.commit()
            
            logger.error(f"Node execution failed: {e}")
            raise
    
    def _evaluate_condition(
        self,
        condition: Dict[str, Any],
        input_data: Dict[str, Any],
        results: Dict[str, Any]
    ) -> bool:
        """Evaluate a condition based on input data and previous results.
        
        Args:
            condition: The condition to evaluate
            input_data: Input data for the workflow
            results: Results from previously executed nodes
            
        Returns:
            Boolean result of the condition evaluation
        """
        if "type" not in condition:
            raise ValueError("Condition must specify a type")
        
        condition_type = condition["type"]
        
        if condition_type == "comparison":
            # Compare two values
            if "left" not in condition or "right" not in condition or "operator" not in condition:
                raise ValueError("Comparison condition must specify left, right, and operator")
            
            # Get the left and right values
            left_value = self._get_value_from_path(condition["left"], input_data, results)
            right_value = self._get_value_from_path(condition["right"], input_data, results)
            
            # Apply the operator
            operator = condition["operator"]
            if operator == "eq":
                return left_value == right_value
            elif operator == "ne":
                return left_value != right_value
            elif operator == "gt":
                return left_value > right_value
            elif operator == "lt":
                return left_value < right_value
            elif operator == "gte":
                return left_value >= right_value
            elif operator == "lte":
                return left_value <= right_value
            elif operator == "contains":
                return right_value in left_value
            else:
                raise ValueError(f"Unknown operator: {operator}")
        
        elif condition_type == "and":
            # Logical AND of multiple conditions
            if "conditions" not in condition:
                raise ValueError("AND condition must specify conditions")
            
            return all(self._evaluate_condition(c, input_data, results) for c in condition["conditions"])
        
        elif condition_type == "or":
            # Logical OR of multiple conditions
            if "conditions" not in condition:
                raise ValueError("OR condition must specify conditions")
            
            return any(self._evaluate_condition(c, input_data, results) for c in condition["conditions"])
        
        elif condition_type == "not":
            # Logical NOT of a condition
            if "condition" not in condition:
                raise ValueError("NOT condition must specify a condition")
            
            return not self._evaluate_condition(condition["condition"], input_data, results)
        
        else:
            raise ValueError(f"Unknown condition type: {condition_type}")
    
    def _apply_transformation(
        self,
        transformation_type: str,
        transformation_config: Dict[str, Any],
        input_data: Dict[str, Any],
        results: Dict[str, Any]
    ) -> Any:
        """Apply a transformation to input data and previous results.
        
        Args:
            transformation_type: The type of transformation to apply
            transformation_config: Configuration for the transformation
            input_data: Input data for the workflow
            results: Results from previously executed nodes
            
        Returns:
            Result of the transformation
        """
        if transformation_type == "extract":
            # Extract a value from input data or results
            if "path" not in transformation_config:
                raise ValueError("Extract transformation must specify a path")
            
            return self._get_value_from_path(transformation_config["path"], input_data, results)
        
        elif transformation_type == "combine":
            # Combine multiple values
            if "paths" not in transformation_config or "separator" not in transformation_config:
                raise ValueError("Combine transformation must specify paths and separator")
            
            values = [self._get_value_from_path(path, input_data, results) for path in transformation_config["paths"]]
            return transformation_config["separator"].join(str(v) for v in values)
        
        elif transformation_type == "template":
            # Apply a template
            if "template" not in transformation_config:
                raise ValueError("Template transformation must specify a template")
            
            template = transformation_config["template"]
            
            # Replace placeholders in the template
            for placeholder, path in transformation_config.get("placeholders", {}).items():
                value = self._get_value_from_path(path, input_data, results)
                template = template.replace(f"{{{placeholder}}}", str(value))
            
            return template
        
        elif transformation_type == "json_extract":
            # Extract a value from a JSON string
            if "source" not in transformation_config or "json_path" not in transformation_config:
                raise ValueError("JSON extract transformation must specify source and json_path")
            
            # Get the JSON string
            json_str = self._get_value_from_path(transformation_config["source"], input_data, results)
            
            # Parse the JSON
            import json
            try:
                json_data = json.loads(json_str)
            except json.JSONDecodeError:
                raise ValueError(f"Invalid JSON: {json_str}")
            
            # Extract the value using the JSON path
            return self._get_value_from_json(json_data, transformation_config["json_path"])
        
        else:
            raise ValueError(f"Unknown transformation type: {transformation_type}")
    
    def _get_value_from_path(
        self,
        path: str,
        input_data: Dict[str, Any],
        results: Dict[str, Any]
    ) -> Any:
        """Get a value from input data or results using a path.
        
        Args:
            path: The path to the value (e.g., "input.name" or "node.123.text")
            input_data: Input data for the workflow
            results: Results from previously executed nodes
            
        Returns:
            The value at the specified path
        """
        if path.startswith("input."):
            # Get value from workflow input
            key = path[6:]  # Remove "input." prefix
            if key not in input_data:
                raise ValueError(f"Input data does not contain key: {key}")
            return input_data[key]
        
        elif path.startswith("node."):
            # Get value from a node's output
            parts = path.split(".", 2)
            if len(parts) < 3:
                raise ValueError(f"Invalid node path: {path}")
            
            node_id = parts[1]
            output_path = parts[2]
            
            if node_id not in results:
                raise ValueError(f"No results found for node: {node_id}")
            
            # Navigate the output path
            value = results[node_id]
            for key in output_path.split("."):
                if isinstance(value, dict) and key in value:
                    value = value[key]
                else:
                    raise ValueError(f"Output path not found: {output_path} in node {node_id}")
            
            return value
        
        elif path.startswith("const."):
            # Get a constant value
            return path[6:]  # Remove "const." prefix
        
        else:
            raise ValueError(f"Invalid path: {path}")
    
    def _get_value_from_json(
        self,
        json_data: Any,
        json_path: str
    ) -> Any:
        """Get a value from a JSON object using a path.
        
        Args:
            json_data: The JSON object
            json_path: The path to the value (e.g., "$.name" or "$.results[0].text")
            
        Returns:
            The value at the specified path
        """
        # Simple implementation of JSONPath-like syntax
        if json_path == "$":
            return json_data
        
        if not json_path.startswith("$."):
            raise ValueError(f"Invalid JSON path: {json_path}")
        
        path = json_path[2:]  # Remove "$." prefix
        value = json_data
        
        # Split the path into segments
        segments = []
        current_segment = ""
        in_brackets = False
        
        for char in path:
            if char == "[" and not in_brackets:
                if current_segment:
                    segments.append(current_segment)
                    current_segment = ""
                in_brackets = True
                current_segment += char
            elif char == "]" and in_brackets:
                current_segment += char
                segments.append(current_segment)
                current_segment = ""
                in_brackets = False
            elif char == "." and not in_brackets:
                if current_segment:
                    segments.append(current_segment)
                    current_segment = ""
            else:
                current_segment += char
        
        if current_segment:
            segments.append(current_segment)
        
        # Navigate the path
        for segment in segments:
            if segment.startswith("[") and segment.endswith("]"): 
                # Array index
                index = int(segment[1:-1])
                if isinstance(value, list) and 0 <= index < len(value):
                    value = value[index]
                else:
                    raise ValueError(f"Invalid array index: {segment}")
            else:
                # Object property
                if isinstance(value, dict) and segment in value:
                    value = value[segment]
                else:
                    raise ValueError(f"Property not found: {segment}")
        
        return value


# Create a singleton instance
workflow_engine = WorkflowEngine()