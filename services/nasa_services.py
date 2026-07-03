import requests

from utils.config import (
    NASA_API_KEY,
    NASA_APOD_URL,
)


def get_apod() -> dict:
    """
    Fetch NASA Astronomy Picture of the Day (APOD).

    Returns:
        dict: APOD information including title,
        explanation, date and image URL.
    """

    params = {
        "api_key": NASA_API_KEY
    }

    try:

        response = requests.get(
            NASA_APOD_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return {
            "title": data.get("title"),
            "date": data.get("date"),
            "explanation": data.get("explanation"),
            "image_url": data.get("url"),
            "media_type": data.get("media_type"),
            "copyright": data.get("copyright", "NASA"),
        }

    except requests.exceptions.Timeout:

        return {
            "error": "NASA API request timed out."
        }

    except requests.exceptions.RequestException as e:

        return {
            "error": str(e)
        }

    except Exception as e:

        return {
            "error": f"Unexpected Error: {e}"
        }