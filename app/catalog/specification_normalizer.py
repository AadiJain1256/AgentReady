import re

Specification_Key_Aliases={
    "color":"color",
    "colour":"color",
    "primary color":"color",

    "material":"material",
    "fabric":"material",

    "size":"size",
    "shoe size":"size",

    "brand":"brand",

    "weight":"weight",

    "length":"length",
    "width":"width",
    "height":"height",
    
}
def normalize_specification_key(key):
    """
    Normalize a specification key into a conservative
    canonical attribute name.
    Returns None when the source specifications has no key.
    """

    if key is None:
        return None

    normalized=str(key).strip().lower()

    normalized=re.sub(r"\s+"," ",normalized)

    return Specification_Key_Aliases.get(
        normalized,normalized
    )