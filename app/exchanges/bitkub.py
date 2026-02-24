import requests

API_URL = "https://api.bitkub.com/api/v3/market/asks"


def get_thb_per_usdt() -> float:
    try:
        r = requests.get(
            API_URL,
            params={"sym": "USDT_THB", "lmt": 1},
            timeout=5
        )
        r.raise_for_status()
        data = r.json()

        return float(data["result"][0]["price"])

    except (KeyError, IndexError, ValueError) as e:
        raise RuntimeError("Bitkub: bad response structure") from e

    except requests.RequestException as e:
        raise RuntimeError("Bitkub: request failed") from e
