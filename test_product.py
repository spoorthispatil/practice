from product import product_info
def test_product_info():
    expected_output= (
       " product_id = P102"
        "name = Keyboard"
        "quantity = 5"
        "price = 799.50"
    )
    assert product_info("p102","Keyboard",799.50,5) == expected_output
