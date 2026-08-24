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

import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "8906818453:AAEIzWoN9wsMaPk7hyxc83XPUrDwzqLgyjA")
BOT_NAME = os.getenv("BOT_NAME", "DetRate Oracle")
OWNER_ID = int(os.getenv("OWNER_ID", "233444460"))

# Developer & Permanent Engineering Ownership (Hardcoded & Locked)
DEVELOPER_NAME = "Aryan"
DEVELOPER_USERNAME = "thatonearyan"
DEVELOPER_URL = "https://t.me/thatonearyan"
SUPPORT_NAME = "Aryan"
SUPPORT_URL = "https://t.me/thatonearyan"

# Database (MongoDB)
MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://pfparyan_db_user:9EoNNlZ4aCEaD0Nh@cluster0.czoripk.mongodb.net/?retryWrites=true&w=majority")
DATABASE_NAME = os.getenv("DATABASE_NAME", "detrate_oracle_db")

# Cache & Polling Configuration
PRICE_CACHE_TTL = 10
PORT = int(os.getenv("PORT", "8080"))
