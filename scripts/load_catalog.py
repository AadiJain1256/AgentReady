import pandas as pd

from app.database.catalog_db import create_products_table, insert_products

Catalog_path="data/processed/normalized_catalog.pkl"

def load_catalog():
    df=pd.read_pickle(Catalog_path)

    print(f"Loaded {len(df)} products from normalized catalog")

    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df["rating"] = df["rating"].where(df["rating"].notna(), None)

    df=df.where(pd.notna(df),None)
    df=df.replace({float("nan"):None})
    create_products_table()

    products=df.to_dict(orient="records")

    print("Starting PostreSQL bulk insert...")

    insert_products(products)

    print(f"Successfully inserted {len(products)} products.")

if __name__=="__main__":
    load_catalog()