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
import os
import sys
from telegram import BotCommand
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    InlineQueryHandler,
    MessageHandler,
    filters
)

from config import BOT_TOKEN, BOT_NAME
from utils.logger import logger
from handlers.commands import start, help_command, about_command, convert_command, calc_command, p2p_command
from handlers.price import price_command, market_command
from handlers.wallet_check import check_command
from handlers.callbacks import callback_router
from handlers.triggers import smart_chat_trigger
from handlers.inline_mode import inline_query_handler
from web_server import start_web_server
from api.prices import price_background_loop


async def post_init(application):
    # [Authored by Aryan | https://t.me/thatonearyan]
    await start_web_server()
    # Start high-speed background market price pre-warming daemon
    asyncio.create_task(price_background_loop())
    
    # Set Autocomplete Menu Commands
    try:
        commands = [
            BotCommand("start", "Launch Master Terminal Dashboard"),
            BotCommand("check", "Audit Wallet / TON DNS & Export HTML"),
            BotCommand("price", "Generate Retina 2x Coin Spot Card"),
            BotCommand("market", "Institutional 20+ Feed Matrix"),
            BotCommand("convert", "Live Forex & P2P Fiat Converter"),
            BotCommand("p2p", "Global P2P & OTC Arbitrage Hub"),
            BotCommand("calc", "High-Speed Arithmetic & AST Solver"),
            BotCommand("about", "DetRate Oracle Engine Architecture"),
            BotCommand("help", "Quick Reference Manual")
        ]
        await application.bot.set_my_commands(commands)
        logger.info("Registered Telegram Autocomplete Bot Commands successfully.")
    except Exception as e:
        logger.warning(f"Could not set bot commands: {e}")

    logger.info(f"{BOT_NAME} is LIVE & Listening for updates...")


def main():
    # [Authored by Aryan | https://t.me/thatonearyan]
    logger.info(f"Starting {BOT_NAME}...")

    # Build High-Performance PTB Application
    app = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .concurrent_updates(True)
        .connection_pool_size(20)
        .pool_timeout(30.0)
        .post_init(post_init)
        .build()
    )

    # Register Core Commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("check", check_command))
    app.add_handler(CommandHandler("wallet", check_command))
    app.add_handler(CommandHandler("audit", check_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("price", price_command))
    app.add_handler(CommandHandler("rate", price_command))
    app.add_handler(CommandHandler("market", market_command))
    app.add_handler(CommandHandler("convert", convert_command))
    app.add_handler(CommandHandler("calc", calc_command))
    app.add_handler(CommandHandler("p2p", p2p_command))
    app.add_handler(CommandHandler("about", about_command))

    # Interactive Callbacks Router
    app.add_handler(CallbackQueryHandler(callback_router))

    # Inline Mode Query Handler (1-Tap Share in Any Chat)
    app.add_handler(InlineQueryHandler(inline_query_handler))

    # Smart Group & Arithmetic Handler
    app.add_handler(
        MessageHandler(
            filters.TEXT & (~filters.COMMAND),
            smart_chat_trigger
        ),
        group=1
    )

    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
