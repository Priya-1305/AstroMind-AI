from langchain_core.tools import tool

from services.iss_services import get_iss_location


@tool
def iss_tool() -> dict:
    """
    Returns the live location of the International Space Station (ISS).

    Use this tool whenever the user asks about:
    - Current ISS location
    - Latitude or Longitude
    - Where the ISS is right now
    """

    return get_iss_location()