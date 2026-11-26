"""
Action Controller - API endpoints for action operations using only DTOs.
"""
from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, HTTPException, status, Query
from fastapi.responses import JSONResponse

from ...Pythonapi.Application.DTOs.user_dto import UserCreateDTO, UserResponseDTO


router = APIRouter(prefix="/api/actions", tags=["actions"])


# Mock storage for demonstration (in real app, use repositories)
_actions_db: List[dict] = []


def get_next_action_id() -> str:
    """Generate next action ID for demo."""
    return str(UUID())


def create_action_response_dto(action_id: str, name: str, code: str, description: str = None) -> dict:
    """Create a mock action response DTO."""
    return {
        "id": action_id,
        "name": name,
        "code": code,
        "description": description or f"Description for {name}",
        "is_active": True,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": None,
        "created_by": "api",
        "updated_by": None
    }


@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_action(action_data: dict):
    """
    Create a new action using DTOs only.
    
    Args:
        action_data: Action creation data
        
    Returns:
        Created action information
        
    Raises:
        HTTPException: If validation fails (400) or server error (500).
    """
    try:
        # Validate required fields
        if not action_data.get("name"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Action name is required"
            )
        
        if not action_data.get("code"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Action code is required"
            )
        
        # Check if code already exists
        existing_action = next((a for a in _actions_db if a["code"] == action_data["code"]), None)
        if existing_action:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Action code already exists"
            )
        
        # Create action
        action_id = get_next_action_id()
        action_response = create_action_response_dto(
            action_id=action_id,
            name=action_data["name"],
            code=action_data["code"],
            description=action_data.get("description")
        )
        
        # Store in mock database
        _actions_db.append(action_response)
        
        return action_response
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/{action_id}", response_model=dict)
async def get_action(action_id: str):
    """
    Get action by ID using DTOs only.
    
    Args:
        action_id: Action ID
        
    Returns:
        Action information
        
    Raises:
        HTTPException: If action not found (404) or server error (500).
    """
    try:
        if not action_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Action ID is required"
            )
        
        # Find action in mock database
        action = next((a for a in _actions_db if a["id"] == action_id), None)
        if not action:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Action not found"
            )
        
        return action
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/", response_model=List[dict])
async def get_all_actions(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return")
):
    """
    Get all actions with pagination using DTOs only.
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        
    Returns:
        List of actions
        
    Raises:
        HTTPException: If server error (500).
    """
    try:
        # Apply pagination
        return _actions_db[skip:skip + limit]
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.put("/{action_id}", response_model=dict)
async def update_action(action_id: str, action_data: dict):
    """
    Update existing action using DTOs only.
    
    Args:
        action_id: Action ID
        action_data: Action update data
        
    Returns:
        Updated action information
        
    Raises:
        HTTPException: If action not found (404), validation fails (400) or server error (500).
    """
    try:
        if not action_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Action ID is required"
            )
        
        # Find action in mock database
        action_index = next((i for i, a in enumerate(_actions_db) if a["id"] == action_id), None)
        if action_index is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Action not found"
            )
        
        # Update action
        action = _actions_db[action_index]
        if action_data.get("name"):
            action["name"] = action_data["name"]
        if action_data.get("description"):
            action["description"] = action_data["description"]
        if action_data.get("is_active") is not None:
            action["is_active"] = action_data["is_active"]
        
        action["updated_at"] = "2024-01-02T00:00:00Z"
        action["updated_by"] = "api"
        
        return action
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.delete("/{action_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_action(action_id: str):
    """
    Delete action by ID using DTOs only.
    
    Args:
        action_id: Action ID
        
    Returns:
        No content if successful
        
    Raises:
        HTTPException: If action not found (404) or server error (500).
    """
    try:
        if not action_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Action ID is required"
            )
        
        # Find and remove action from mock database
        action_index = next((i for i, a in enumerate(_actions_db) if a["id"] == action_id), None)
        if action_index is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Action not found"
            )
        
        _actions_db.pop(action_index)
        
        return None
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )
