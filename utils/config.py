import os
from dotenv import load_dotenv

load_dotenv()

# ----------------------------
# API Keys
# ----------------------------

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
NASA_API_KEY = os.getenv("NASA_API_KEY")

# ----------------------------
# API URLs
# ----------------------------

NASA_APOD_URL = "https://api.nasa.gov/planetary/apod"

ISS_LOCATION_URL = "http://api.open-notify.org/iss-now.json"

LAUNCH_LIBRARY_URL = "https://ll.thespacedevs.com/2.3.0/launches/upcoming/"

# ----------------------------
# Validation
# ----------------------------

if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY not found. Please add it to your .env file."
    )

if not NASA_API_KEY:
    raise ValueError(
        "NASA_API_KEY not found. Please add it to your .env file."
    )