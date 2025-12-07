def product_info(pid, name, price, quantity):
    return (
        f"Product ID: {pid}\n"
        f"Product Name: {name}\n"
        f"Product Price: {price:.2f}\n"
        f"Product Quantity: {quantity}\n"
    )


if __name__ == "__main__":
    product_name = "Keyboard"
    product_id = "P102"
    price = 799.50
    quantity = 5

    print("product_details:")
    print(product_info(product_id, product_name, price, quantity))
