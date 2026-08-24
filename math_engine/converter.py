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

import re
from renderer.card_engine import format_inr_display
from utils.custom_emoji import tg_emoji, premiumize_text
from math_engine.evaluator import safe_calculate
from config import DEVELOPER_URL

ALIAS_MAP = {
    # Cryptos
    "gram": "GRAM", "ton": "GRAM", "toncoin": "GRAM", "gramtoken": "GRAM",
    "btc": "BTC", "bitcoin": "BTC", "sat": "SAT", "sats": "SAT",
    "eth": "ETH", "ethereum": "ETH", "ether": "ETH",
    "sol": "SOL", "solana": "SOL",
    "bnb": "BNB", "binance": "BNB", "bsc": "BNB",
    "dogs": "DOGS", "not": "NOT", "notcoin": "NOT",
    "hmstr": "HMSTR", "hamster": "HMSTR",
    "usdt": "USDT", "tether": "USDT", "usd₮": "USDT",
    
    # Fiats
    "usd": "USD", "dollar": "USD", "dollars": "USD", "bucks": "USD", "$": "USD",
    "inr": "INR", "rs": "INR", "rupee": "INR", "rupees": "INR", "₹": "INR",
    "aed": "AED", "dirham": "AED", "dirhams": "AED",
    "pkr": "PKR",
    "eur": "EUR", "euro": "EUR", "euros": "EUR", "€": "EUR",
    "gbp": "GBP", "pound": "GBP", "pounds": "GBP", "£": "GBP",
    "rub": "RUB", "ruble": "RUB", "rubles": "RUB", "₽": "RUB"
}

FIAT_USD_RATES = {
    "USD": 1.0,
    "USDT": 1.0,
    "AED": 1.0 / 3.6725,
    "PKR": 1.0 / 278.50,
    "EUR": 1.085,
    "GBP": 1.285,
    "RUB": 1.0 / 92.50
}


def normalize_asset(name: str) -> str:
    # [Authored by Aryan | https://t.me/thatonearyan]
    if not name:
        return ""
    clean = name.lower().replace(" ", "").replace("_", "").replace("-", "")
    return ALIAS_MAP.get(clean, ALIAS_MAP.get(name.lower(), name.upper()))


def get_asset_usd_price(sym: str, market: dict) -> float:
    # [Authored by Aryan | https://t.me/thatonearyan]
    sym = normalize_asset(sym)
    if not sym:
        return 0.0

    forex_inr = market.get("FOREX_USD_INR", 95.72)
    p2p_inr = market.get("P2P_USDT_INR", 95.91)

    if sym == "INR":
        return 1.0 / p2p_inr
    if sym in FIAT_USD_RATES:
        return FIAT_USD_RATES[sym]
    if sym == "SAT":
        btc_p = market.get("BTC", {}).get("usd", 77200.0)
        return btc_p / 100000000.0
    if sym in market and isinstance(market[sym], dict):
        return market[sym].get("usd", 0.0)

    return 0.0


def _parse_qty_string(raw_str: str) -> float | None:
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Parses numbers, expressions, and multipliers like '10k', '1.5m', '100+50'."""
    clean = raw_str.strip().lower().replace(",", "")
    
    # Multipliers
    if clean.endswith("k"):
        val = _parse_qty_string(clean[:-1])
        return val * 1000 if val is not None else None
    elif clean.endswith("m"):
        val = _parse_qty_string(clean[:-1])
        return val * 1000000 if val is not None else None
    elif clean.endswith("b"):
        val = _parse_qty_string(clean[:-1])
        return val * 1000000000 if val is not None else None

    try:
        return float(clean)
    except ValueError:
        pass

    calc = safe_calculate(clean)
    if calc is not None:
        return float(calc)

    sanitized = re.sub(r'[^0-9\.]', '', clean)
    try:
        if sanitized and sanitized != ".":
            return float(sanitized)
    except ValueError:
        pass

    return None


def extract_multi_tokens(text: str) -> list[str]:
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Extracts a list of recognized asset tokens from free text."""
    words = [re.sub(r'[^a-zA-Z\$\€\£\₹]', '', w) for w in text.lower().split()]
    tokens = []
    for w in words:
        if not w:
            continue
        sym = normalize_asset(w)
        if sym and sym not in tokens and sym in ["GRAM", "BTC", "ETH", "SOL", "BNB", "DOGS", "NOT", "HMSTR", "USDT", "INR", "USD", "AED", "PKR", "EUR", "GBP", "RUB", "SAT"]:
            tokens.append(sym)
    return tokens


