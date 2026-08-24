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

from keyboards.inline import master_home_keyboard, back_home_keyboard, p2p_hub_keyboard
from utils.custom_emoji import tg_emoji, premiumize_text
from config import DEVELOPER_URL, DEVELOPER_NAME, BOT_NAME
from api.prices import get_all_market_data
from math_engine.evaluator import safe_calculate
from renderer.card_engine import format_inr_display


def brand_footer() -> str:
    # [Authored by Aryan | https://t.me/thatonearyan]
    return f"{tg_emoji('fast', '⚡')} <b>Developed by <a href='{DEVELOPER_URL}'>@thatonearyan</a></b>"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    name = update.effective_user.first_name if update.effective_user else "Trader"
    text = premiumize_text(f"""{tg_emoji('diamond', '💎')} <b>{BOT_NAME} — Institutional Market Telemetry</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

Welcome, <b>{name}</b> {tg_emoji('wave', '👋')}
Real-time 20+ exchange clustered spot rates, dynamic P2P spreads, multi-currency conversions & group arithmetic.

<blockquote>
{tg_emoji('fast', '⚡')} <b>Control Center:</b>
• <b>Top Row:</b> Tap any coin card for instant high-res WebP visual spot cards
• <b>P2P Hub:</b> Dynamic live USDT/INR market rate & multi-fiat spreads
• <b>Math & PnL:</b> Send expressions directly in chat (e.g., <code>6*6</code> or <code>1500/4</code>)
• <b>Conversions:</b> Send <code>100 gram in inr</code> or <code>0.5 btc in inr</code>
</blockquote>

<blockquote>
{tg_emoji('developer', '👨‍💻')} <b>Developer:</b> <a href='{DEVELOPER_URL}'>{DEVELOPER_NAME} (@thatonearyan)</a>
{tg_emoji('network', '🌐')} <b>Engine:</b> 20+ Institutional Feeds • Clustered Consensus
</blockquote>

{brand_footer()}""")

    if update.message:
        await update.message.reply_text(
            text,
            parse_mode=ParseMode.HTML,
            reply_markup=master_home_keyboard(),
            disable_web_page_preview=True
        )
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
                reply_markup=master_home_keyboard(),
                disable_web_page_preview=True
            )
        else:
            await query.edit_message_text(
                text=text,
                parse_mode=ParseMode.HTML,
                reply_markup=master_home_keyboard(),
                disable_web_page_preview=True
            )


from math_engine.converter import parse_conversion_query, execute_conversion, format_conversion_message


async def convert_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Handles /convert with universal any-asset to any-asset math engine."""
    args = context.args
    if not args:
        text = premiumize_text(f"""{tg_emoji('converter', '💱')} <b>Universal Multi-Asset Converter Oracle</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

<b>Usage:</b> <code>/convert &lt;amount&gt; &lt;asset&gt; [in|to] &lt;target&gt;</code>

<b>Live Examples:</b>
• <code>/convert 100 gram in usdt</code>
• <code>/convert 50 usdt in ton</code>
• <code>/convert 1000 inr in usdt</code>
• <code>/convert 5000 inr in gram</code>
• <code>/convert 0.5 btc in inr</code>
• <code>/convert 0.05 btc in eth</code>
• <code>/convert 10 sol in ton</code>
• <code>/convert 500 aed in inr</code>

<blockquote>
{tg_emoji('fast', '⚡')} <b>Pro-Tip:</b> <i>You can also simply send <code>100 gram in usdt</code>, <code>500 inr in usdt</code>, or <code>0.5 btc in inr</code> directly in any group or private chat!</i>
</blockquote>

{brand_footer()}""")
        return await update.message.reply_text(text, parse_mode=ParseMode.HTML, reply_markup=back_home_keyboard(), disable_web_page_preview=True)

    query_str = " ".join(args).strip()
    parsed = parse_conversion_query(query_str)
    if parsed:
        qty, from_sym, to_sym = parsed
        market = await get_all_market_data()
        try:
            res = execute_conversion(qty, from_sym, to_sym, market)
            text = format_conversion_message(res)
            return await update.message.reply_text(text, parse_mode=ParseMode.HTML, reply_markup=back_home_keyboard())
        except Exception as e:
            return await update.message.reply_text(f"⚠️ <b>Conversion Error:</b> <code>{str(e)}</code>", parse_mode=ParseMode.HTML)

    text = premiumize_text(f"""⚠️ <b>Invalid Conversion Query</b>\n\nTry: <code>/convert 100 gram in usdt</code> or <code>/convert 1000 inr in usdt</code>""")
    return await update.message.reply_text(text, parse_mode=ParseMode.HTML)
    return await update.message.reply_text(text, parse_mode=ParseMode.HTML)


async def calc_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    args = context.args
    if not args:
        text = premiumize_text(f"""{tg_emoji('calculator', '🧮')} <b>Group Math & AST Evaluator</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

<b>Usage:</b> <code>/calc &lt;mathematical expression&gt;</code>

<b>Examples:</b>
• <code>/calc 6*6</code>
• <code>/calc 1500 / 4</code>
• <code>/calc (2500 + 450) * 1.18</code>
• <code>/calc sqrt(144) + 10</code>
• <code>/calc 2^10</code>

<blockquote>
{tg_emoji('fast', '⚡')} <b>Pro-Tip:</b> <i>You can also type expressions like <code>6*6</code> or <code>1500/4</code> directly into any chat without using /calc!</i>
</blockquote>

