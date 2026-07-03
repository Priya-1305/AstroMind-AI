from langchain_core.tools import tool

from services.launch_services import get_next_launch


@tool
def launch_tool() -> dict:
    """
    Returns information about the next upcoming space launch.

    Use this tool whenever the user asks about:
    - Next rocket launch
    - Upcoming SpaceX launch
    - Upcoming space missions
    """

    return get_next_launch()