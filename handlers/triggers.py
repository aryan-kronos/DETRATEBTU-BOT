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
import asyncio
from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from math_engine.evaluator import safe_calculate
from math_engine.converter import (
    parse_conversion_query,
    execute_conversion,
    format_conversion_message,
    extract_multi_tokens,
    format_multi_asset_matrix
)
from api.prices import get_all_market_data
from api.wallet_auditor import classify_address, audit_wallet
from handlers.wallet_check import render_audit_page
from renderer.card_engine import generate_single_coin_card, format_inr_display
from keyboards.inline import coin_card_action_keyboard, group_trigger_keyboard, wallet_audit_keyboard
from utils.custom_emoji import tg_emoji, premiumize_text
from config import DEVELOPER_URL


def brand_footer() -> str:
    # [Authored by Aryan | https://t.me/thatonearyan]
    return f"{tg_emoji('fast', '⚡')} <b>Developed by <a href='{DEVELOPER_URL}'>@thatonearyan</a></b>"


async def smart_chat_trigger(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    if not update.message or not update.message.text:
        return

    text = update.message.text.strip()

    # 1. Direct Blockchain Address or Domain Trigger (e.g. aryan.ton, 0xd8dA..., EQCD...)
    chain_type, clean_input = classify_address(text)
    if chain_type in ["TON_DNS", "ETH_ENS", "TON", "EVM", "BTC", "TRX", "SOL"] and not text.startswith("/"):
        status_msg = await update.message.reply_text("🔍 <i>Auditing On-Chain Ledger & Resolving Identifiers...</i>", parse_mode=ParseMode.HTML)
        try:
            data = await audit_wallet(text)
            if not context.user_data.get("audits"):
                context.user_data["audits"] = {}
            context.user_data["audits"][text] = data

            resp_text, total_pages = render_audit_page(data, page=1)
            return await status_msg.edit_text(
                text=resp_text,
                parse_mode=ParseMode.HTML,
                reply_markup=wallet_audit_keyboard(query_key=text, page=1, total_pages=total_pages),
                disable_web_page_preview=True
            )
        except Exception as e:
            return await status_msg.edit_text(f"❌ <b>Audit Notice:</b> <code>{str(e)}</code>", parse_mode=ParseMode.HTML)

    # 2. Universal Asset & Currency Conversion (e.g. '100 gram in usdt', 'usdt inr', 'btc to eth', '0.5 btc in inr')
    conv_parsed = parse_conversion_query(text)
    if conv_parsed:
        qty, f_sym, t_sym = conv_parsed
        market = await get_all_market_data()
        try:
            res = execute_conversion(qty, f_sym, t_sym, market)
            msg = format_conversion_message(res)
            return await update.message.reply_text(msg, parse_mode=ParseMode.HTML, reply_markup=group_trigger_keyboard(f_sym))
        except Exception:
            pass

    # 3. Multi-Token Matrix (e.g. 'usdt inr eth btc', 'btc eth sol', 'ton btc sol')
    multi_tokens = extract_multi_tokens(text)
    if len(multi_tokens) >= 2:
        market = await get_all_market_data()
        msg = format_multi_asset_matrix(multi_tokens, market)
        return await update.message.reply_text(msg, parse_mode=ParseMode.HTML, reply_markup=group_trigger_keyboard())

    # 3. Arithmetic Expression (e.g., 6*6, 1500/4, 25+50*2)
    calc_res = safe_calculate(text)
    if calc_res is not None:
        msg = premiumize_text(f"""{tg_emoji('calculator', '🧮')} <b>Instant Calculator</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
<blockquote><code>{text} = {calc_res}</code></blockquote>

{brand_footer()}""")
        return await update.message.reply_text(msg, parse_mode=ParseMode.HTML, reply_markup=group_trigger_keyboard())

    text_lower = text.lower()

    # 4. Simple Token Queries (e.g. 'btc', 'sol', 'gram', 'price btc')
    token_queries = {
        "gram": "GRAM", "price gram": "GRAM", "rate gram": "GRAM",
        "ton": "GRAM", "price ton": "GRAM", "rate ton": "GRAM",
        "btc": "BTC", "price btc": "BTC", "bitcoin": "BTC",
        "eth": "ETH", "price eth": "ETH", "ethereum": "ETH",
        "sol": "SOL", "price sol": "SOL", "solana": "SOL",
        "bnb": "BNB", "price bnb": "BNB",
        "usdt": "USDT", "price usdt": "USDT", "rate usdt": "USDT"
    }
    if text_lower in token_queries:
        sym = token_queries[text_lower]
        market = await get_all_market_data()
        coin = market.get(sym, market.get("GRAM"))
        p2p = market.get("P2P_USDT_INR", 95.91)

        card = generate_single_coin_card(coin, p2p)
        usd_val = coin.get("usd", 0.0)
        inr_val = usd_val * p2p
        usd_str = f"${usd_val:,.4f}" if usd_val < 1 else f"${usd_val:,.2f}"
        inr_str = format_inr_display(inr_val)

        caption = premiumize_text(f"""{tg_emoji('diamond', '💎')} <b>{coin.get('name', sym)} Spot:</b> <code>{usd_str}</code> | <b>{inr_str}</b> (<code>{coin.get('change_24h', 0):+.2f}%</code>)

{brand_footer()}""")
        return await update.message.reply_photo(photo=card, caption=caption, parse_mode=ParseMode.HTML, reply_markup=coin_card_action_keyboard(sym))
