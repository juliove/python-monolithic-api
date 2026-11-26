"""
Customer Mapper - Converts between Domain, DTOs and Database Models.
"""
from typing import List
from uuid import UUID

from src.Core.Domain.authentication_entities.customer import Customer
from src.services.Pythonapi.Application.DTOs.customer_dto import (
    CustomerCreateDTO,
    CustomerResponseDTO,
    CustomerUpdateDTO
)
from src.services.Pythonapi.Infrastructure.Database.Models.customer_model import CustomerModel


class CustomerMapper:
    """Mapper for Customer entity conversions."""
    
    @staticmethod
    def dto_to_domain(create_dto: CustomerCreateDTO) -> Customer:
        """Convert CustomerCreateDTO to Customer domain entity."""
        customer = Customer()
        customer.identification = create_dto.identification
        customer.name = create_dto.name
        customer.last_name = create_dto.last_name
        customer.email = create_dto.email
        customer.phone = create_dto.phone
        customer.address = create_dto.address
        return customer
    
    @staticmethod
    def domain_to_dto(customer: Customer) -> CustomerResponseDTO:
        """Convert Customer domain entity to CustomerResponseDTO."""
        return CustomerResponseDTO(
            id=str(customer.id),
            identification=customer.identification,
            name=customer.name,
            last_name=customer.last_name,
            email=customer.email,
            phone=customer.phone,
            address=customer.address,
            is_active=customer.is_active,
            created_at=customer.created_at,
            updated_at=customer.updated_at
        )
    
    @staticmethod
    def domain_to_model(customer: Customer) -> CustomerModel:
        """Convert Customer domain entity to CustomerModel."""
        return CustomerModel.from_domain(customer)
    
    @staticmethod
    def model_to_domain(model: CustomerModel) -> Customer:
        """Convert CustomerModel to Customer domain entity."""
        return model.to_domain()
    
    @staticmethod
    def update_dto_to_domain(customer: Customer, update_dto: CustomerUpdateDTO) -> Customer:
        """Apply CustomerUpdateDTO to existing Customer domain entity."""
        if update_dto.name is not None:
            customer.name = update_dto.name
        if update_dto.last_name is not None:
            customer.last_name = update_dto.last_name
        if update_dto.email is not None:
            customer.email = update_dto.email
        if update_dto.phone is not None:
            customer.phone = update_dto.phone
        if update_dto.address is not None:
            customer.address = update_dto.address
        if update_dto.is_active is not None:
            if update_dto.is_active:
                customer.activate()
            else:
                customer.deactivate()
        return customer
    
    @staticmethod
    def domains_to_dtos(customers: List[Customer]) -> List[CustomerResponseDTO]:
        """Convert list of Customer domain entities to DTOs."""
        return [CustomerMapper.domain_to_dto(customer) for customer in customers]
