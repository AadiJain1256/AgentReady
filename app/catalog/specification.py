import re
import pandas as pd

from app.catalog.specification_normalizer import normalize_specification_key

def parse_specifications(value):
    """
    Parse the raw product_specifications field into
    a list of structured key/value dictionaries.

    Returns:
        list[dict]
    """

    if pd.isna(value):
        return []

    if not isinstance(value, str) or not value.strip():
        return []

    # Extract the content inside the outer product_specification array.
    match = re.search(
        r'"product_specification"=>\[(.*)\]',
        value,
        flags=re.DOTALL
    )

    if not match:
        return []

    content = match.group(1)

    # Find individual {...} specification objects.
    objects = re.findall(r'\{(.*?)\}', content)

    specifications = []

    for obj in objects:
        key_match = re.search(
            r'"key"=>"(.*?)"',
            obj,
            flags=re.DOTALL
        )

        value_match = re.search(
            r'"value"=>"(.*?)"',
            obj,
            flags=re.DOTALL
        )

        if not value_match:
            continue

        spec_value = value_match.group(1).strip()

        if key_match:
            spec_key = key_match.group(1).strip()

            if spec_key:
                specifications.append({
                    "key": spec_key,
                    "value": spec_value
                })
        else:
            specifications.append({
                "key": None,
                "value": spec_value
            })

    return specifications

def normalize_specification(specifications):
    """
    Add a canonical key to each parsed specification
    while preserving the original source key and value.
    """

    normalized=[]

    for spec in specifications:
        normalized.append(
            {
                "key": spec["key"],
                "canonical_key": normalize_specification_key(spec["key"]),
                "value": spec["value"]
            }
        )

    return normalized