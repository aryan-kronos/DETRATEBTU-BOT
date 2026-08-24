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

import io
import asyncio
from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from api.prices import get_all_market_data
from renderer.card_engine import generate_single_coin_card, format_inr_display
from keyboards.inline import coin_card_action_keyboard, back_home_keyboard
from utils.custom_emoji import tg_emoji, premiumize_text
from config import DEVELOPER_URL


def brand_footer() -> str:
    # [Authored by Aryan | https://t.me/thatonearyan]
    return f"{tg_emoji('fast', '⚡')} <b>Developed by <a href='{DEVELOPER_URL}'>@thatonearyan</a></b>"


async def price_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    symbol = "GRAM"
    if context.args:
        raw_sym = context.args[0].upper()
        symbol = "GRAM" if raw_sym in ["GRAM", "TON"] else raw_sym

    market = await get_all_market_data()
    coin = market.get(symbol, market.get("GRAM"))
    p2p_rate = market.get("P2P_USDT_INR", 95.91)

    # Generate bespoke Retina WebP card for this exact coin
    webp_card = generate_single_coin_card(coin, p2p_rate)

    usd_val = coin.get("usd", 0.0)
    inr_val = coin.get("inr", round(usd_val * p2p_rate, 2))
    usd_str = f"${usd_val:,.6f}".rstrip('0') if usd_val < 0.01 else (f"${usd_val:,.4f}" if usd_val < 1 else f"${usd_val:,.2f}")
    inr_str = format_inr_display(inr_val)

    vol = coin.get("volume_24h", 215400000.0)
    vol_str = f"${vol/1000000000:.2f}B" if vol >= 1000000000 else (f"${vol/1000000:.2f}M" if vol >= 1000000 else f"${vol/1000:.1f}K")

    caption = premiumize_text(f"""{tg_emoji('diamond', '💎')} <b>{coin.get('name', symbol)} ({coin.get('symbol', symbol)}) Spot Card</b>
━━━━━━━━━━━━━━━━━━━━
💵 <b>USD Spot:</b> <code>{usd_str}</code>
🇮🇳 <b>INR Rate (P2P):</b> <code>{inr_str}</code> (at ₹{p2p_rate:.2f}/USDT)
📈 <b>24H Change:</b> <code>{coin.get('change_24h', 0):+.2f}%</code>
📊 <b>24H Volume:</b> <code>{vol_str} USD</code>
🛒 <b>Binance P2P:</b> <code>₹{p2p_rate:.2f} / USDT</code>
━━━━━━━━━━━━━━━━━━━━
<i>Developed by <a href='{DEVELOPER_URL}'>@thatonearyan</a></i>""")

    card_bytes = webp_card.getvalue()

    if update.message:
        photo_stream = io.BytesIO(card_bytes)
        photo_stream.name = f"{symbol.lower()}_card.webp"
        await update.message.reply_photo(
            photo=photo_stream,
            caption=caption,
            parse_mode=ParseMode.HTML,
            reply_markup=coin_card_action_keyboard(symbol)
        )
    elif update.callback_query:
        query = update.callback_query
        photo_stream = io.BytesIO(card_bytes)
        photo_stream.name = f"{symbol.lower()}_card.webp"
        try:
            if query.message and query.message.photo:
                try:
                    await query.message.delete()
                except Exception:
                    pass
                await query.message.chat.send_photo(
                    photo=photo_stream,
                    caption=caption,
                    parse_mode=ParseMode.HTML,
                    reply_markup=coin_card_action_keyboard(symbol)
                )
            else:
                await query.message.reply_photo(
                    photo=photo_stream,
                    caption=caption,
                    parse_mode=ParseMode.HTML,
                    reply_markup=coin_card_action_keyboard(symbol)
                )
        except Exception:
            ps2 = io.BytesIO(card_bytes)
            ps2.name = f"{symbol.lower()}_card.webp"
            await query.message.chat.send_photo(
                photo=ps2,
                caption=caption,
                parse_mode=ParseMode.HTML,
                reply_markup=coin_card_action_keyboard(symbol)
            )


async def market_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    market = await get_all_market_data()
    p2p = market.get("P2P_USDT_INR", 95.91)
    time_str = market.get("TIMESTAMP", "")

    btc = market.get("BTC", {})
    eth = market.get("ETH", {})
    sol = market.get("SOL", {})
    bnb = market.get("BNB", {})
    gram = market.get("GRAM", {})

    text = premiumize_text(f"""{tg_emoji('chart', '📊')} <b>INSTITUTIONAL MARKET MATRIX ORACLE</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

🪙 <b>BTC:</b> <code>${btc.get('usd', 0):,.2f}</code> | <b>{format_inr_display(btc.get('inr', 0))}</b> (<code>{btc.get('change_24h', 0):+.2f}%</code>)
🔷 <b>ETH:</b> <code>${eth.get('usd', 0):,.2f}</code> | <b>{format_inr_display(eth.get('inr', 0))}</b> (<code>{eth.get('change_24h', 0):+.2f}%</code>)
☀️ <b>SOL:</b> <code>${sol.get('usd', 0):,.2f}</code> | <b>{format_inr_display(sol.get('inr', 0))}</b> (<code>{sol.get('change_24h', 0):+.2f}%</code>)
🟡 <b>BNB:</b> <code>${bnb.get('usd', 0):,.2f}</code> | <b>{format_inr_display(bnb.get('inr', 0))}</b> (<code>{bnb.get('change_24h', 0):+.2f}%</code>)
💎 <b>GRAM:</b> <code>${gram.get('usd', 0):,.4f}</code> | <b>{format_inr_display(gram.get('inr', 0))}</b> (<code>{gram.get('change_24h', 0):+.2f}%</code>)

━━━━━━━━━━━━━━━━━━━━━━━━━━
🛒 <b>Binance P2P Rate:</b> <code>₹{p2p:.2f} / USDT</code>
🕒 <i>Updated: {time_str}</i>

{brand_footer()}""")

    if update.message:
        await update.message.reply_text(text, parse_mode=ParseMode.HTML, reply_markup=back_home_keyboard())
    elif update.callback_query:
        query = update.callback_query
        if query.message and query.message.photo:
            try:
                asyncio.create_task(query.message.delete())
            except Exception:
                pass
            await query.message.chat.send_message(
                text=text,
                parse_mode=ParseMode.HTML,
                reply_markup=back_home_keyboard(),
                disable_web_page_preview=True
            )
        else:
            try:
                await query.edit_message_text(text, parse_mode=ParseMode.HTML, reply_markup=back_home_keyboard())
            except Exception:
                await query.message.chat.send_message(
                    text=text,
                    parse_mode=ParseMode.HTML,
                    reply_markup=back_home_keyboard(),
                    disable_web_page_preview=True
                )
