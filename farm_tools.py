"""Practice data and the tools that read it. The numbers are made up, not real measurements."""

from langchain.tools import tool

RAIN_MM = {"Polonnaruwa": 42, "Ampara": 18, "Anuradhapura": 7}
NDVI = {"SL-PADDY-MINNERIYA": 0.56, "SL-PADDY-KALA-WEWA": 0.71}


@tool
def get_rainfall(district: str) -> str:
    """Get the rain in the last 7 days, in millimetres, for one district of Sri Lanka, such as Polonnaruwa."""
    mm = RAIN_MM.get(district)
    if mm is None:
        return f"No rain data for {district}. Known districts: {', '.join(RAIN_MM)}."
    return f"{district}: {mm} mm of rain in the last 7 days."


@tool
def get_ndvi(field_id: str) -> str:
    """Get the NDVI (0 to 1, higher means greener and healthier) of one paddy field, such as SL-PADDY-MINNERIYA."""
    value = NDVI.get(field_id)
    if value is None:
        return f"No NDVI for {field_id}. Known fields: {', '.join(NDVI)}."
    return f"{field_id}: NDVI {value}."
