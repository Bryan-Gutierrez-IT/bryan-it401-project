import os

import requests


RAPIDAPI_HOST = os.getenv(
    "RAPIDAPI_HOST",
    "oss-package-security-vulnerabilities-supply-chain-api.p.rapidapi.com",
)

BASE_URL = (
    f"https://{RAPIDAPI_HOST}"
    "/v1/cisa/kev"
)


def search_cisa_kev(
    query,
    limit=5,
    vendor=None,
):
    """
    Search the CISA Known Exploited Vulnerabilities catalog
    through RapidAPI.

    Returns a normalized result dictionary so routes and
    templates do not need to understand RapidAPI internals.
    """

    query = (query or "").strip()

    if not query:
        return {
            "success": False,
            "items": [],
            "error": "Enter a product or vulnerability search term.",
        }

    api_key = os.getenv("RAPIDAPI_KEY")

    if not api_key:
        return {
            "success": False,
            "items": [],
            "error": (
                "RapidAPI security lookup is unavailable "
                "because the API key is not configured."
            ),
        }

    try:
        limit = int(limit)
    except (TypeError, ValueError):
        limit = 5

    limit = max(
        1,
        min(limit, 20),
    )

    headers = {
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": RAPIDAPI_HOST,
    }

    params = {
        "q": query,
        "limit": limit,
    }

    if vendor:
        params["vendor"] = vendor.strip()

    try:
        response = requests.get(
            BASE_URL,
            headers=headers,
            params=params,
            timeout=15,
        )

        if response.status_code == 429:
            return {
                "success": False,
                "items": [],
                "error": (
                    "RapidAPI rate limit reached. "
                    "Try again later."
                ),
            }

        response.raise_for_status()

        payload = response.json()

    except requests.Timeout:
        return {
            "success": False,
            "items": [],
            "error": (
                "The RapidAPI security lookup timed out."
            ),
        }

    except requests.RequestException:
        return {
            "success": False,
            "items": [],
            "error": (
                "The RapidAPI security source is "
                "temporarily unavailable."
            ),
        }

    except ValueError:
        return {
            "success": False,
            "items": [],
            "error": (
                "RapidAPI returned an invalid response."
            ),
        }

    raw_items = payload.get("data", [])

    if not isinstance(raw_items, list):
        raw_items = []

    items = []

    for item in raw_items:
        if not isinstance(item, dict):
            continue

        items.append(
            {
                "cve_id": item.get("cveId"),
                "vendor": item.get("vendorProject"),
                "product": item.get("product"),
                "vulnerability_name": item.get(
                    "vulnerabilityName"
                ),
                "date_added": item.get("dateAdded"),
                "due_date": item.get("dueDate"),
                "required_action": item.get(
                    "requiredAction"
                ),
                "ransomware_use": item.get(
                    "knownRansomwareCampaignUse"
                ),
                "notes": item.get("notes"),
            }
        )

    return {
        "success": True,
        "query": query,
        "count": len(items),
        "items": items,
        "source": payload.get(
            "meta",
            {}
        ).get(
            "source",
            "cisa-kev"
        ),
        "catalog_version": payload.get(
            "meta",
            {}
        ).get(
            "catalogVersion"
        ),
        "error": None,
    }
