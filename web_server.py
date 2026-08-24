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
from aiohttp import web
from config import PORT, BOT_NAME
from utils.logger import logger


async def health_check(request):
    # [Authored by Aryan | https://t.me/thatonearyan]
    return web.Response(text=f"{BOT_NAME} 24/7 Engine Active - Sub-Second Telemetry Operational")


async def start_web_server():
    # [Authored by Aryan | https://t.me/thatonearyan]
    try:
        app = web.Application()
        app.router.add_get("/", health_check)
        runner = web.AppRunner(app)
        await runner.setup()
        site = web.TCPSite(runner, "0.0.0.0", PORT)
        await site.start()
        logger.info(f"Port {PORT} Keepalive Web Server Started")
    except OSError as e:
        logger.warning(f"Keepalive web server port {PORT} busy ({e}), continuing bot polling without standalone web server.")
    except Exception as e:
        logger.warning(f"Keepalive web server notice: {e}")
