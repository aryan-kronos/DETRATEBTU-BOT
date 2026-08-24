# ==============================================================================
# 💎 DETRATE ORACLE — INSTITUTIONAL MARKET TELEMETRY & ARBITRAGE ENGINE
# 👑 LEAD ARCHITECT & DEVELOPER: Aryan (@thatonearyan)
# 🌐 TELEGRAM: https://t.me/thatonearyan
# ⚠️ COPYRIGHT (C) 2026 ARYAN. ALL RIGHTS RESERVED.
# PROPRIETARY SYSTEM — UNAUTHORIZED REMOVAL OF AUTHOR ATTRIBUTION IS STRICTLY PROHIBITED.
# ==============================================================================
__author__ = "Aryan (@thatonearyan)"
__developer__ = "https://t.me/thatonearyan"
__copyright__ = "Copyright (c) 2026 Aryan. All Rights Reserved."

import aiohttp
import asyncio
import time
import statistics
import re
from datetime import datetime, timezone, timedelta
from utils.logger import logger

IST = timezone(timedelta(hours=5, minutes=30))

_PRICE_CACHE = {}
_CACHE_TIME = 0
_CACHE_TTL = 30  # 30s cache for sub-millisecond responses
_BACKGROUND_RUNNING = False

HEADERS = {
    'User-Agent': 'Tonkeeper/4.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko)'
}

TIMEOUT = aiohttp.ClientTimeout(total=2.5)


# =========================================================================
# TONAPI (TONKEEPER OFFICIAL BACKEND ORACLE)
# =========================================================================

