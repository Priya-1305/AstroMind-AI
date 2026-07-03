from langchain_core.tools import tool

from services.nasa_services import get_apod


@tool
def nasa_tool() -> dict:
    """
    Returns NASA Astronomy Picture of the Day (APOD).

    Use this tool whenever the user asks about:
    - Today's NASA picture
    - Astronomy picture of the day
    - Today's space image
    """

    return get_apod()