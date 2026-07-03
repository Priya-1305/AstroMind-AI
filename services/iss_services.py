import requests

from utils.config import ISS_LOCATION_URL


def get_iss_location() -> dict:
    """
    Fetch the current location of the International Space Station (ISS).

    Returns:
        dict: Current timestamp, latitude and longitude.
    """

    try:

        response = requests.get(
            ISS_LOCATION_URL,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return {
            "timestamp": data.get("timestamp"),
            "latitude": data.get("iss_position", {}).get("latitude"),
            "longitude": data.get("iss_position", {}).get("longitude"),
        }

    except requests.exceptions.Timeout:

        return {
            "error": "ISS API request timed out."
        }

    except requests.exceptions.RequestException as e:

        return {
            "error": str(e)
        }

    except Exception as e:

        return {
            "error": f"Unexpected Error: {e}"
        }