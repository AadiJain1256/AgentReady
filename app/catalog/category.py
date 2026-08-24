import ast
import pandas as pd

def parse_category_tree(value):
    """Parse the raw product_category_tree value into a
    list of category hierarchy levels"""
    if pd.isna(value):
        return []
    try:
        parsed=ast.literal_eval(value)

        if not isinstance(parsed,list) or len(parsed)==0:
            return []
        category_string=parsed[0]

        if not isinstance(category_string,str):
            return []
        return[
            level.strip()
            for level in category_string.split(">>")
            if level.strip()
        ]
    except(ValueError,SyntaxError,TypeError):
        return []