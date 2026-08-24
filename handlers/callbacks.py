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

import asyncio
import io
from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from handlers.commands import start, about_command
from handlers.price import price_command, market_command
from api.prices import get_all_market_data
from api.wallet_auditor import audit_wallet
from renderer.html_report_engine import generate_wallet_audit_html
from handlers.wallet_check import render_audit_page
from keyboards.inline import (
    master_home_keyboard,
    back_home_keyboard,
    presets_keyboard,
    p2p_hub_keyboard,
    coin_card_action_keyboard,
    how_to_use_keyboard,
    how_to_use_detail_keyboard,
    wallet_audit_keyboard,
    wallet_menu_keyboard
)
from renderer.card_engine import format_inr_display
from utils.custom_emoji import tg_emoji, premiumize_text
from utils.logger import logger
from config import DEVELOPER_URL


def brand_footer() -> str:
    # [Authored by Aryan | https://t.me/thatonearyan]
    return f"{tg_emoji('fast', '⚡')} <b>Developed by <a href='{DEVELOPER_URL}'>@thatonearyan</a></b>"


MULTIPLIER_MAP = {
    "10": 10.0,
    "100": 100.0,
    "1000": 1000.0,
    "10000": 10000.0,
    "005": 0.05,
    "01": 0.10,
    "1": 1.0,
    "5": 5.0,
    "25": 25.0
}


async def edit_or_replace_message(query, text: str, reply_markup=None):
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Safely replaces text or deletes photo message to send updated text view."""
    if query.message and query.message.photo:
        try:
            asyncio.create_task(query.message.delete())
        except Exception:
            pass
        return await query.message.chat.send_message(
            text=text,
            parse_mode=ParseMode.HTML,
            reply_markup=reply_markup,
            disable_web_page_preview=True
        )
    else:
        try:
            return await query.edit_message_text(
                text=text,
                parse_mode=ParseMode.HTML,
                reply_markup=reply_markup,
                disable_web_page_preview=True
            )
        except Exception:
            return await query.message.chat.send_message(
                text=text,
                parse_mode=ParseMode.HTML,
                reply_markup=reply_markup,
                disable_web_page_preview=True
            )


async def callback_router(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # [Authored by Aryan | https://t.me/thatonearyan]
    query = update.callback_query
    if not query:
        return

    data = query.data
    user_name = query.from_user.first_name if query.from_user else "User"
    logger.info(f"🔘 Button Click: User '{user_name}' ({query.from_user.id if query.from_user else 'N/A'}) -> [callback_data='{data}']")
    try:
        asyncio.create_task(query.answer())
    except Exception:
        pass

    # 1. Dashboard Home
    if data == "home":
        return await start(update, context)

    # 2. Market Matrix
    elif data == "market":
        return await market_command(update, context)

    # 3. Specific Coin Cards
    elif data.startswith("price_"):
        sym = data.split("_")[1]
        context.args = [sym]
        return await price_command(update, context)

    # 4. Wallet Guide / Check Menu from Bottom Dashboard
    elif data == "wallet_guide":
        text = premiumize_text(f"""{tg_emoji('search', '🔍')} <b>UNIVERSAL ON-CHAIN WALLET AUDITOR</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
Audit real balances, tokens, net worth, and AML health across any blockchain with 1 tap:

<blockquote expandable>
<b>Supported Identifiers & Live Examples:</b>
• <b>TON DNS Domain:</b> <code>/check foundation.ton</code>
• <b>TON Raw Address:</b> <code>/check EQCD39VS5jcptHL8vMjEXrzGaRcCVYto7HUn4bpAOg8xqB2N</code>
• <b>Ethereum / EVM:</b> <code>/check 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045</code>
• <b>ENS Domain:</b> <code>/check vitalik.eth</code>
• <b>Bitcoin (BTC):</b> <code>/check 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa</code>
• <b>Solana & Tron:</b> <code>/check vines1vzrYbzLMRdu58ou5XTby4qAqVRLmqo36NKPTg</code>
</blockquote>

