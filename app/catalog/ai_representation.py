import pandas as pd
def build_product_text(product):

    """
    Convert one normalized product record into a
    consistent AI-readable textual representation.
    """

    lines = []

    lines.append(f"Product: {product['name']}")

    if pd.notna(product["brand"]):
        lines.append(f"Brand: {product['brand']}")

    if pd.notna(product["category"]):
        lines.append(f"Category: {product['category']}")

    if pd.notna(product["subcategory"]):
        lines.append(f"Subcategory: {product['subcategory']}")

    if pd.notna(product["selling_price"]):
        lines.append(f"Selling Price: ₹{product['selling_price']}")

    if pd.notna(product["retail_price"]):
        lines.append(f"Retail Price: ₹{product['retail_price']}")

    if pd.notna(product["rating"]):
        lines.append(f"Rating: {product['rating']}")

    if pd.notna(product["description"]):
        lines.append(f"Description: {product['description']}")

    specifications = product["specifications"]

    if specifications:
        lines.append("Specifications:")

        for spec in specifications:
            key = spec["canonical_key"]
            value = spec["value"]

            if key is not None:
                lines.append(f"- {key}: {value}")
            else:
                lines.append(f"- {value}")

    return "\n".join(lines)