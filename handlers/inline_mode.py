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

import uuid
from telegram import Update, InlineQueryResultArticle, InputTextMessageContent, InlineQueryResultPhoto
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from api.prices import get_all_market_data
from math_engine.converter import parse_conversion_query, execute_conversion, format_conversion_message
from math_engine.evaluator import safe_calculate
from renderer.card_engine import format_inr_display
from utils.custom_emoji import premiumize_text, tg_emoji
from config import DEVELOPER_URL


async def inline_query_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    query = update.inline_query.query.strip()
    results = []

    market = await get_all_market_data()
    p2p_rate = market.get("P2P_USDT_INR", 95.91)

    # If empty query: provide quick top coins & market overview
    if not query:
        for sym in ["GRAM", "BTC", "ETH", "SOL", "BNB", "USDT"]:
            c = market.get(sym, {})
            usd = c.get("usd", 0)
            inr = c.get("inr", usd * p2p_rate)
            chg = c.get("change_24h", 0)
            text = premiumize_text(f"""💎 <b>{sym} Live Spot Rate</b>
━━━━━━━━━━━━━━━━━━
💵 <b>USD:</b> <code>${usd:,.4f}</code> if usd < 1 else <code>${usd:,.2f}</code>
🇮🇳 <b>INR:</b> <code>{format_inr_display(inr)}</code> (<code>{chg:+.2f}%</code>)
🛒 <b>P2P USDT:</b> <code>₹{p2p_rate:.2f} INR</code>

⚡ <i>DetRate Oracle • <a href='{DEVELOPER_URL}'>@thatonearyan</a></i>""")

            results.append(
                InlineQueryResultArticle(
                    id=str(uuid.uuid4()),
                    title=f"{sym} — ${usd:,.2f} | {format_inr_display(inr)}",
                    description=f"24h Change: {chg:+.2f}% • P2P: ₹{p2p_rate:.2f}",
                    input_message_content=InputTextMessageContent(text, parse_mode=ParseMode.HTML)
                )
            )
        return await update.inline_query.answer(results, cache_time=5)

    # 1. Conversion query (e.g. '100 gram in usdt', '0.5 btc in inr', 'btc to eth')
    p = parse_conversion_query(query)
    if p:
        try:
            res = execute_conversion(p[0], p[1], p[2], market)
            msg = format_conversion_message(res)
            target_s = f"{res['target_qty']:,.2f} {res['to_sym']}"
            results.append(
                InlineQueryResultArticle(
                    id=str(uuid.uuid4()),
                    title=f"{p[0]:g} {p[1]} ➔ {target_s}",
                    description=f"USD: ${res['total_usd']:,.2f} • Rate: 1 {p[1]} = {res['rate_direct']:.4f} {p[2]}",
                    input_message_content=InputTextMessageContent(msg, parse_mode=ParseMode.HTML)
                )
            )
        except Exception:
            pass

    # 2. Math Calculation (e.g. '6*6', '500+18%', '1500/4')
    calc_res = safe_calculate(query)
    if calc_res is not None:
        msg = premiumize_text(f"""🧮 <b>Instant Calculator</b>
━━━━━━━━━━━━━━━━━━
<blockquote><code>{query} = {calc_res}</code></blockquote>

⚡ <i>DetRate Oracle • <a href='{DEVELOPER_URL}'>@thatonearyan</a></i>""")
        results.append(
            InlineQueryResultArticle(
                id=str(uuid.uuid4()),
                title=f"Calculate: {query} = {calc_res}",
                description="Instant Math & PnL Engine",
                input_message_content=InputTextMessageContent(msg, parse_mode=ParseMode.HTML)
            )
        )

    # 3. Specific Coin Lookup
    sym_query = query.upper()
    if sym_query in ["GRAM", "TON", "BTC", "ETH", "SOL", "BNB", "USDT", "DOGS", "NOT", "HMSTR"]:
        sym = "GRAM" if sym_query == "TON" else sym_query
        c = market.get(sym, {})
        usd = c.get("usd", 0)
        inr = c.get("inr", usd * p2p_rate)
        chg = c.get("change_24h", 0)
        usd_s = f"${usd:,.4f}" if usd < 1 else f"${usd:,.2f}"
        text = premiumize_text(f"""💎 <b>{sym} Live Spot Rate</b>
━━━━━━━━━━━━━━━━━━
💵 <b>USD:</b> <code>{usd_s}</code>
🇮🇳 <b>INR:</b> <code>{format_inr_display(inr)}</code> (<code>{chg:+.2f}%</code>)
🛒 <b>P2P USDT:</b> <code>₹{p2p_rate:.2f} INR</code>

⚡ <i>DetRate Oracle • <a href='{DEVELOPER_URL}'>@thatonearyan</a></i>""")
        results.append(
            InlineQueryResultArticle(
                id=str(uuid.uuid4()),
                title=f"{sym} — {usd_s} | {format_inr_display(inr)}",
                description=f"24h: {chg:+.2f}% • P2P: ₹{p2p_rate:.2f}",
                input_message_content=InputTextMessageContent(text, parse_mode=ParseMode.HTML)
            )
        )

    return await update.inline_query.answer(results, cache_time=3)
