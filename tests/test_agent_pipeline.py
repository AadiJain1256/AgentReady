from app.agent.requirements_parser import parse_requirements
from app.agent.product_discovery import discover_products
from app.retrieval.selector import select_products

def test_agent_pipeline():
    user_request = "I want shoes under ₹2000 with rating above 4"

    # step 1 : Parse natural language
    requirements=parse_requirements(user_request)

    print("\n Parsed requirements")
    print("Query:", requirements.query)
    print("Max price: ", requirements.max_price)
    print("Min rating: ",requirements.min_rating)
    print("Brand:", requirements.brand)
    print("Category:", requirements.category)
    print("Query repr:", repr(requirements.query))

    # Step 2 : Retrieve products
    products=discover_products(requirements,limit=10)

    print("\n Retrieved Products: ",len(products))


    #Step 3: Validate + rank
    result=select_products(
        products,requirements
    )

    ranked_products=result["ranked_products"]

    print("\n Ranked Products: ")

    for item in ranked_products:
        product=item["product"]

        print(
            product["name"],
            "| ₹ ",
            product["selling_price"],
            "| Rating : ",
            product["rating"],
            "| Score : ",
            round(item["score"],2)
        )

    assert requirements.max_price==2000
    assert requirements.min_rating==4

    assert len(products)<=10

    assert len(ranked_products) <= len(products)

    for item in ranked_products:
        assert item["product"]["selling_price"]<=2000
        assert float(item["product"]["rating"])>=4

if __name__=="__main__":
    test_agent_pipeline()