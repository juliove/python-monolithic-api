"""
Setting Controller - API endpoints for setting operations using only DTOs.
"""
from typing import List, Optional, Dict, Any
from fastapi import APIRouter, HTTPException, status, Query
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/api/settings", tags=["settings"])


# Mock storage for demonstration (in real app, use repositories)
_settings_db: Dict[str, dict] = {
    "email": {
        "smtp_server": "smtp.gmail.com",
        "smtp_port": 587,
        "username": "noreply@company.com",
        "password": "encrypted_password",
        "use_tls": True,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z",
        "created_by": "system",
        "updated_by": "system"
    },
    "system": {
        "app_name": "PythonAPI",
        "version": "2.0.0",
        "debug_mode": False,
        "max_connections": 100,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z",
        "created_by": "system",
        "updated_by": "system"
    }
}


@router.get("/", response_model=Dict[str, dict])
async def get_all_settings():
    """
    Get all system settings using DTOs only.
    
    Returns:
        All system settings
        
    Raises:
        HTTPException: If server error (500).
    """
    try:
        return _settings_db
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/{setting_key}", response_model=dict)
async def get_setting(setting_key: str):
    """
    Get specific setting by key using DTOs only.
    
    Args:
        setting_key: Setting key
        
    Returns:
        Setting information
        
    Raises:
        HTTPException: If setting not found (404) or server error (500).
    """
    try:
        if not setting_key:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Setting key is required"
            )
        
        setting = _settings_db.get(setting_key)
        if not setting:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Setting not found"
            )
        
        return setting
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.put("/{setting_key}", response_model=dict)
async def update_setting(setting_key: str, setting_data: dict):
    """
    Update setting using DTOs only.
    
    Args:
        setting_key: Setting key
        setting_data: Setting update data
        
    Returns:
        Updated setting information
        
    Raises:
        HTTPException: If setting not found (404), validation fails (400) or server error (500).
    """
    try:
        if not setting_key:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Setting key is required"
            )
        
        if not setting_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Setting data is required"
            )
        
        # Check if setting exists
        if setting_key not in _settings_db:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Setting not found"
            )
        
        # Update setting
        setting = _settings_db[setting_key]
        for key, value in setting_data.items():
            if key != "created_at" and key != "created_by":  # Don't allow modification of audit fields
                setting[key] = value
        
        setting["updated_at"] = "2024-01-02T00:00:00Z"
        setting["updated_by"] = "api"
        
        return setting
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.post("/test-email", response_model=dict)
async def test_email_configuration(email_data: dict):
    """
    Test email configuration using DTOs only.
    
    Args:
        email_data: Email test data
        
    Returns:
        Test results
        
    Raises:
        HTTPException: If validation fails (400) or server error (500).
    """
    try:
        # Validate required fields
        if not email_data.get("to_email"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Recipient email is required"
            )
        
        # Get email settings
        email_settings = _settings_db.get("email", {})
        
        # Mock email test
        test_result = {
            "success": True,
            "message": "Email sent successfully",
            "to_email": email_data["to_email"],
            "from_email": email_settings.get("username", "noreply@company.com"),
            "smtp_server": email_settings.get("smtp_server", "smtp.gmail.com"),
            "smtp_port": email_settings.get("smtp_port", 587),
            "sent_at": "2024-01-02T00:00:00Z"
        }
        
        return test_result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )
