"""
Rule Controller - API endpoints for rule operations using only DTOs.
"""
from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, HTTPException, status, Query
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/api/rules", tags=["rules"])


# Mock storage for demonstration (in real app, use repositories)
_rules_db: List[dict] = []


def get_next_rule_id() -> str:
    """Generate next rule ID for demo."""
    return str(UUID())


def create_rule_response_dto(rule_id: str, name: str, code: str, description: str = None) -> dict:
    """Create a mock rule response DTO."""
    return {
        "id": rule_id,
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
async def create_rule(rule_data: dict):
    """
    Create a new rule using DTOs only.
    
    Args:
        rule_data: Rule creation data
        
    Returns:
        Created rule information
        
    Raises:
        HTTPException: If validation fails (400) or server error (500).
    """
    try:
        # Validate required fields
        if not rule_data.get("name"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Rule name is required"
            )
        
        if not rule_data.get("code"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Rule code is required"
            )
        
        # Check if code already exists
        existing_rule = next((r for r in _rules_db if r["code"] == rule_data["code"]), None)
        if existing_rule:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Rule code already exists"
            )
        
        # Create rule
        rule_id = get_next_rule_id()
        rule_response = create_rule_response_dto(
            rule_id=rule_id,
            name=rule_data["name"],
            code=rule_data["code"],
            description=rule_data.get("description")
        )
        
        # Store in mock database
        _rules_db.append(rule_response)
        
        return rule_response
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/{rule_id}", response_model=dict)
async def get_rule(rule_id: str):
    """
    Get rule by ID using DTOs only.
    
    Args:
        rule_id: Rule ID
        
    Returns:
        Rule information
        
    Raises:
        HTTPException: If rule not found (404) or server error (500).
    """
    try:
        if not rule_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Rule ID is required"
            )
        
        # Find rule in mock database
        rule = next((r for r in _rules_db if r["id"] == rule_id), None)
        if not rule:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Rule not found"
            )
        
        return rule
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/", response_model=List[dict])
async def get_all_rules(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return")
):
    """
    Get all rules with pagination using DTOs only.
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        
    Returns:
        List of rules
        
    Raises:
        HTTPException: If server error (500).
    """
    try:
        # Apply pagination
        return _rules_db[skip:skip + limit]
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.put("/{rule_id}", response_model=dict)
async def update_rule(rule_id: str, rule_data: dict):
    """
    Update existing rule using DTOs only.
    
    Args:
        rule_id: Rule ID
        rule_data: Rule update data
        
    Returns:
        Updated rule information
        
    Raises:
        HTTPException: If rule not found (404), validation fails (400) or server error (500).
    """
    try:
        if not rule_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Rule ID is required"
            )
        
        # Find rule in mock database
        rule_index = next((i for i, r in enumerate(_rules_db) if r["id"] == rule_id), None)
        if rule_index is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Rule not found"
            )
        
        # Update rule
        rule = _rules_db[rule_index]
        if rule_data.get("name"):
            rule["name"] = rule_data["name"]
        if rule_data.get("description"):
            rule["description"] = rule_data["description"]
        if rule_data.get("is_active") is not None:
            rule["is_active"] = rule_data["is_active"]
        
        rule["updated_at"] = "2024-01-02T00:00:00Z"
        rule["updated_by"] = "api"
        
        return rule
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.delete("/{rule_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_rule(rule_id: str):
    """
    Delete rule by ID using DTOs only.
    
    Args:
        rule_id: Rule ID
        
    Returns:
        No content if successful
        
    Raises:
        HTTPException: If rule not found (404) or server error (500).
    """
    try:
        if not rule_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Rule ID is required"
            )
        
        # Find and remove rule from mock database
        rule_index = next((i for i, r in enumerate(_rules_db) if r["id"] == rule_id), None)
        if rule_index is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Rule not found"
            )
        
        _rules_db.pop(rule_index)
        
        return None
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )
