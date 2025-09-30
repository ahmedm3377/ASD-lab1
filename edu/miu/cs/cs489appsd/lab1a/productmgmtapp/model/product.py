"""
Product class for National Groceries supply company product management system.
This module contains the Product entity with all required attributes and methods.
"""

from datetime import datetime
from typing import Optional


class Product:
    """
    Product class representing a grocery product with all required attributes.
    """
    
    def __init__(self, product_id: Optional[str] = None, name: Optional[str] = None, 
                 date_supplied: Optional[str] = None, quantity_in_stock: Optional[int] = None, 
                 unit_price: Optional[float] = None):
        """
        Initialize a Product object.
        
        Args:
            product_id: Unique identifier for the product (numeric string)
            name: Name of the product
            date_supplied: Date when product was supplied (YYYY-MM-DD format)
            quantity_in_stock: Number of items in stock
            unit_price: Price per unit in dollars
        """
        self._product_id = product_id
        self._name = name
        self._date_supplied = date_supplied
        self._quantity_in_stock = quantity_in_stock
        self._unit_price = unit_price
    
    # Default constructor (no parameters)
    @classmethod
    def create_default(cls):
        """Create a Product with default values."""
        return cls()
    
    # Constructor with all parameters
    @classmethod
    def create_with_all_params(cls, product_id: str, name: str, date_supplied: str, 
                              quantity_in_stock: int, unit_price: float):
        """Create a Product with all parameters."""
        return cls(product_id, name, date_supplied, quantity_in_stock, unit_price)
    
    # Constructor with minimal parameters
    @classmethod
    def create_with_id_and_name(cls, product_id: str, name: str):
        """Create a Product with just ID and name."""
        return cls(product_id, name)
    
    # Getter methods (accessors)
    def get_product_id(self) -> Optional[str]:
        """Get the product ID."""
        return self._product_id
    
    def get_name(self) -> Optional[str]:
        """Get the product name."""
        return self._name
    
    def get_date_supplied(self) -> Optional[str]:
        """Get the date supplied."""
        return self._date_supplied
    
    def get_quantity_in_stock(self) -> Optional[int]:
        """Get the quantity in stock."""
        return self._quantity_in_stock
    
    def get_unit_price(self) -> Optional[float]:
        """Get the unit price."""
        return self._unit_price
    
    # Setter methods (mutators)
    def set_product_id(self, product_id: str) -> None:
        """Set the product ID."""
        self._product_id = product_id
    
    def set_name(self, name: str) -> None:
        """Set the product name."""
        self._name = name
    
    def set_date_supplied(self, date_supplied: str) -> None:
        """Set the date supplied."""
        self._date_supplied = date_supplied
    
    def set_quantity_in_stock(self, quantity_in_stock: int) -> None:
        """Set the quantity in stock."""
        self._quantity_in_stock = quantity_in_stock
    
    def set_unit_price(self, unit_price: float) -> None:
        """Set the unit price."""
        self._unit_price = unit_price
    
    def __str__(self) -> str:
        """String representation of the Product."""
        return f"Product(id={self._product_id}, name={self._name}, date={self._date_supplied}, quantity={self._quantity_in_stock}, price={self._unit_price})"
    
    def __repr__(self) -> str:
        """Detailed string representation of the Product."""
        return self.__str__()