def parse_conversion_query(query_str: str) -> tuple[float, str, str] | None:
    # [Authored by Aryan | https://t.me/thatonearyan]
    """
    Bulletproof Natural Language Parser.
    Handles:
    - '0.728712 btc to inr'
    - '100 gram in usdt'
    - '10k usdt to inr'
    - 'usdt inr'
    - 'btc to eth'
    - 'btc eth'
    - '$50 in inr'
    """
    q = query_str.strip().lower()

    # Prefix currency support: '$100 in inr' or '₹500 in usdt'
    prefix_match = re.match(r'^([\$\€\£\₹])\s*([0-9\.,kmKM\+\-\*\/\(\)]+)\s*(?:in|to|into|as|\->|=)?\s*([a-zA-Z\$\€\£\₹]+)?$', q)
    if prefix_match:
        curr_sym = prefix_match.group(1)
        qty_raw = prefix_match.group(2)
        target_raw = prefix_match.group(3) or "INR"
        qty = _parse_qty_string(qty_raw)
        from_sym = normalize_asset(curr_sym)
        to_sym = normalize_asset(target_raw)
        if qty and from_sym and to_sym:
            return qty, from_sym, to_sym

    # Unit Scale Pattern: <qty> <lakh|crore|million|billion|k|m|cr|l> <from> [in|to] <to> (e.g. '1.5 lakh inr to usdt', '2 cr inr in btc')
    m_unit = re.match(r'^([0-9\.]+)\s*(lakhs|lakh|lacs|lac|l|crores|crore|cr|million|billion|k|m|b)\s+([a-zA-Z\$\€\£\₹]+)\s*(?:in|to|into|as|\->|=|\/|vs|for)\s+([a-zA-Z\$\€\£\₹]+)$', q)
    if m_unit:
        base = float(m_unit.group(1))
        unit = m_unit.group(2)
        mult = 1.0
        if unit in ["lakhs", "lakh", "lacs", "lac", "l"]:
            mult = 100000.0
        elif unit in ["crores", "crore", "cr"]:
            mult = 10000000.0
        elif unit in ["million", "m"]:
            mult = 1000000.0
        elif unit in ["billion", "b"]:
            mult = 1000000000.0
        elif unit in ["k"]:
            mult = 1000.0
        from_sym = normalize_asset(m_unit.group(3))
        to_sym = normalize_asset(m_unit.group(4))
        if from_sym and to_sym and from_sym != to_sym:
            return base * mult, from_sym, to_sym

    # Pattern 1: <qty> <from> [in|to|into|as|->|=] <to> (using strict word boundaries)
    m1 = re.match(r'^([0-9\.,a-zA-Z\+\-\*\/\(\)]+?)\s+([a-zA-Z\$\€\£\₹]+)\s+(?:in|to|into|as|\->|=|\/|vs|for)\s+([a-zA-Z\$\€\£\₹]+)$', q)
    if m1:
        qty = _parse_qty_string(m1.group(1))
        from_sym = normalize_asset(m1.group(2))
        to_sym = normalize_asset(m1.group(3))
        if qty is not None and from_sym and to_sym and from_sym != to_sym:
            return qty, from_sym, to_sym

    # Pattern 2: <from> [in|to|into|as|->|=] <to> (unit 1.0 conversion)
    m2 = re.match(r'^([a-zA-Z\$\€\£\₹]+)\s+(?:in|to|into|as|\->|=|\/|vs|for)\s+([a-zA-Z\$\€\£\₹]+)$', q)
    if m2:
        from_sym = normalize_asset(m2.group(1))
        to_sym = normalize_asset(m2.group(2))
        if from_sym and to_sym and from_sym != to_sym:
            return 1.0, from_sym, to_sym

    # Pattern 3: Slash notation (e.g. btc/eth, ton/usdt)
    m3 = re.match(r'^([a-zA-Z\$\€\£\₹]+)\/([a-zA-Z\$\€\£\₹]+)$', q)
    if m3:
        from_sym = normalize_asset(m3.group(1))
        to_sym = normalize_asset(m3.group(2))
        if from_sym and to_sym and from_sym != to_sym:
            return 1.0, from_sym, to_sym

    # Pattern 4: <qty> <from> <to> (e.g. '100 gram usdt', '500 usdt inr')
    m4 = re.match(r'^([0-9\.,a-zA-Z\+\-\*\/\(\)]+?)\s+([a-zA-Z\$\€\£\₹]+)\s+([a-zA-Z\$\€\£\₹]+)$', q)
    if m4:
        qty = _parse_qty_string(m4.group(1))
        from_sym = normalize_asset(m4.group(2))
        to_sym = normalize_asset(m4.group(3))
        if qty is not None and from_sym and to_sym and from_sym != to_sym:
            return qty, from_sym, to_sym

    # Pattern 5: <from> <to> (e.g. 'usdt inr', 'btc eth', 'gram usdt') -> default qty=1.0
    m5 = re.match(r'^([a-zA-Z\$\€\£\₹]+)\s+([a-zA-Z\$\€\£\₹]+)$', q)
    if m5:
        from_sym = normalize_asset(m5.group(1))
        to_sym = normalize_asset(m5.group(2))
        if from_sym and to_sym and from_sym != to_sym:
            return 1.0, from_sym, to_sym

    # Pattern 6: <qty> <from> (e.g. '100 gram', '0.5 btc', '500 usdt') -> default target INR
    m6 = re.match(r'^([0-9\.,a-zA-Z\+\-\*\/\(\)]+?)\s*([a-zA-Z\$\€\£\₹]+)$', q)
    if m6:
        qty = _parse_qty_string(m6.group(1))
        from_sym = normalize_asset(m6.group(2))
        if qty is not None and from_sym:
            to_sym = "USDT" if from_sym == "INR" else "INR"
            return qty, from_sym, to_sym

    return None


