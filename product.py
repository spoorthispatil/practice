def product_info(pid, name, price, quantity):
    return (
        f"Product ID: {pid}\n"
        f"Product Name: {name}\n"
        f"Product Price: {price:.2f}\n"
        f"Product Quantity: {quantity}\n"
    )
if __name__ == "__main__":
    product_id = "P102"
    name = "Keyboard"
    quantity = 5
    price = 799.50
    print("product_detials:")
    print(product_info(product_id,name,price,quantity))
    def product_info(pid, name, price, quantity):
