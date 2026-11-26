"""
This api implements a typical workflow for customers.
"""
from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.responses import JSONResponse

from ...Pythonapi.Application.IServices.icustomer_service import ICustomerService
from ...Pythonapi.Infrastructure.dependency_injection import get_container


router = APIRouter(prefix="/api/customers", tags=["customers"])


def get_customer_service() -> ICustomerService:
    """Dependency injection for customer service."""
    from ...Pythonapi.Application.dependency_injection import ApplicationDependencyInjection
    container = get_container()
    return ApplicationDependencyInjection.get_customer_service(container)


@router.get("/{customer_id}", response_model=dict)
async def get_customer(
    customer_id: str,
    customer_service: ICustomerService = Depends(get_customer_service)
):
    """
    Show Customer information.
    
    This method is used to Show all Information about customer.
    
    Args:
        customer_id: The Customer Id.
        customer_service: Customer service injection.
        
    Returns:
        Customer model if successful.
        
    Raises:
        HTTPException: If customer not found (404) or server error (500).
    """
    try:
        if not customer_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Customer ID is required"
            )
        
        customer_uuid = UUID(customer_id)
        customer = await customer_service.get(customer_uuid)
        
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_204_NO_CONTENT,
                detail="Customer not found"
            )
        
        return {
            "id": str(customer.id),
            "identification": customer.identification,
            "name": customer.name,
            "last_name": customer.last_name,
            "email": customer.email,
            "created_at": customer.created_at.isoformat() if customer.created_at else None,
            "created_by": customer.created_by,
            "updated_at": customer.updated_at.isoformat() if customer.updated_at else None,
            "updated_by": customer.updated_by
        }
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid Customer ID format: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/", response_model=dict)
async def get_customers_paginated(
    page_size: int = Query(10, ge=1, le=100),
    page_index: int = Query(0, ge=0),
    filter: Optional[str] = Query(None),
    customer_service: ICustomerService = Depends(get_customer_service)
):
    """
    Get customers by page with optional filtering.
    
    Args:
        page_size: Page size (1-100).
        page_index: Page index (0-based).
        filter: The filter to search.
        customer_service: Customer service injection.
        
    Returns:
        Paginated list of customers.
    """
    try:
        customers = await customer_service.get_paginated(page_size, page_index, filter or "")
        total_count = await customer_service.get_total_count()
        
        return {
            "customers": [
                {
                    "id": str(customer.id),
                    "identification": customer.identification,
                    "name": customer.name,
                    "last_name": customer.last_name,
                    "email": customer.email,
                    "created_at": customer.created_at.isoformat() if customer.created_at else None,
                    "created_by": customer.created_by,
                    "updated_at": customer.updated_at.isoformat() if customer.updated_at else None,
                    "updated_by": customer.updated_by
                }
                for customer in customers
            ],
            "total_count": total_count,
            "page_size": page_size,
            "page_index": page_index,
            "total_pages": (total_count + page_size - 1) // page_size
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_customer(
    customer_data: dict,
    customer_service: ICustomerService = Depends(get_customer_service)
):
    """
    Create a new customer.
    
    Args:
        customer_data: Customer data to create.
        customer_service: Customer service injection.
        
    Returns:
        Created customer data.
        
    Raises:
        HTTPException: If validation fails or server error.
    """
    try:
        # Validate required fields
        required_fields = ["identification", "name", "last_name", "email", "created_by"]
        for field in required_fields:
            if field not in customer_data or not customer_data[field]:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Field '{field}' is required"
                )
        
        # Create customer model
        from ....Core.Application.Models.customer_model import CustomerModel
        customer_model = CustomerModel()
        customer_model.identification = customer_data["identification"]
        customer_model.name = customer_data["name"]
        customer_model.last_name = customer_data["last_name"]
        customer_model.email = customer_data["email"]
        customer_model.created_by = customer_data["created_by"]
        
        created_customer = await customer_service.insert(customer_model)
        
        return {
            "id": str(created_customer.id),
            "identification": created_customer.identification,
            "name": created_customer.name,
            "last_name": created_customer.last_name,
            "email": created_customer.email,
            "created_at": created_customer.created_at.isoformat() if created_customer.created_at else None,
            "created_by": created_customer.created_by,
            "updated_at": created_customer.updated_at.isoformat() if created_customer.updated_at else None,
            "updated_by": created_customer.updated_by
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.put("/{customer_id}", response_model=dict)
async def update_customer(
    customer_id: str,
    customer_data: dict,
    customer_service: ICustomerService = Depends(get_customer_service)
):
    """
    Update an existing customer.
    
    Args:
        customer_id: The Customer Id.
        customer_data: Customer data to update.
        customer_service: Customer service injection.
        
    Returns:
        Updated customer data.
    """
    try:
        if not customer_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Customer ID is required"
            )
        
        customer_uuid = UUID(customer_id)
        
        # Get existing customer
        existing_customer = await customer_service.get(customer_uuid)
        if not existing_customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Customer not found"
            )
        
        # Update fields
        if "identification" in customer_data and customer_data["identification"]:
            existing_customer.identification = customer_data["identification"]
        if "name" in customer_data and customer_data["name"]:
            existing_customer.name = customer_data["name"]
        if "last_name" in customer_data and customer_data["last_name"]:
            existing_customer.last_name = customer_data["last_name"]
        if "email" in customer_data and customer_data["email"]:
            existing_customer.email = customer_data["email"]
        if "updated_by" in customer_data:
            existing_customer.updated_by = customer_data["updated_by"]
        
        updated_customer = await customer_service.update(existing_customer)
        
        return {
            "id": str(updated_customer.id),
            "identification": updated_customer.identification,
            "name": updated_customer.name,
            "last_name": updated_customer.last_name,
            "email": updated_customer.email,
            "created_at": updated_customer.created_at.isoformat() if updated_customer.created_at else None,
            "created_by": updated_customer.created_by,
            "updated_at": updated_customer.updated_at.isoformat() if updated_customer.updated_at else None,
            "updated_by": updated_customer.updated_by
        }
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid Customer ID format: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.delete("/{customer_id}", response_model=dict)
async def delete_customer(
    customer_id: str,
    customer_service: ICustomerService = Depends(get_customer_service)
):
    """
    Delete a customer.
    
    Args:
        customer_id: The Customer Id.
        customer_service: Customer service injection.
        
    Returns:
        Deletion result.
    """
    try:
        if not customer_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Customer ID is required"
            )
        
        customer_uuid = UUID(customer_id)
        success = await customer_service.delete(customer_uuid)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Customer not found"
            )
        
        return {"message": "Customer deleted successfully"}
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid Customer ID format: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )
