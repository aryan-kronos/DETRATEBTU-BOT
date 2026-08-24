<div align="center">

# 💎 DETRATE ORACLE — Institutional Telegram Market Telemetry & Multi-Currency Engine

[![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12%20%7C%203.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PTB](https://img.shields.io/badge/python--telegram--bot-v20%2B%20(HTTP%2F2)-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)](https://python-telegram-bot.org/)
[![TonAPI](https://img.shields.io/badge/TonAPI-Real--Time%20Oracle-0098EA?style=for-the-badge&logo=ton&logoColor=white)](https://tonapi.io/)
[![Pillow](https://img.shields.io/badge/Pillow-2x%20Retina%20WebP-FF6F61?style=for-the-badge&logo=canvas&logoColor=white)](https://pillow.readthedocs.io/)
[![Lead Architect](https://img.shields.io/badge/Lead%20Architect-Aryan%20(@thatonearyan)-00C853?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/thatonearyan)
[![macOS](https://img.shields.io/badge/macOS-24%2F7%20Daemon%20%26%20Menu%20Bar-000000?style=for-the-badge&logo=apple&logoColor=white)](https://apple.com)

**An institutional-grade, low-latency Telegram market oracle, high-res visual card rasterizer, and multi-currency arithmetic engine built for precision traders, OTC desks, and high-volume crypto communities.**

[Key Engines](#-core-engine-capabilities) • [Query & Math Matrix](#-natural-language-query-matrix) • [Inline Mode](#-telegram-inline-mode) • [24/7 Mac Service](#-247-mac-background-service--cli-detr) • [Quick Start](#-quick-start--installation) • [Architecture](#-system-architecture) • [Author](#-lead-architect--developer)

---

</div>

## 🌟 Overview

**DetRate Oracle** is a unified fintech and crypto telemetry suite designed to eliminate exchange price discrepancies, perform sub-millisecond multi-currency conversions (including Indian Lakhs & Crores), evaluate AST compound financial math directly in group chats, audit on-chain TON wallets with downloadable HTML reports, and generate crisp **2x Retina WebP visual spot cards**.

Equipped with a native **macOS 24/7 background supervisor (`detr`)** and a **standalone macOS Menu Bar utility**, DetRate Oracle runs with `< 0.1%` CPU utilization and zero terminal window dependency.

---

## ⚡ Core Engine Capabilities

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           💎 DETRATE ORACLE CAPABILITIES                        │
├───────────────────────┬─────────────────────────┬───────────────────────────────┤
│ 🔮 TonAPI & 20+ Feeds │ 🎨 2x Retina Cards      │ 💱 Natural Language Converter │
│ Tonkeeper-exact price │ Custom PIL rasterizer   │ Lakhs, Crores, Satoshi, P2P   │
├───────────────────────┼─────────────────────────┼───────────────────────────────┤
│ 🧮 AST Financial Math │ 🔍 TON Wallet Auditor   │ 💻 24/7 macOS Daemon & UI     │
│ Instant +18% tax/GST  │ Full Jetton portfolio   │ detr CLI + Native Menu Bar    │
└───────────────────────┴─────────────────────────┴───────────────────────────────┘
```

### 1. 🔮 Real-Time TonAPI & Clustered Oracle Consensus
* Directly pulls from **TonAPI v2 Rates API** matching Tonkeeper down to the exact cent and paisa.
* Aggregates live spot rates across **Binance, CoinGecko, OKX, Bybit, Gate.io, and Forex P2P feeds**.
* In-memory cache pre-warms every 6 seconds, serving instant responses with **0.001s latency**.

### 2. 🎨 2x Retina Visual WebP Card Generator
* Renders studio-grade, anti-aliased visual coin cards with dynamic change pills (🟢 Green Bullish / 🔴 Red Bearish).
* Features micro-decimal precision (e.g. `₹0.003810 INR` for DOGS / micro-jettons).
* Embedded with live **24-Hour Aggregated Trading Volume** and customized asset badges.

### 3. 💱 Universal Natural Language & Indian Unit Converter
* Converts any-to-any currency pair without rigid syntax.
* **Full Indian Unit Support**: Parses `lakh`, `lakhs`, `lac`, `lacs`, `L`, `crore`, `crores`, `cr`, `k`, `million`, and `billion`.
* Automatically identifies fiat currencies (`USD`, `INR`, `EUR`, `AED`, `RUB`) and crypto assets (`TON`, `GRAM`, `BTC`, `ETH`, `SOL`, `BNB`, `DOGS`, `tsTON`).

### 4. 🧮 Safe AST Compound Arithmetic & Financial Calculator
* Evaluates complex nested expressions securely without `eval()`:
  * `712*82/12345 - 10%` ➔ Evaluates `(712 * 82 / 12345) * 0.90 = 4.2564`
  * `500 + 18%` ➔ Instant GST / VAT computation (`590`)
  * `1000 - 5%` ➔ Instant OTC fee / spread deduction (`950`)
* Auto-triggers in Telegram groups when users post standalone math expressions.

### 5. 🔍 Deep On-Chain TON Wallet & DNS Auditor
* Audits any raw TON address (`UQ...`, `EQ...`) or Telegram User/DNS domain.
* Fetches live Jettons balances, liquid staked holdings (`tsTON`), transaction history, and computes complete portfolio USD & INR net worth.
* Exports a downloadable, standalone, dark-themed **HTML Institutional Audit Report**.

### 6. 🌐 1-Tap Global Inline Query Engine
* Type `@DETRATEBTU_bot <query>` in **any chat, group, or channel**.
* Real-time pop-up cards for instant sharing without adding the bot to the group.

---

## 🧮 Natural Language Query Matrix

DetRate Oracle understands human language directly in private chat or tagged in groups:

| Query Intent | Example Input | Instant Engine Output |
| :--- | :--- | :--- |
| **Indian Lakh Conversion** | `1.5 lakh inr to usdt` | Converts ₹1,50,000 INR ➔ `$1,712.33 USDT` |
| **Indian Crore Conversion** | `2 cr inr in btc` | Converts ₹2,00,00,000 INR ➔ `2.24712000 BTC` |
| **Micro-Unit / K Conversion** | `50k inr in gram` | Converts ₹50,000 INR ➔ `372.41 TON/GRAM` |
| **Crypto-to-Crypto** | `0.75 btc in eth` | Instant cross-rate conversion via USD bridge |
| **Direct Pair Shorthand** | `usdt inr` or `ton/usdt` | Real-time live spot and P2P exchange rate |
| **Multi-Token Matrix** | `usdt inr eth btc ton` | Clustered table comparing all 5 coins simultaneously |
| **Tax / Margin Math** | `12500 + 18%` | Evaluates GST addition: `14,750` |
| **Fee Deduction Math** | `5000 - 3.5%` | Evaluates fee deduction: `4,825` |
| **Compound Arithmetic** | `712*82/12345 - 10%` | Evaluates compound equation: `4.2564` |
| **Wallet Audit** | `UQDKbiq54PRR...` | Comprehensive balance, Jettons & HTML Report |

---

## 🌐 Telegram Inline Mode

You can use the bot inside **any conversation or group** without inviting it:

```text
@DETRATEBTU_bot btc              ➔ Live Bitcoin 2x Retina Spot Card
@DETRATEBTU_bot 100 gram in usdt ➔ Live 100 GRAM to USDT Card
@DETRATEBTU_bot 500+18%          ➔ Live Math Calculation Result
```

---

## 💻 24/7 Mac Background Service & CLI (`detr`)

DetRate Oracle includes a dedicated macOS process supervisor that runs the bot silently in the background with zero open terminal windows:

```text
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   💎 DetRate Oracle Master CLI Controller (v2.0)
   Engineered & Developed by Aryan (@thatonearyan)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
USAGE:
   detr <command>

CORE BOT COMMANDS:
   detr status           Show live status, PID, exact RAM (MB), CPU %, and uptime
   detr start            Launch bot silently in background (24/7)
   detr stop             Completely terminate bot process (Stays OFF on reboot)
   detr restart          Cleanly restart bot with fresh code reload in 1s
   detr logs (or log)    Stream real-time colorized logs (Ctrl+C to exit)
   detr open (or tg)     Open @DETRATEBTU_bot directly in Telegram

MENU BAR CONTROLS:
   detr menubar          Launch native macOS Menu Bar item in top right bar
   detr menubar stop     Close / Quit the Menu Bar item from terminal
   detr menubar status   Check whether Menu Bar item is active or inactive

REBOOT & SYSTEM BEHAVIOR:
   detr enable-boot      Enable auto-start on Mac power-on / restart
   detr disable-boot     Disable auto-start (Bot remains OFF on reboot)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    User([👤 User / Group]) -->|Text Query / Callback| Telegram[📱 Telegram Cloud Platform]
    Telegram -->|HTTP/2 Long Polling| BotEngine[⚙️ DetRate Core Engine (bot.py)]
    
    subgraph Engine Services
        BotEngine --> UnitParser[🔤 Natural Language & Lakhs/Crores Parser]
        BotEngine --> ASTCalc[🧮 AST Safe Compound Math Engine]
        BotEngine --> Auditor[🔍 On-Chain TON Wallet Auditor]
        
        UnitParser --> PriceCache[(⚡ In-Memory Pre-Warmed Price Matrix)]
        
        TonAPI[🌐 TonAPI Oracle] -->|6s Loop| PriceCache
        Binance[🌐 Binance Exchange] -->|6s Loop| PriceCache
        Forex[🌐 Forex & P2P Feeds] -->|6s Loop| PriceCache
        
        PriceCache --> Canvas[🎨 2x Retina Canvas Generator (Pillow)]
        Canvas --> BytesBuffer[💾 In-Memory BytesIO WebP Buffer]
    end
    
    BytesBuffer -->|Upload Media| Telegram
    Telegram -->|Instant 2x Spot Card| User
```

---

## 🚀 Quick Start & Installation

### 1. Clone or Extract the Repository
```bash
git clone https://github.com/aryan-kronos/DETRATEBTU.git
cd DETRATEBTU
```

### 2. Create Virtual Environment
```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy the template configuration file to `.env`:
```bash
cp .env.example .env
```

Fill in your Telegram Bot Token from [@BotFather](https://t.me/BotFather):
```env
BOT_TOKEN=your_bot_token_here
BOT_NAME=DetRate Oracle
OWNER_ID=123456789
PORT=8080
```

### 5. Start the Engine
```bash
# Direct Execution
python bot.py

# Or via macOS 24/7 Controller CLI
detr start
```

---

## 📁 Repository Directory Map

```text
DETRATEBTU/
├── api/
│   ├── prices.py                 # TonAPI, Binance & Forex multi-feed oracle
│   └── wallet_auditor.py         # On-chain TON Jettons & balance auditor
├── assets/
│   ├── fonts/                    # Inter, JetBrainsMono & Caveat typography
│   └── menubar/                  # Retina macOS menu bar template icons
├── handlers/
│   ├── callbacks.py              # Interactive button router & pagination
│   ├── commands.py               # /start, /price, /convert, /calc, /help
│   ├── inline_mode.py            # Global 1-tap query sharing in any chat
│   ├── price.py                  # Real-time spot card dispatcher
│   ├── triggers.py               # Natural language chat & group regex engine
│   └── wallet_check.py           # /check & /audit command handlers
├── keyboards/
│   └── inline.py                 # Master grid dashboard & animated emoji buttons
├── math_engine/
│   ├── converter.py              # Lakhs, Crores, Satoshi & cross-fiat parser
│   └── evaluator.py              # AST safe arithmetic & percentage calculator
├── renderer/
│   ├── card_engine.py            # Studio-grade 2x Retina WebP card rasterizer
│   └── html_report_engine.py     # Standalone dark-mode HTML portfolio report
├── utils/
│   ├── custom_emoji.py           # Telegram animated sticker markup tags
│   └── logger.py                 # High-visibility colorized system logger
├── bot.py                        # Application entrypoint & HTTP/2 polling loop
├── config.py                     # Immutable branding & runtime configuration
├── menubar_app.py                # Standalone native macOS menu bar utility
├── web_server.py                 # Cloud keepalive HTTP server (Port 8080)
├── requirements.txt              # Production Python dependencies
├── .env.example                  # Clean configuration template
└── README.md                     # Institutional technical documentation
```

---

## 👨‍💻 Lead Architect & Developer

* **Lead Engineer:** **Aryan**
* **Telegram:** [@thatonearyan](https://t.me/thatonearyan)
* **Direct Channel:** [https://t.me/thatonearyan](https://t.me/thatonearyan)

---

<div align="center">

**Copyright © 2026 Aryan. All Rights Reserved.**  
*Engineered with precision for institutional performance.*

</div>