<blockquote expandable>
<b>What You Get:</b>
1. <b>Adaptive Multi-Page In-Telegram Dossier</b> (100% Real Net Worth, Tokens, Tx Velocity, Security Score).
2. <b>Exportable Offline HTML Report File</b> (Standalone, Apple-clean Swiss UI, Print-to-PDF ready).
</blockquote>

<i>Tap any live sample below to test:</i>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=wallet_menu_keyboard())

    # 5. Instant 1-Tap Sample Audits (wa_sample:<query_key>)
    elif data.startswith("wa_sample:"):
        query_key = data.split(":", 1)[1]
        try:
            audit_data = await audit_wallet(query_key)
            if not context.user_data.get("audits"):
                context.user_data["audits"] = {}
            context.user_data["audits"][query_key] = audit_data

            text, total_pages = render_audit_page(audit_data, page=1)
            return await edit_or_replace_message(
                query,
                text=text,
                reply_markup=wallet_audit_keyboard(query_key=query_key, page=1, total_pages=total_pages)
            )
        except Exception as e:
            err_msg = premiumize_text(f"""⚠️ <b>Audit Notice:</b>\n<code>{str(e)}</code>\n\n{brand_footer()}""")
            return await edit_or_replace_message(query, text=err_msg, reply_markup=wallet_menu_keyboard())

    # 6. Wallet Audit Pagination (wa_p:<query_key>:<page>)
    elif data.startswith("wa_p:"):
        parts = data.split(":")
        query_key = parts[1]
        page = int(parts[2])

        audits = context.user_data.get("audits", {}) if context.user_data else {}
        audit_data = audits.get(query_key)
        if not audit_data:
            audit_data = await audit_wallet(query_key)
            if not context.user_data.get("audits"):
                context.user_data["audits"] = {}
            context.user_data["audits"][query_key] = audit_data

        text, total_pages = render_audit_page(audit_data, page=page)
        return await edit_or_replace_message(
            query,
            text=text,
            reply_markup=wallet_audit_keyboard(query_key=query_key, page=page, total_pages=total_pages)
        )

    # 7. Wallet Audit HTML Export (wa_exp:<query_key>)
    elif data.startswith("wa_exp:"):
        query_key = data.split(":", 1)[1]
        audits = context.user_data.get("audits", {}) if context.user_data else {}
        audit_data = audits.get(query_key)
        if not audit_data:
            audit_data = await audit_wallet(query_key)
            if not context.user_data.get("audits"):
                context.user_data["audits"] = {}
            context.user_data["audits"][query_key] = audit_data

        html_bio = generate_wallet_audit_html(audit_data)
        safe_name = query_key.replace(".", "_").replace(":", "_")[:24]
        filename = f"DetRate_Audit_{safe_name}.html"

        caption = premiumize_text(f"""{tg_emoji('star', '💎')} <b>DETRATE ORACLE • OFFICIAL ON-CHAIN AUDIT REPORT</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
📄 <b>Report Type:</b> Standalone HTML Forensic Dossier
🌐 <b>Network:</b> {audit_data.get('chain')}
💰 <b>Net Worth:</b> ${audit_data.get('total_usd',0):,.2f} USD ({format_inr_display(audit_data.get('total_inr',0))})

<blockquote>
💡 <i>Open this file in Safari, Chrome, or any browser. 100% offline-ready and Print-to-PDF ready!</i>
</blockquote>

{brand_footer()}""")

        html_stream = io.BytesIO(html_bio.getvalue())
        html_stream.name = filename

        return await query.message.reply_document(
            document=html_stream,
            filename=filename,
            caption=caption,
            parse_mode=ParseMode.HTML
        )

    # 8. HOW TO USE (Quick Overview)
    elif data == "how_to_use":
        text = premiumize_text(f"""{tg_emoji('settings', '📖')} <b>HOW TO USE DETRATE ORACLE</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
<i>Interactive Master User Guide. Tap any section below:</i>

<blockquote expandable>
<b>1. Universal Any-to-Any Conversions & Direct Pairs:</b>
• Type any conversion directly in chat:
  - <code>100 gram in usdt</code> ➔ Converts GRAM to Tether + INR valuation.
  - <code>usdt inr</code> ➔ 1 USDT live rate.
  - <code>btc to eth</code> ➔ Direct cross-crypto ratio.
  - <code>0.728712 btc in inr</code> ➔ Exact fiat valuation.
  - <code>500 inr in gram</code> ➔ Buyable tokens for Rupees.
  - <code>10k usdt in inr</code> or <code>1.5m inr in gram</code> (with multiplier support).
</blockquote>

<blockquote expandable>
<b>2. Instant Multi-Asset Matrix (Clustered View):</b>
• Send multiple token symbols in a single message:
  - <code>usdt inr eth btc</code>
  - <code>btc eth sol ton</code>
• Returns a real-time multi-token price matrix in &lt;0.05s!
</blockquote>

<blockquote expandable>
<b>3. Group Math, Percentages & PnL Engine:</b>
• Send math formulas directly in chat:
  - <code>6*6</code> or <code>1500 / 4</code>
  - <b>GST / Tax:</b> <code>500 + 18%</code> ➔ <b>590</b>
  - <b>Discount / Fees:</b> <code>1000 - 5%</code> ➔ <b>950</b>
  - <b>Of-Percent:</b> <code>18% of 500</code> ➔ <b>90</b>
  - <b>Trade PnL:</b> <code>(152 - 140) * 500</code> ➔ <b>6000</b>
</blockquote>

<blockquote expandable>
<b>4. Universal On-Chain Wallet Auditor & HTML Dossier:</b>
• Type <code>/check &lt;address/domain&gt;</code> or send directly:
  - <code>foundation.ton</code>, <code>0xd8dA6...</code>, <code>vitalik.eth</code>
• Multi-page on-chain dossier + 1-tap downloadable standalone HTML dossier!
</blockquote>

<blockquote expandable>
<b>5. Telegram Inline Mode (Share Anywhere):</b>
• Type <code>@DETRATEBTU_bot &lt;query&gt;</code> in ANY private chat or group across Telegram to share instant live cards and rates!
</blockquote>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=how_to_use_keyboard())

    # 9. DETAILED MANUAL — PAGE 1
    elif data in ["how_detail_page_1", "how_to_use_detail"]:
        text = premiumize_text(f"""{tg_emoji('settings', '📖')} <b>DETRATE ORACLE — IN-DEPTH MANUAL (PAGE 1/3)</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
<i>Tap any section below to expand:</i>

<blockquote expandable>
<b>1. 20+ Feed Ingestion & MAD Anomaly Rejection:</b>
• Polling 20+ institutional feeds concurrently across Binance, Coinbase, CoinGecko, MEXC, Bitget, Gate.io, Kraken, STON.fi DEX, and Central Bank Forex APIs.
• Outlier quarantine using Median Absolute Deviation (MAD):
  <code>Tolerance = max(2.5 * MAD, 0.005 * Median)</code>
• Pairwise closeness consensus selects the true institutional spot price.
</blockquote>

<blockquote expandable>
<b>2. Universal Multi-Asset & Multi-Token Triggers:</b>
• <b>Direct Pairs:</b> <code>usdt inr</code>, <code>btc to eth</code>, <code>ton in usdt</code>
• <b>Exact Amount:</b> <code>100 gram in usdt</code>, <code>0.5 btc in inr</code>
• <b>Multi-Coin Matrix:</b> <code>usdt inr eth btc</code>, <code>btc eth sol ton</code>
• <b>Multipliers & Symbols:</b> <code>10k usdt in inr</code>, <code>$50 in inr</code>, <code>₹5000 in usdt</code>
</blockquote>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=how_to_use_detail_keyboard(1))

    # 10. DETAILED MANUAL — PAGE 2
    elif data == "how_detail_page_2":
        text = premiumize_text(f"""{tg_emoji('settings', '📖')} <b>DETRATE ORACLE — IN-DEPTH MANUAL (PAGE 2/3)</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
<i>Tap any section below to expand:</i>

<blockquote expandable>
<b>3. Dual USDT P2P Spread vs Bank Forex:</b>
• <b>USD Forex:</b> Central bank rate (~₹95.72 / USD).
• <b>USDT P2P:</b> Real-time OTC market benchmark (~₹95.91 / USDT).
• <b>Formula:</b> <code>Spread % = ((P2P - Forex) / Forex) * 100</code>.
• Transparently factors Indian TDS, banking limits, and local crypto demand.
</blockquote>

<blockquote expandable>
<b>4. Advanced Math, Percentages & PnL Solver:</b>
• <b>GST / Tax:</b> <code>500 + 18%</code> ➔ <b>590</b>
• <b>Fee Deduction:</b> <code>1000 - 5%</code> ➔ <b>950</b>
• <b>PnL Calculation:</b> <code>(152 - 140) * 500</code> ➔ <b>6000</b>
• <b>Compound Yield:</b> <code>10000 * (1.05 ^ 12)</code> ➔ <b>17958.56</b>
</blockquote>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=how_to_use_detail_keyboard(2))

    # 11. DETAILED MANUAL — PAGE 3
    elif data == "how_detail_page_3":
        text = premiumize_text(f"""{tg_emoji('settings', '📖')} <b>DETRATE ORACLE — IN-DEPTH MANUAL (PAGE 3/3)</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
<i>Tap any section below to expand:</i>

<blockquote expandable>
<b>5. Universal On-Chain Wallet Intelligence & HTML Dossiers:</b>
• Audits TON DNS handles (<code>foundation.ton</code>), ENS (<code>vitalik.eth</code>), or raw addresses across TON, EVM, BTC, SOL, and TRX.
• 1-Click Standalone HTML report export generated in-memory in &lt;0.05s!
</blockquote>

<blockquote expandable>
<b>6. Telegram Inline Mode Anywhere:</b>
• Type <code>@DETRATEBTU_bot</code> in any chat to instantly share prices, conversions, and math cards directly!
</blockquote>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=how_to_use_detail_keyboard(3))

    # 12. P2P & USDT Hub Main
    elif data == "p2p_hub":
        market = await get_all_market_data()
        p2p = market.get("P2P_USDT_INR", 95.91)
        forex = market.get("FOREX_USD_INR", 95.72)
        text = premiumize_text(f"""{tg_emoji('cart', '🛒')} <b>GLOBAL P2P & OTC ARBITRAGE ORACLE</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

💵 <b>1 USDT (P2P):</b> <code>₹{p2p:.2f} INR</code>
🏛️ <b>1 USD (Forex):</b> <code>₹{forex:.2f} INR</code>
📊 <b>P2P Spread:</b> <code>+{(p2p - forex)/forex*100:.2f}%</code> premium over bank rate

🇵🇰 <b>1 USDT:</b> <code>₨278.50 PKR</code>
🇦🇪 <b>1 USDT:</b> <code>د.إ 3.67 AED</code>
🇪🇺 <b>1 USDT:</b> <code>€0.92 EUR</code>

<blockquote>
💡 <i>Dual valuations (USD Forex vs USDT P2P) ensure full transparency for your trades!</i>
</blockquote>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=p2p_hub_keyboard())

    # 13. P2P Sub-Buttons
    elif data == "p2p_inr":
        market = await get_all_market_data()
        p2p = market.get("P2P_USDT_INR", 95.91)
        forex = market.get("FOREX_USD_INR", 95.72)
        text = premiumize_text(f"""🇮🇳 <b>USDT / INR Live Arbitrage</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
💵 <b>Live USDT P2P Rate:</b> <code>₹{p2p:.2f} INR</code>
🏛️ <b>Official USD Forex:</b> <code>₹{forex:.2f} INR</code>
📊 <b>Market Spread:</b> <code>+{(p2p - forex)/forex*100:.2f}%</code>

<i>Tap below for quick conversions:</i>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=p2p_hub_keyboard())

    elif data == "p2p_usd_forex":
        market = await get_all_market_data()
        forex = market.get("FOREX_USD_INR", 95.72)
        text = premiumize_text(f"""🏛️ <b>USD / INR Official Forex Rate</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
💵 <b>1 USD:</b> <code>₹{forex:.2f} INR</code>
<i>Consensus across 4 independent Central Bank & Forex feeds.</i>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=p2p_hub_keyboard())

    elif data == "p2p_aed":
        market = await get_all_market_data()
        p2p = market.get("P2P_USDT_INR", 95.91)
        text = premiumize_text(f"""🇦🇪 <b>USDT / AED Rate & Conversion</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
💵 <b>1 USDT:</b> <code>د.إ 3.67 AED</code>
🇮🇳 <b>Equivalent INR:</b> <code>₹{p2p:.2f} INR</code>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=p2p_hub_keyboard())

    elif data == "p2p_pkr":
        text = premiumize_text(f"""🇵🇰 <b>USDT / PKR Rate & Conversion</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
💵 <b>1 USDT:</b> <code>₨278.50 PKR</code>
💵 <b>100 USDT:</b> <code>₨27,850 PKR</code>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=p2p_hub_keyboard())

    elif data == "quick_usdt_100":
        market = await get_all_market_data()
        p2p = market.get("P2P_USDT_INR", 95.91)
        text = premiumize_text(f"""💵 <b>100 USDT Conversion:</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
🇮🇳 <b>Total Value:</b> <code>₹{100 * p2p:,.2f} INR</code> (at ₹{p2p:.2f}/USDT)

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=p2p_hub_keyboard())

    elif data == "quick_inr_10000":
        market = await get_all_market_data()
        p2p = market.get("P2P_USDT_INR", 95.91)
        usdt_val = 10000.0 / p2p
        text = premiumize_text(f"""🇮🇳 <b>₹10,000 INR Conversion:</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
💵 <b>Total USDT:</b> <code>{usdt_val:.2f} USDT</code> (at ₹{p2p:.2f}/USDT)

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=p2p_hub_keyboard())

    # 14. Multipliers
    elif data.startswith("mult_"):
        parts = data.split("_")
        sym = parts[1]
        raw_key = parts[2]
        qty = MULTIPLIER_MAP.get(raw_key, float(raw_key) if raw_key.replace('.', '', 1).isdigit() else 1.0)

        market = await get_all_market_data()
        coin = market.get(sym, market.get("GRAM"))
        p2p = market.get("P2P_USDT_INR", 95.91)

        usd_val = coin.get("usd", 0.0)
        tot_usd = qty * usd_val
        tot_inr = qty * (usd_val * p2p)

        usd_str = f"${tot_usd:,.4f}" if tot_usd < 1 else f"${tot_usd:,.2f}"
        inr_str = format_inr_display(tot_inr)

        text = premiumize_text(f"""💎 <b>{qty:g} {sym} Live Portfolio Valuation:</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
💵 <b>USD Total:</b> <code>{usd_str}</code>
🇮🇳 <b>INR Total:</b> <code>{inr_str}</code> (at ₹{p2p:.2f} / USDT)
<i>Spot: 1 {sym} = ${usd_val:,.4f} | ₹{usd_val*p2p:,.2f} INR</i>

{brand_footer()}""")
        return await edit_or_replace_message(query, text=text, reply_markup=coin_card_action_keyboard(sym))

    # 15. Fiat Matrix
    elif data == "fiat_matrix":
        market = await get_all_market_data()
        p2p = market.get("P2P_USDT_INR", 95.91)
        forex = market.get("FOREX_USD_INR", 95.72)
        gram = market.get("GRAM", {})

        g_usd = gram.get("usd", 1.60)
        g_inr = g_usd * p2p
        g_aed = g_usd * 3.6725
        g_pkr = g_usd * 278.50
        g_eur = g_usd * 0.92

        text = premiumize_text(f"""{tg_emoji('globe', '🌐')} <b>MULTI-FIAT VALUATION MATRIX</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

💎 <b>GRAM Token Benchmarks:</b>
• <b>USD:</b> <code>${g_usd:,.4f}</code>
• <b>INR (P2P):</b> <code>{format_inr_display(g_inr)}</code>
• <b>AED:</b> <code>د.إ {g_aed:,.4f}</code>
• <b>PKR:</b> <code>₨ {g_pkr:,.2f}</code>
• <b>EUR:</b> <code>€ {g_eur:,.4f}</code>

━━━━━━━━━━━━━━━━━━━━━━━━━━
🏛️ <b>Exchange Benchmarks:</b>
• <b>USD/INR (Forex):</b> <code>₹{forex:.2f}</code>
• <b>USDT/INR (P2P):</b> <code>₹{p2p:.2f}</code>
• <b>USDT/AED:</b> <code>د.إ 3.67</code>
• <b>USDT/PKR:</b> <code>₨ 278.50</code>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=back_home_keyboard())

    # 16. Calc Guide
    elif data == "calc_guide":
        text = premiumize_text(f"""{tg_emoji('math', '🧮')} <b>HIGH-SPEED AST MATH & PnL ENGINE</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
Send any arithmetic expression directly in private or group chat:

<blockquote expandable>
<b>Live Examples:</b>
• <code>6*6</code> ➔ <code>36</code>
• <code>1500 / 4</code> ➔ <code>375</code>
• <code>(2500 + 450) * 1.18</code> ➔ <code>3481</code>
• <code>100 * (152 - 140)</code> ➔ <code>1200</code> (PnL)
• <code>50000 * 0.99</code> ➔ <code>49500</code> (TDS)
• <code>sqrt(144) + 10</code> ➔ <code>22</code>
• <code>2^10</code> ➔ <code>1024</code>
</blockquote>

<i>Zero delay • 100% Secure AST evaluation</i>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=back_home_keyboard())

    # 17. PnL Calculator
    elif data == "pnl_calculator":
        market = await get_all_market_data()
        p2p = market.get("P2P_USDT_INR", 95.91)
        gram = market.get("GRAM", {})
        cur_usd = gram.get("usd", 1.60)
        cur_inr = cur_usd * p2p

        text = premiumize_text(f"""{tg_emoji('diamond', '📈')} <b>PnL & TRADE CALCULATOR</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

<b>Formulas to send directly in chat:</b>

• <b>Spot Profit:</b>
  <code>(SellPrice - BuyPrice) * Quantity</code>
  <i>e.g. <code>(160 - 145) * 1000</code> ➔ <b>₹15,000 Profit</b></i>

• <b>Return on Investment (%):</b>
  <code>((SellPrice - BuyPrice) / BuyPrice) * 100</code>
  <i>e.g. <code>((160 - 145) / 145) * 100</code> ➔ <b>+10.34% ROI</b></i>

• <b>Target Price for 25% Gain:</b>
  <code>BuyPrice * 1.25</code>
  <i>e.g. <code>{cur_inr:.2f} * 1.25</code> ➔ <b>₹{cur_inr*1.25:.2f} INR</b></i>

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=back_home_keyboard())

    # 18. Quick Presets
    elif data == "presets":
        text = premiumize_text(f"""{tg_emoji('fast', '⚡')} <b>INSTANT ASSET PRESETS</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━
Tap any one-touch quantity below for instant portfolio pricing:

{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=presets_keyboard())

    # 19. Top Movers
    elif data == "top_movers":
        market = await get_all_market_data()
        coins = ["BTC", "ETH", "SOL", "BNB", "GRAM", "DOGS", "HMSTR"]
        movers = []
        for sym in coins:
            c = market.get(sym, {})
            if c:
                movers.append((sym, c.get("change_24h", 0.0), c.get("usd", 0.0), c.get("inr", 0.0)))

        movers.sort(key=lambda x: abs(x[1]), reverse=True)

        lines = []
        for sym, chg, usd, inr in movers:
            sign = "+" if chg >= 0 else ""
            icon = "🟢" if chg >= 0 else "🔴"
            lines.append(f"{icon} <b>{sym}:</b> <code>{sign}{chg:.2f}%</code> (${usd:,.2f} | {format_inr_display(inr)})")

        text = premiumize_text(f"""{tg_emoji('fire', '🔥')} <b>TOP 24H MARKET MOVERS</b>
━━━━━━━━━━━━━━━━━━━━━━━━━━

""" + "\n".join(lines) + f"""

━━━━━━━━━━━━━━━━━━━━━━━━━━
{brand_footer()}""")
        return await edit_or_replace_message(query, text, reply_markup=back_home_keyboard())

    # 20. About / Engine Specs
    elif data == "about":
        return await about_command(update, context)

    # Fallback
    else:
        return await start(update, context)