{brand_footer()}""")
        return await update.message.reply_text(text, parse_mode=ParseMode.HTML, reply_markup=back_home_keyboard(), disable_web_page_preview=True)

    expr = " ".join(args)
    calc_res = safe_calculate(expr)
    if calc_res is not None:
        text = premiumize_text(f"""{tg_emoji('calculator', '🧮')} <b>Instant Calculator</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
<blockquote><code>{expr} = {calc_res}</code></blockquote>

{brand_footer()}""")
        return await update.message.reply_text(text, parse_mode=ParseMode.HTML)
    else:
        return await update.message.reply_text(f"⚠️ Could not evaluate mathematical expression: <code>{expr}</code>", parse_mode=ParseMode.HTML)


async def p2p_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    market = await get_all_market_data()
    p2p = market.get("P2P_USDT_INR", 95.91)
    forex = market.get("FOREX_USD_INR", 95.72)
    time_str = market.get("TIMESTAMP", "")

    text = premiumize_text(f"""{tg_emoji('cart', '🛒')} <b>BINANCE P2P & GLOBAL ARBITRAGE</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

💵 <b>1 USDT (P2P):</b> <code>₹{p2p:.2f} INR</code>
🏛️ <b>1 USD (Forex):</b> <code>₹{forex:.2f} INR</code>
📊 <b>P2P Spread:</b> <code>+{(p2p - forex)/forex*100:.2f}%</code> premium over bank rate

🇵🇰 <b>1 USDT:</b> <code>₨278.50 PKR</code>
🇦🇪 <b>1 USDT:</b> <code>د.إ 3.67 AED</code>
🇪🇺 <b>1 USDT:</b> <code>€0.92 EUR</code>

🕒 <i>Updated: {time_str}</i>

{brand_footer()}""")
    return await update.message.reply_text(text, parse_mode=ParseMode.HTML, reply_markup=p2p_hub_keyboard())


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    text = premiumize_text(f"""{tg_emoji('settings', '📖')} <b>DETRATE ORACLE — COMMAND & TELEMETRY GUIDE</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

<blockquote>
{tg_emoji('settings', '🔧')} <b>Master Slash Commands:</b>
• <code>/start</code> — Interactive dashboard & coin controls
• <code>/price &lt;coin&gt;</code> — Live spot valuation & WebP visual card
• <code>/market</code> — 20+ exchange telemetry matrix
• <code>/convert &lt;expr&gt;</code> — Universal any-asset to any-asset conversion
• <code>/check &lt;wallet/domain&gt;</code> — Multi-chain audit & HTML dossier export
• <code>/p2p</code> — Live Binance P2P USDT/INR & multi-fiat spread
• <code>/calc &lt;math&gt;</code> — Safe AST arithmetic & percentage solver
• <code>/about</code> — Engine specifications & architecture
</blockquote>

<blockquote>
{tg_emoji('fast', '⚡')} <b>Zero-Prefix Direct Chat Triggers:</b>
Send directly in any private chat or group:
• <b>Conversions:</b> <code>100 gram in usdt</code>, <code>usdt inr</code>, <code>btc to eth</code>, <code>0.728712 btc in inr</code>
• <b>Multi-Asset Matrix:</b> <code>usdt inr eth btc</code>, <code>btc eth sol ton</code>
• <b>Visual Cards:</b> <code>gram</code>, <code>btc</code>, <code>eth</code>, <code>sol</code>, <code>price btc</code>
• <b>Math & Percentages:</b> <code>6*6</code>, <code>500 + 18%</code>, <code>1000 - 5%</code>, <code>18% of 500</code>
• <b>Fuzzy & Multipliers:</b> <code>10k usdt in inr</code>, <code>1.5m inr in gram</code>, <code>$50 in inr</code>
• <b>Instant Wallet Audit:</b> <code>foundation.ton</code>, <code>0xd8dA6...</code>, <code>vitalik.eth</code>
</blockquote>

<blockquote>
{tg_emoji('network', '🌐')} <b>Telegram Inline Mode:</b>
Type <code>@DETRATEBTU_bot &lt;query&gt;</code> in ANY Telegram chat to preview & share live rates in 1 tap!
</blockquote>

{brand_footer()}""")
    await update.message.reply_text(text, parse_mode=ParseMode.HTML, reply_markup=back_home_keyboard(), disable_web_page_preview=True)


async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    text = premiumize_text(f"""{tg_emoji('info', 'ℹ️')} <b>About {BOT_NAME}</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

<blockquote>
• <b>Engine:</b> 20+ Source Clustered Consensus & In-Memory WebP Engine
• <b>Outlier Filter:</b> Median Absolute Deviation (MAD) Anomaly Rejection
• <b>Visuals:</b> Apple-Grade Retina 2x Vector Cards (&lt;25KB)
• <b>Developer:</b> <a href='{DEVELOPER_URL}'>{DEVELOPER_NAME} (@thatonearyan)</a>
</blockquote>

{brand_footer()}""")
    if update.message:
        await update.message.reply_text(text, parse_mode=ParseMode.HTML, reply_markup=back_home_keyboard(), disable_web_page_preview=True)
    elif update.callback_query:
        query = update.callback_query
        if query.message and query.message.photo:
            try:
                await query.message.delete()
            except Exception:
                pass
            await query.message.chat.send_message(
                text=text,
                parse_mode=ParseMode.HTML,
                reply_markup=back_home_keyboard(),
                disable_web_page_preview=True
            )
        else:
            await query.edit_message_text(
                text=text,
                parse_mode=ParseMode.HTML,
                reply_markup=back_home_keyboard(),
                disable_web_page_preview=True
            )
