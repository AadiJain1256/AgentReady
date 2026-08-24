import pandas as pd

from app.catalog.category import parse_category_tree
from app.catalog.specification import parse_specifications
from app.catalog.specification import normalize_specification
from app.catalog.ai_representation import build_product_text


def normalize_catalog(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert cleaned source catalog data into the
    AgentReady canonical product schema.
    """

    normalized = pd.DataFrame(index=df.index)

    # Product identity
    normalized["source_uniq_id"] = df["uniq_id"]

    # Basic product information
    normalized["name"] = df["product_name"]
    normalized["description"] = df["description"]

    # Category hierarchy
    category_levels = df["product_category_tree"].apply(
        parse_category_tree
    )

    normalized["category"] = category_levels.apply(
        lambda levels: levels[0] if len(levels) >= 1 else pd.NA
    )

    normalized["subcategory"] = category_levels.apply(
        lambda levels: levels[1] if len(levels) >= 2 else pd.NA
    )

    normalized["category_path"] = category_levels.apply(
        lambda levels: " >> ".join(levels) if levels else pd.NA
    )

    # Merchant information
    normalized["brand"] = df["brand"]

    # Pricing
    normalized["retail_price"] = df["retail_price"]
    normalized["selling_price"] = df["discounted_price"]

    # Rating
    normalized["rating"] = pd.to_numeric(
        df["overall_rating"],
        errors="coerce"
    )

    # URLs
    normalized["image_url"] = df["image"]
    normalized["product_url"] = df["product_url"]

    #Specifications
    normalized["specifications"]=df["product_specifications"].apply(
    parse_specifications).apply(normalize_specification)


    #AI-readable representation
    normalized["ai_text"]=normalized.apply(
        build_product_text,
        axis=1
    )

    return normalized