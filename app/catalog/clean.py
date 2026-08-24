import pandas as pd

def clean_catalog(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the raw merchant catalog without changing its meaning.
    
    Responsibilities:
    - Work on a copy of the input Dataframe
    - Strip leading/trailing whitescape from string values.
    - COnvert empty/whitespca-only strings to missing values.
    
    This function deliberately does not:
    - parse category hierarchies
    - parse product specifications
    - create canonical fields
    - invent missing values
    - deduplicate records
    - modify prices or ratings
    """
    cleaned=df.copy()

    # clean string/object columns only
    string_columns=cleaned.select_dtypes(include=["object","string"]).columns

    for column in string_columns:
        cleaned[column]=cleaned[column].str.strip()
        cleaned[column]=cleaned[column].replace("",pd.NA)

    return cleaned