def execute_conversion(qty: float, from_sym: str, to_sym: str, market: dict) -> dict:
    # [Authored by Aryan | https://t.me/thatonearyan]
    from_sym = normalize_asset(from_sym)
    to_sym = normalize_asset(to_sym)

    from_usd_rate = get_asset_usd_price(from_sym, market)
    to_usd_rate = get_asset_usd_price(to_sym, market)

    if from_usd_rate <= 0 or to_usd_rate <= 0:
        raise ValueError(f"Could not fetch live rate for {from_sym} or {to_sym}.")

    total_usd = qty * from_usd_rate
    target_qty = total_usd / to_usd_rate

    p2p_rate = market.get("P2P_USDT_INR", 95.91)
    forex_rate = market.get("FOREX_USD_INR", 95.72)

    total_inr_p2p = total_usd * p2p_rate
    total_inr_forex = total_usd * forex_rate

    rate_direct = from_usd_rate / to_usd_rate

    return {
        "qty": qty,
        "from_sym": from_sym,
        "to_sym": to_sym,
        "target_qty": target_qty,
        "total_usd": total_usd,
        "total_inr_p2p": total_inr_p2p,
        "total_inr_forex": total_inr_forex,
        "rate_direct": rate_direct,
        "from_usd_rate": from_usd_rate,
        "to_usd_rate": to_usd_rate,
        "p2p_rate": p2p_rate,
        "forex_rate": forex_rate
    }


