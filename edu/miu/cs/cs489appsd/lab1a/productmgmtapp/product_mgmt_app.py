"""
ProductMgmtApp - Main application class for National Groceries product management system.
This module contains the main application logic and product data processing.
"""

import json
import csv
import xml.etree.ElementTree as ET
from typing import List
from model.product import Product


class ProductMgmtApp:
    """
    Main application class for product management system.
    """
    
    def __init__(self):
        """Initialize the ProductMgmtApp."""
        self.products = []
    
    def create_sample_products(self) -> List[Product]:
        """
        Create an array of Product objects using the company's sample data.
        
        Returns:
            List of Product objects with sample data
        """
        products = [
            Product.create_with_all_params(
                product_id="31288741190182539912",
                name="Banana",
                date_supplied="2025-01-24",
                quantity_in_stock=124,
                unit_price=0.55
            ),
            Product.create_with_all_params(
                product_id="292745826501527644",
                name="Apple",
                date_supplied="2024-12-09",
                quantity_in_stock=18,
                unit_price=1.09
            ),
            Product.create_with_all_params(
                product_id="91899274600128155167",
                name="Carrot",
                date_supplied="2025-03-31",
                quantity_in_stock=89,
                unit_price=2.99
            ),
            Product.create_with_all_params(
                product_id="31288741190182539913",
                name="Banana",
                date_supplied="2025-02-13",
                quantity_in_stock=240,
                unit_price=0.65
            )
        ]
        return products
    
    def print_products(self, products: List[Product]) -> None:
        """
        Print products in JSON, XML, and CSV formats.
        Products are sorted in ascending order by name, then by descending order by unit price.
        
        Args:
            products: List of Product objects to print
        """
        # Sort products: ascending by name, then descending by unit price for same names
        sorted_products = sorted(products, key=lambda p: (p.get_name() or "", -(p.get_unit_price() or 0)))
        
        print("JSON-formatted and XML-formatted list of all Products:")
        print("(Note: Sorted in descending order of the Product Unit Prices)")
        print()
        
        # Print in JSON format
        print("Printed in JSON Format:")
        json_data = []
        for product in sorted_products:
            json_data.append({
                "productId": int(product.get_product_id()) if product.get_product_id() else None,
                "name": product.get_name(),
                "dateSupplied": product.get_date_supplied(),
                "quantityInStock": product.get_quantity_in_stock(),
                "unitPrice": product.get_unit_price()
            })
        
        print(json.dumps(json_data, indent=2))
        print()
        
        # Print in XML format
        print("Printed in XML Format:")
        root = ET.Element("products")
        
        for product in sorted_products:
            product_elem = ET.SubElement(root, "product")
            product_elem.set("productId", str(product.get_product_id()) if product.get_product_id() else "")
            product_elem.set("name", str(product.get_name()) if product.get_name() else "")
            product_elem.set("dateSupplied", str(product.get_date_supplied()) if product.get_date_supplied() else "")
            product_elem.set("quantityInStock", str(product.get_quantity_in_stock()) if product.get_quantity_in_stock() else "")
            product_elem.set("unitPrice", str(product.get_unit_price()) if product.get_unit_price() else "")
        
        # Pretty print XML
        ET.indent(root, space="  ", level=0)
        xml_str = ET.tostring(root, encoding='unicode')
        print(f"<?xml version=\"1.0\"?>\n{xml_str}")
        print()
        
        # Print in CSV format
        print("Printed in Comma-Separated Values (CSV) Format:")
        print("productId,name,dateSupplied,quantityInStock,unitPrice")
        for product in sorted_products:
            csv_line = f"{product.get_product_id()},{product.get_name()},{product.get_date_supplied()},{product.get_quantity_in_stock()},{product.get_unit_price()}"
            print(csv_line)
    
    def main(self) -> None:
        """
        Main method to run the application.
        """
        print("National Groceries Product Management System")
        print("=" * 50)
        
        # Create sample products
        products = self.create_sample_products()
        
        # Print products in all formats
        self.print_products(products)


def main():
    """
    Entry point for the application.
    """
    app = ProductMgmtApp()
    app.main()


if __name__ == "__main__":
    main()