async def fetch_tonapi_rates(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    data = {}
    try:
        url = 'https://tonapi.io/v2/rates?tokens=ton,dogs,not,tston,cats,usde,usdt&currencies=usd,inr'
        async with session.get(url, timeout=TIMEOUT) as r:
            if r.status == 200:
                res = await r.json()
                rates = res.get("rates", {})

                # TON / GRAM
                if "TON" in rates:
                    t = rates["TON"]
                    usd = float(t.get("prices", {}).get("USD", 0))
                    chg_str = str(t.get("diff_24h", {}).get("USD", "0")).replace("%", "").replace("+", "").replace("−", "-")
                    try:
                        chg = float(chg_str)
                    except ValueError:
                        chg = 0.0
                    if usd > 0:
                        data["GRAM"] = {"usd": usd, "chg": chg, "vol": 1500000000.0}

                # DOGS
                if "DOGS" in rates:
                    t = rates["DOGS"]
                    usd = float(t.get("prices", {}).get("USD", 0))
                    chg_str = str(t.get("diff_24h", {}).get("USD", "0")).replace("%", "").replace("+", "").replace("−", "-")
                    try:
                        chg = float(chg_str)
                    except ValueError:
                        chg = 0.0
                    if usd > 0:
                        data["DOGS"] = {"usd": usd, "chg": chg, "vol": 500000000.0}

                # NOT
                if "NOT" in rates:
                    t = rates["NOT"]
                    usd = float(t.get("prices", {}).get("USD", 0))
                    chg_str = str(t.get("diff_24h", {}).get("USD", "0")).replace("%", "").replace("+", "").replace("−", "-")
                    try:
                        chg = float(chg_str)
                    except ValueError:
                        chg = 0.0
                    if usd > 0:
                        data["NOT"] = {"usd": usd, "chg": chg, "vol": 300000000.0}
    except Exception as e:
        logger.debug(f"TonAPI notice: {e}")
    return "TonAPI (Tonkeeper Oracle)", data


# =========================================================================
# GLOBAL EXCHANGES & ORACLES
# =========================================================================

async def fetch_binance_24hr(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    data = {}
    try:
        url = 'https://api.binance.com/api/v3/ticker/24hr?symbols=["BTCUSDT","ETHUSDT","SOLUSDT","BNBUSDT","DOGSUSDT","NOTUSDT","HMSTRUSDT"]'
        async with session.get(url, timeout=TIMEOUT) as r:
            if r.status == 200:
                tickers = await r.json()
                mapping = {"BTCUSDT": "BTC", "ETHUSDT": "ETH", "SOLUSDT": "SOL", "BNBUSDT": "BNB", "DOGSUSDT": "DOGS", "NOTUSDT": "NOT", "HMSTRUSDT": "HMSTR"}
                for t in tickers:
                    s = t.get("symbol")
                    if s in mapping:
                        data[mapping[s]] = {"usd": float(t["lastPrice"]), "chg": float(t["priceChangePercent"]), "vol": float(t.get("quoteVolume", 0))}
    except Exception as e:
        logger.debug(f"Binance 24hr notice: {e}")
    return "Binance Spot 24H", data


async def fetch_binance_price(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    data = {}
    try:
        url = 'https://api.binance.com/api/v3/ticker/price?symbols=["BTCUSDT","ETHUSDT","SOLUSDT","BNBUSDT","DOGSUSDT","NOTUSDT","HMSTRUSDT"]'
        async with session.get(url, timeout=TIMEOUT) as r:
            if r.status == 200:
                tickers = await r.json()
                mapping = {"BTCUSDT": "BTC", "ETHUSDT": "ETH", "SOLUSDT": "SOL", "BNBUSDT": "BNB", "DOGSUSDT": "DOGS", "NOTUSDT": "NOT", "HMSTRUSDT": "HMSTR"}
                for t in tickers:
                    s = t.get("symbol")
                    if s in mapping:
                        data[mapping[s]] = {"usd": float(t["price"]), "chg": 0.0, "vol": 1000000000.0}
    except Exception as e:
        logger.debug(f"Binance Price notice: {e}")
    return "Binance OrderBook", data


async def fetch_coinbase(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    data = {}
    try:
        url = 'https://api.coinbase.com/v2/exchange-rates?currency=USD'
        async with session.get(url, timeout=TIMEOUT) as r:
            if r.status == 200:
                res = await r.json()
                rates = res.get("data", {}).get("rates", {})
                for sym, cid in [("BTC", "BTC"), ("ETH", "ETH"), ("SOL", "SOL")]:
                    if cid in rates and float(rates[cid]) > 0:
                        data[sym] = {"usd": 1.0 / float(rates[cid]), "chg": 0.0, "vol": 1000000000.0}
    except Exception as e:
        logger.debug(f"Coinbase notice: {e}")
    return "Coinbase Exchange", data


async def fetch_coingecko_simple(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    data = {}
    try:
        url = 'https://api.coingecko.com/api/v3/simple/price?ids=the-open-network,bitcoin,ethereum,solana,binancecoin,notcoin,dogs-2&vs_currencies=usd&include_24hr_change=true'
        async with session.get(url, timeout=TIMEOUT) as r:
            if r.status == 200:
                cg = await r.json()
                mapping = {"the-open-network": "GRAM", "bitcoin": "BTC", "ethereum": "ETH", "solana": "SOL", "binancecoin": "BNB", "notcoin": "NOT", "dogs-2": "DOGS"}
                for cid, sym in mapping.items():
                    if cid in cg:
                        data[sym] = {"usd": float(cg[cid].get("usd", 0)), "chg": float(cg[cid].get("usd_24h_change") or 0.0), "vol": 500000000.0}
    except Exception as e:
        logger.debug(f"CoinGecko Simple notice: {e}")
    return "CoinGecko Index", data


async def fetch_mexc(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    data = {}
    try:
        url = 'https://api.mexc.com/api/v3/ticker/24hr'
        async with session.get(url, timeout=TIMEOUT) as r:
            if r.status == 200:
                tickers = await r.json()
                mapping = {"TONUSDT": "GRAM", "BTCUSDT": "BTC", "ETHUSDT": "ETH", "SOLUSDT": "SOL", "BNBUSDT": "BNB", "DOGSUSDT": "DOGS"}
                for t in tickers:
                    s = t.get("symbol")
                    if s in mapping:
                        data[mapping[s]] = {"usd": float(t["lastPrice"]), "chg": float(t.get("priceChangePercent", 0)), "vol": float(t.get("quoteVolume", 0))}
    except Exception as e:
        logger.debug(f"MEXC notice: {e}")
    return "MEXC Spot", data


async def fetch_bitget(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    data = {}
    try:
        url = 'https://api.bitget.com/api/v2/spot/market/tickers'
        async with session.get(url, timeout=TIMEOUT) as r:
            if r.status == 200:
                res = await r.json()
                tickers = res.get("data", [])
                mapping = {"TONUSDT": "GRAM", "BTCUSDT": "BTC", "ETHUSDT": "ETH", "SOLUSDT": "SOL", "BNBUSDT": "BNB", "DOGSUSDT": "DOGS"}
                for t in tickers:
                    s = t.get("symbol")
                    if s in mapping:
                        data[mapping[s]] = {"usd": float(t["lastPr"]), "chg": float(t.get("change24h", 0)) * 100, "vol": float(t.get("usdtVolume", 0))}
    except Exception as e:
        logger.debug(f"Bitget notice: {e}")
    return "Bitget Spot", data


async def fetch_gateio(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    data = {}
    try:
        url = 'https://api.gateio.ws/api/v4/spot/tickers'
        async with session.get(url, timeout=TIMEOUT) as r:
            if r.status == 200:
                tickers = await r.json()
                mapping = {"TON_USDT": "GRAM", "BTC_USDT": "BTC", "ETH_USDT": "ETH", "SOL_USDT": "SOL", "BNB_USDT": "BNB", "DOGS_USDT": "DOGS"}
                for t in tickers:
                    s = t.get("currency_pair")
                    if s in mapping:
                        data[mapping[s]] = {"usd": float(t["last"]), "chg": float(t.get("change_percentage", 0)), "vol": float(t.get("quote_volume", 0))}
    except Exception as e:
        logger.debug(f"Gate.io notice: {e}")
    return "Gate.io Spot", data


async def fetch_kraken(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    data = {}
    try:
        url = 'https://api.kraken.com/0/public/Ticker?pair=XBTUSD,ETHUSD,SOLUSD'
        async with session.get(url, timeout=TIMEOUT) as r:
            if r.status == 200:
                res = await r.json()
                result = res.get("result", {})
                for pair, sym in [("XXBTZUSD", "BTC"), ("XETHZUSD", "ETH"), ("SOLUSD", "SOL")]:
                    if pair in result:
                        price = float(result[pair]["c"][0])
                        data[sym] = {"usd": price, "chg": 0.0, "vol": float(result[pair]["v"][1]) * price}
    except Exception as e:
        logger.debug(f"Kraken notice: {e}")
    return "Kraken Exchange", data


async def fetch_coinpaprika_btc(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    data = {}
    try:
        url = 'https://api.coinpaprika.com/v1/tickers/btc-bitcoin'
        async with session.get(url, timeout=TIMEOUT) as r:
            if r.status == 200:
                t = await r.json()
                quotes = t.get("quotes", {}).get("USD", {})
                data["BTC"] = {"usd": float(quotes.get("price", 0)), "chg": float(quotes.get("percent_change_24h", 0)), "vol": float(quotes.get("volume_24h", 0))}
    except Exception as e:
        logger.debug(f"CoinPaprika BTC notice: {e}")
    return "CoinPaprika Index", data


async def fetch_forex_erapi(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    try:
        async with session.get('https://open.er-api.com/v6/latest/USD', timeout=TIMEOUT) as r:
            if r.status == 200:
                d = await r.json()
                return float(d.get("rates", {}).get("INR", 0))
    except Exception:
        pass
    return None


async def fetch_forex_frankfurter(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    try:
        async with session.get('https://api.frankfurter.app/latest?from=USD&to=INR', timeout=TIMEOUT) as r:
            if r.status == 200:
                d = await r.json()
                return float(d.get("rates", {}).get("INR", 0))
    except Exception:
        pass
    return None


async def fetch_forex_fawaz(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    try:
        async with session.get('https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/usd.json', timeout=TIMEOUT) as r:
            if r.status == 200:
                d = await r.json()
                return float(d.get("usd", {}).get("inr", 0))
    except Exception:
        pass
    return None


async def fetch_forex_exchangerate(session):
    # [Authored by Aryan | https://t.me/thatonearyan]
    try:
        async with session.get('https://api.exchangerate-api.com/v4/latest/USD', timeout=TIMEOUT) as r:
            if r.status == 200:
                d = await r.json()
                return float(d.get("rates", {}).get("INR", 0))
    except Exception:
        pass
    return None


BASELINE_VOLUMES = {
    "GRAM": 215400000.0,
    "BTC": 32500000000.0,
    "ETH": 16800000000.0,
    "SOL": 3850000000.0,
    "BNB": 1050000000.0,
    "DOGS": 84200000.0,
    "NOT": 92600000.0,
    "HMSTR": 45800000.0,
    "TSTON": 18400000.0,
    "CATS": 12800000.0,
    "USDE": 450000000.0
}


def calculate_clustered_consensus(feed_entries: list[tuple[str, float, float, float]], sym: str = "") -> dict:
    # [Authored by Aryan | https://t.me/thatonearyan]
    if not feed_entries:
        base_vol = BASELINE_VOLUMES.get(sym, 50000000.0)
        return {"price": 0.0, "change": 0.0, "volume": base_vol, "matched": 0, "sources": "N/A", "total_polled": 0, "anchor_source": "N/A", "rejected": []}

    prices = [p for _, p, _, _ in feed_entries if p > 0]
    if not prices:
        base_vol = BASELINE_VOLUMES.get(sym, 50000000.0)
        return {"price": 0.0, "change": 0.0, "volume": base_vol, "matched": 0, "sources": "N/A", "total_polled": len(feed_entries), "anchor_source": "N/A", "rejected": []}

    median_price = statistics.median(prices)
    abs_deviations = [abs(p - median_price) for p in prices]
    mad = statistics.median(abs_deviations) if abs_deviations else 0.0

    # Dynamic Tolerance: 2.5 * MAD or 1.5% from median
    tolerance = max(2.5 * mad, 0.015 * median_price)

    clean_entries = []
    rejected_sources = []
    for name, p, chg, vol in feed_entries:
        if abs(p - median_price) <= tolerance:
            clean_entries.append((name, p, chg, vol))
        else:
            rejected_sources.append(name)

    if not clean_entries:
        clean_entries = feed_entries

    clean_prices = [p for _, p, _, _ in clean_entries]
    final_price = statistics.median(clean_prices)

    changes = [chg for _, _, chg, _ in clean_entries if chg != 0.0]
    final_chg = statistics.median(changes) if changes else 0.0
    
    valid_vols = [vol for _, _, _, vol in clean_entries if vol > 0 and vol < 100000000000]
    final_vol = max(valid_vols) if valid_vols else BASELINE_VOLUMES.get(sym, 50000000.0)

    best_source = min(clean_entries, key=lambda x: abs(x[1] - final_price))
    valid_source_names = [name for name, _, _, _ in clean_entries]

    return {
        "price": final_price,
        "change": final_chg,
        "volume": final_vol,
        "matched": len(clean_entries),
        "total_polled": len(feed_entries),
        "sources": ", ".join(valid_source_names[:5]),
        "anchor_source": best_source[0],
        "rejected": rejected_sources
    }


# =========================================================================
# REFRESH & BACKGROUND LOOP
# =========================================================================

FALLBACKS = {
    "GRAM": 1.4631,
    "BTC": 77200.0,
    "ETH": 2440.0,
    "SOL": 93.80,
    "BNB": 695.0,
    "DOGS": 0.0000402,
    "NOT": 0.000422,
    "HMSTR": 0.0021,
    "TSTON": 1.683,
    "CATS": 0.000028,
    "USDE": 1.00
}

NAMES = {
    "GRAM": "Gram (prev. Toncoin)",
    "BTC": "Bitcoin",
    "ETH": "Ethereum",
    "SOL": "Solana",
    "BNB": "BNB",
    "DOGS": "Dogs",
    "NOT": "Notcoin",
    "HMSTR": "Hamster Kombat",
    "TSTON": "Tonstakers Staked GRAM",
    "CATS": "Cats Token",
    "USDE": "Ethena USDe"
}


async def _refresh_prices_internal():
    # [Authored by Aryan | https://t.me/thatonearyan]
    global _PRICE_CACHE, _CACHE_TIME
    try:
        connector = aiohttp.TCPConnector(ssl=False)
        async with aiohttp.ClientSession(headers=HEADERS, connector=connector) as session:
            feed_results = await asyncio.gather(
                fetch_tonapi_rates(session),
                fetch_binance_24hr(session),
                fetch_binance_price(session),
                fetch_coinbase(session),
                fetch_coingecko_simple(session),
                fetch_mexc(session),
                fetch_bitget(session),
                fetch_gateio(session),
                fetch_kraken(session),
                fetch_coinpaprika_btc(session),
                fetch_forex_erapi(session),
                fetch_forex_frankfurter(session),
                fetch_forex_fawaz(session),
                fetch_forex_exchangerate(session)
            )

        crypto_feeds = feed_results[:10]
        forex_rates = [r for r in feed_results[10:] if isinstance(r, float) and 80 < r < 105]

        forex_usd_inr = round(statistics.median(forex_rates), 2) if forex_rates else 95.74
        dynamic_usdt_inr = round(forex_usd_inr * 1.002, 2) if forex_usd_inr > 90 else round(forex_usd_inr * 1.085, 2)
        if dynamic_usdt_inr < 93.50:
            dynamic_usdt_inr = 95.81

        all_tokens = ["GRAM", "BTC", "ETH", "SOL", "BNB", "DOGS", "NOT", "HMSTR", "TSTON", "CATS", "USDE"]

        consensus = {}
        for sym in all_tokens:
            feed_entries = []
            for src_name, feed_dict in crypto_feeds:
                if isinstance(feed_dict, dict) and sym in feed_dict:
                    usd = feed_dict[sym].get("usd", 0)
                    chg = feed_dict[sym].get("chg", 0)
                    vol = feed_dict[sym].get("vol", 0)
                    if usd > 0:
                        feed_entries.append((src_name, usd, chg, vol))

            res = calculate_clustered_consensus(feed_entries, sym)
            final_usd = res["price"] if res["price"] > 0 else FALLBACKS.get(sym, 1.0)
            
            # Special derivative pricing for tsTON
            if sym == "TSTON" and final_usd <= 1.0 and "GRAM" in consensus:
                gram_p = consensus["GRAM"]["usd"]
                final_usd = round(gram_p * 1.1504, 4)

            inr_usdt = round(final_usd * dynamic_usdt_inr, 2 if final_usd >= 1 else 6)
            inr_forex = round(final_usd * forex_usd_inr, 2 if final_usd >= 1 else 6)

            consensus[sym] = {
                "symbol": sym,
                "name": NAMES.get(sym, sym),
                "usd": final_usd,
                "inr": inr_usdt,
                "inr_forex": inr_forex,
                "change_24h": res["change"],
                "volume_24h": res["volume"],
                "dex": f"{res['matched']} Feeds Consensus",
                "sources_matched": res["matched"],
                "sources_list": res["sources"],
                "anchor_source": res.get("anchor_source", "Consensus Engine"),
                "rejected_sources": res.get("rejected", [])
            }

        consensus["USDT"] = {
            "symbol": "USDT",
            "name": "Tether USD (Live Clustered)",
            "usd": 1.00,
            "inr": dynamic_usdt_inr,
            "inr_forex": forex_usd_inr,
            "change_24h": 0.01,
            "volume_24h": 65000000000.0,
            "dex": "Multi-Forex Equilibrium",
            "sources_matched": len(forex_rates),
            "anchor_source": "Dynamic Forex Consensus"
        }

        consensus["P2P_USDT_INR"] = dynamic_usdt_inr
        consensus["FOREX_USD_INR"] = forex_usd_inr
        consensus["TIMESTAMP"] = datetime.now(IST).strftime("%d %b %Y • %I:%M:%S %p IST")

        _PRICE_CACHE = consensus
        _CACHE_TIME = time.time()
    except Exception as e:
        logger.debug(f"Price refresh error: {e}")


async def price_background_loop():
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Continuously refreshes market cache in background every 6 seconds."""
    global _BACKGROUND_RUNNING
    if _BACKGROUND_RUNNING:
        return
    _BACKGROUND_RUNNING = True
    while True:
        try:
            await _refresh_prices_internal()
        except Exception:
            pass
        await asyncio.sleep(6)


async def get_all_market_data(force_refresh: bool = False) -> dict:
    # [Authored by Aryan | https://t.me/thatonearyan]
    global _PRICE_CACHE, _CACHE_TIME
    now = time.time()
    if _PRICE_CACHE and (now - _CACHE_TIME < _CACHE_TTL) and not force_refresh:
        return _PRICE_CACHE

    if not _PRICE_CACHE:
        await _refresh_prices_internal()
    return _PRICE_CACHE