def format_conversion_message(res: dict) -> str:
    # [Authored by Aryan | https://t.me/thatonearyan]
    qty = res["qty"]
    from_sym = res["from_sym"]
    to_sym = res["to_sym"]
    target_qty = res["target_qty"]
    total_usd = res["total_usd"]
    total_inr_p2p = res["total_inr_p2p"]
    p2p_rate = res["p2p_rate"]
    rate_direct = res["rate_direct"]

    if to_sym in ["INR", "USD", "AED", "EUR", "GBP", "PKR", "RUB"]:
        if to_sym == "INR":
            target_str = f"₹{target_qty:,.2f} INR" if target_qty >= 1 else (f"₹{target_qty:,.4f} INR" if target_qty >= 0.01 else f"₹{target_qty:,.6f} INR")
        elif to_sym == "USD":
            target_str = f"${target_qty:,.2f} USD" if target_qty >= 1 else (f"${target_qty:,.4f} USD" if target_qty >= 0.01 else f"${target_qty:,.8f} USD")
        else:
            target_str = f"{target_qty:,.2f} {to_sym}" if target_qty >= 1 else f"{target_qty:,.6f} {to_sym}"
    elif to_sym == "USDT":
        target_str = f"{target_qty:,.2f} USDT" if target_qty >= 1 else f"{target_qty:,.6f} USDT"
    elif to_sym == "BTC":
        target_str = f"{target_qty:.8f} BTC"
    elif to_sym == "SAT":
        target_str = f"{target_qty:,.0f} SATS"
    else:
        target_str = f"{target_qty:,.4f} {to_sym}" if target_qty < 1 else f"{target_qty:,.2f} {to_sym}"

    if rate_direct < 0.0001:
        rate_str = f"1 {from_sym} = {rate_direct:.8f} {to_sym}"
    elif rate_direct < 10:
        rate_str = f"1 {from_sym} = {rate_direct:.4f} {to_sym}"
    else:
        rate_str = f"1 {from_sym} = {rate_direct:,.2f} {to_sym}"

    emoji_icon = tg_emoji('diamond', '💎') if from_sym in ["GRAM", "TON"] else (
        tg_emoji('btc', '🪙') if from_sym == "BTC" else (
            tg_emoji('eth', '🔷') if from_sym == "ETH" else (
                tg_emoji('sol', '☀️') if from_sym == "SOL" else (
                    tg_emoji('cart', '🛒') if from_sym == "USDT" else tg_emoji('converter', '💱')
                )
            )
        )
    )

    msg = premiumize_text(f"""{emoji_icon} <b>UNIVERSAL CONVERSION ORACLE</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
💱 <b>{qty:g} {from_sym}</b> ➔ <b><code>{target_str}</code></b>

<blockquote>
📊 <b>Conversion Metrics:</b>
• <b>Direct Exchange Rate:</b> <code>{rate_str}</code>
• <b>USD Benchmark:</b> <code>${total_usd:,.2f} USD</code>
• <b>INR Valuation (P2P):</b> <code>{format_inr_display(total_inr_p2p)}</code> (at ₹{p2p_rate:.2f}/USDT)
</blockquote>

<i>⚡ Sub-Second Institutional Clustered Rates</i>

{tg_emoji('fast', '⚡')} <b>Developed by <a href='{DEVELOPER_URL}'>@thatonearyan</a></b>""")
    return msg


def format_multi_asset_matrix(tokens: list[str], market: dict) -> str:
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Formats an instant multi-token live price matrix for queries like 'usdt inr eth btc'."""
    p2p_rate = market.get("P2P_USDT_INR", 95.91)
    forex_rate = market.get("FOREX_USD_INR", 95.72)
    time_str = market.get("TIMESTAMP", "")

    lines = []
    for sym in tokens:
        if sym == "INR":
            lines.append(f"🇮🇳 <b>INR:</b> <code>₹{p2p_rate:.2f}/USDT (P2P)</code> • <code>₹{forex_rate:.2f}/USD (Forex)</code>")
        elif sym == "USDT":
            lines.append(f"🛒 <b>USDT:</b> <code>$1.00 USD</code> • <b>₹{p2p_rate:.2f} INR</b>")
        elif sym in market and isinstance(market[sym], dict):
            c = market[sym]
            usd_p = c.get("usd", 0.0)
            inr_p = c.get("inr", usd_p * p2p_rate)
            chg = c.get("change_24h", 0.0)
            usd_s = f"${usd_p:,.4f}" if usd_p < 1 else f"${usd_p:,.2f}"
            inr_s = format_inr_display(inr_p)
            
            icon = "💎" if sym in ["GRAM", "TON"] else ("🪙" if sym == "BTC" else ("🔷" if sym == "ETH" else ("☀️" if sym == "SOL" else ("🟡" if sym == "BNB" else "⭐"))))
            lines.append(f"{icon} <b>{sym}:</b> <code>{usd_s}</code> | <b>{inr_s}</b> (<code>{chg:+.2f}%</code>)")
        elif sym in FIAT_USD_RATES:
            usd_val = FIAT_USD_RATES[sym]
            inr_val = usd_val * forex_rate
            lines.append(f"🏛️ <b>{sym}:</b> <code>${usd_val:,.4f} USD</code> | <b>₹{inr_val:,.2f} INR</b>")

    rows_str = "\n".join(lines)
    msg = premiumize_text(f"""{tg_emoji('chart', '📊')} <b>MULTI-ASSET MARKET MATRIX</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
{rows_str}
━━━━━━━━━━━━━━━━━━━━━━━━━━
🕒 <i>Updated: {time_str}</i>

{tg_emoji('fast', '⚡')} <b>Developed by <a href='{DEVELOPER_URL}'>@thatonearyan</a></b>""")
    return msg
