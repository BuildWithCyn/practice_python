
    # question 4: Create a class named Product with attributes product_name, product_id, product_price, and product_quantity. Implement methods to display the product details. Create instances of the Product class and display their details.
    
class product:
    def __init__(self, product_name, product_id, product_price, product_quantity):
        self.product_name = product_name
        self.product_id = product_id
        self.product_price = product_price
        self.product_quantity = product_quantity
        
    def print_product_details(self):
        print("Product Name:", self.product_name)
        print("Product ID:", self.product_id)
        print("Product Price:", self.product_price)
        print("Product Quantity:", self.product_quantity)
        
product1 = product("Laptop", "L123", 1000, 10)
product2 = product("Phone", "P456", 500, 20)
product3 = product("Tablet", "T789", 300, 15)  
    
product1.print_product_details()
product2.print_product_details()
product3.print_product_details()


