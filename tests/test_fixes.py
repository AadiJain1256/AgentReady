from app.merchant.fixes import fix_missing_selling_price

def main():
    product={
        "name": "Test Product",
        "selling_price": None,
        "retail_price": 2000.0,
    }

    result=fix_missing_selling_price(product)

    print("Fix applied:",result.applied)
    print("Field:",result.field)
    print("Old value:",result.old_value)
    print("New value:",result.new_value)
    print("Reason:",result.reason)

    print("Product selling price:", product["selling_price"])

    assert result.applied is True 
    assert result.field =="selling_price" 
    assert result.old_value is None
    assert result.new_value ==2000.0 
    assert product["selling_price"] ==2000.0

    print("\n Deterministic fix applied successfully.")

if __name__=="__main__":
    main() 