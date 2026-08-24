from __future__ import annotations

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

import functools
import re

MESSAGE_EMOJI_IDS: dict[str, str] = {
    # Star Cryptos & Badges
    '💎': "5408854995359524419", # Diamond / GRAM
    '🪙': "5039789890133296083", # Bitcoin Gold Coin
    '🔷': "6028477497518068483", # Ethereum Blue Diamond
    '☀️': "5409029744693897259", # Solana Sun
    '🟡': "5915735340437474837", # BNB Yellow Circle
    '🐕': "5438571934210082705", # DOGS Star
    '🐹': "5451827186833051828", # HMSTR Badge
    '👑': "5816539591812845173", # Crown (Aryan)
    
    # Financial & Commerce
    '💰': "5039789890133296083",
    '💳': "5445353829304387411",
    '💵': "5039789890133296083",
    '💸': "5039789890133296083",
    '🛒': "6296218646284863141",
    '💱': "5224450179368767019",
    '🧮': "5863945989127148135",
    '🏛️': "5445353829304387411",
    '🏛': "5445353829304387411",
    
    # Flags & Regions
    '🇮🇳': "5224450179368767019",
    '🇵🇰': "5224450179368767019",
    '🇦🇪': "5224450179368767019",
    '🇪🇺': "5224450179368767019",

    # Actions & Navigation
    '🚀': "5389057356493511934",
    '⚡': "5258203794772085854",
    '✨': "6028477497518068483",
    '🔥': "6129792056589031358",
    '⭐': "6028477497518068483",
    '🎯': "5310278924616356636",
    '🏠': "5474534700401833481",
    '🔙': "5409284148491726576",
    '➕': "5451827186833051828",
    '➖': "6129486856212979482",
    '🔄': "5030872266716480568",
    '🔍': "5258011929993026890",
    '🔎': "5258011929993026890",
    '📄': "5213092056750122243",
    '📑': "5213092056750122243",
    '🏷️': "5213092056750122243",
    '🏷': "5213092056750122243",
    '💡': "5258203794772085854",
    '📦': "5213092056750122243",
    
    # Communication, Alerts & Charts
    '📊': "6057406808086023473",
    '📈': "6057406808086023473",
    '📉': "6057406808086023473",
    '🔔': "5399967660052081305",
    '📢': "5399967660052081305",
    '💬': "6129939837823753679",
    '📖': "5211146604068757567",
    'ℹ️': "5211146604068757567",
    'ℹ': "5211146604068757567",
    '⚙️': "5863945989127148135",
    '⚙': "5863945989127148135",
    '👋': "5413694143601842851",
    '👨‍💻': "5269617636001460986",
    '🌐': "5224450179368767019",
    '📡': "5224450179368767019",
    '🛡️': "5980930633298350051",
    '🛡': "5980930633298350051",
    
    # Status & Indicators
    '🟢': "5913241115489734452",
    '🔴': "5040034664614462519",
    '✅': "5980930633298350051",
    '❌': "5974083768233760323",
    '⚠️': "5420323339723881652",
    '⚠': "5408943604829794451",
    '🕒': "5305251768475592088"
}

# Compatibility Export
CUSTOM_EMOJI_IDS = MESSAGE_EMOJI_IDS

_SORTED_EMOJIS = sorted(MESSAGE_EMOJI_IDS.keys(), key=len, reverse=True)
_EMOJI_REGEX = re.compile('(' + '|'.join(re.escape(k) for k in _SORTED_EMOJIS) + ')')


@functools.lru_cache(maxsize=1024)
def premiumize_text(text: str) -> str:
    # [Authored by Aryan | https://t.me/thatonearyan]
    """
    Transforms ALL standard emojis in text into verified Telegram animated custom emojis (<tg-emoji>).
    Preserves existing <tg-emoji> and <blockquote> tags.
    """
    if not text:
        return text

    segments = []
    last_idx = 0
    tg_tag_pattern = re.compile(r'<tg-emoji\s+emoji-id="[^"]+">.*?</tg-emoji>', re.DOTALL)

    for match in tg_tag_pattern.finditer(text):
        pre_text = text[last_idx:match.start()]
        if pre_text:
            def repl(m):
                # [Authored by Aryan | https://t.me/thatonearyan]
                ch = m.group(0)
                eid = MESSAGE_EMOJI_IDS.get(ch)
                if eid:
                    return f'<tg-emoji emoji-id="{eid}">{ch}</tg-emoji>'
                return ch
            segments.append(_EMOJI_REGEX.sub(repl, pre_text))
        
        segments.append(match.group(0))
        last_idx = match.end()

    tail = text[last_idx:]
    if tail:
        def repl(m):
            # [Authored by Aryan | https://t.me/thatonearyan]
            ch = m.group(0)
            eid = MESSAGE_EMOJI_IDS.get(ch)
            if eid:
                return f'<tg-emoji emoji-id="{eid}">{ch}</tg-emoji>'
            return ch
        segments.append(_EMOJI_REGEX.sub(repl, tail))

    return "".join(segments)


@functools.lru_cache(maxsize=256)
def tg_emoji(name: str, fallback: str = "") -> str:
    # [Authored by Aryan | https://t.me/thatonearyan]
    name_map = {
        "diamond": "💎",
        "star": "💎",
        "btc": "🪙",
        "eth": "🔷",
        "sol": "☀️",
        "bnb": "🟡",
        "chart": "📊",
        "market": "📊",
        "p2p": "🛒",
        "cart": "🛒",
        "fiat": "💱",
        "math": "🧮",
        "calculator": "🧮",
        "money": "💵",
        "crown": "👑",
        "fast": "⚡",
        "fire": "🔥",
        "guide": "📖",
        "info": "ℹ️",
        "settings": "⚙️",
        "refresh": "🔄",
        "home": "🏠",
        "back": "🔙",
        "wave": "👋",
        "developer": "👨‍💻",
        "search": "🔍",
        "file": "📄",
        "document": "📄",
        "shield": "🛡️",
        "globe": "🌐"
    }
    char = name_map.get(name, fallback if fallback else "💎")
    eid = MESSAGE_EMOJI_IDS.get(char, "5408854995359524419")
    fb = fallback if fallback else char
    return f'<tg-emoji emoji-id="{eid}">{fb}</tg-emoji>'
