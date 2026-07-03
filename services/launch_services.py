import requests

from utils.config import LAUNCH_LIBRARY_URL


def get_next_launch() -> dict:
    """
    Fetch information about the next upcoming space launch.

    Returns:
        dict: Mission details including rocket, provider,
        launch time and launch pad.
    """

    try:

        response = requests.get(
            LAUNCH_LIBRARY_URL,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        launches = data.get("results", [])

        if not launches:
            return {
                "error": "No upcoming launches found."
            }

        launch = launches[0]

        return {
            "mission": launch.get("name"),
            "launch_time": launch.get("net"),
            "provider": launch.get(
                "launch_service_provider", {}
            ).get("name"),
            "rocket": launch.get(
                "rocket", {}
            ).get(
                "configuration", {}
            ).get("full_name"),
            "launch_pad": launch.get(
                "pad", {}
            ).get("name"),
            "status": launch.get(
                "status", {}
            ).get("name"),
            "mission_description": launch.get(
                "mission", {}
            ).get("description"),
            "image_url": launch.get("image"),
        }

    except requests.exceptions.Timeout:

        return {
            "error": "Launch API request timed out."
        }

    except requests.exceptions.RequestException as e:

        return {
            "error": str(e)
        }

    except Exception as e:

        return {
            "error": f"Unexpected Error: {e}"
        }