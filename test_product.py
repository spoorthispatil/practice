from product import product_info

def test_product_info():
    expected_output = (
        "Product ID: P102\n"
        "Product Name: Keyboard\n"
        "Product Price: 799.50\n"
        "Product Quantity: 5\n"
    )

    assert product_info("P102", "Keyboard", 799.50, 5) == expected_output
