import os
import statistics
from bybit_p2p import P2P
from dotenv import load_dotenv

load_dotenv()

api = P2P(
    testnet=False,
    api_key=os.getenv("BYBIT_API_KEY"),
    api_secret=os.getenv("BYBIT_API_SECRET")
)


def _get_ads(limit: int = 10) -> list[dict]:
    raw_data = api.get_online_ads(
        tokenId="USDT",
        currencyId="RUB",
        side="1"
    )
    items = raw_data["result"]["items"]

    ads = []
    for item in items[:limit]:
        ads.append({
            "price": float(item["price"]),
            "min": float(item["minAmount"]),
            "max": float(item["maxAmount"]),
            "order_count": item["orderNum"],
            "complete_rate": float(item["recentExecuteRate"]),
        })
    return ads


def _get_fair_price(ads: list[dict], max_spread=0.008) -> float:
    prices = sorted(ad["price"] for ad in ads)

    if len(prices) < 4:
        return statistics.median(prices)

    median = statistics.median(prices)
    spread = (prices[-1] - prices[0]) / median

    if spread <= max_spread:
        return median

    q1 = statistics.quantiles(prices, n=4)[0]
    filtered = [p for p in prices if p >= q1]

    return statistics.median(filtered) if filtered else median


def get_rub_per_usdt() -> float:
    ads = _get_ads()
    return _get_fair_price(ads)
