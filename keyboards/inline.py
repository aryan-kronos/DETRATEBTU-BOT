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

from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from config import DEVELOPER_URL

# Verified 100% Active Animated Sticker IDs from Telegram Ecosystem
EMOJI_ICONS = {
    "GRAM": "5408854995359524419", # Diamond
    "BTC":  "5039789890133296083", # Bitcoin Gold Bag
    "ETH":  "5445353829304387411", # Bank / ETH Card
    "SOL":  "5409029744693897259", # Solana Green Gift
    "BNB":  "5039789890133296083", # BNB Gold
    "DOGS": "5438571934210082705", # DOGS Star
    "HMSTR":"5451827186833051828", # HMSTR Badge
    "MATRIX": "6057406808086023473", # Animated Chart
    "P2P":  "6296218646284863141", # Animated Cart
    "FIAT": "5224450179368767019", # Animated Globe
    "MATH": "5863945989127148135", # Animated Gear / Math
    "PNL":  "5039789890133296083", # Money Bag
    "GUIDE":"5211146604068757567", # Animated Book
    "PRESETS":"5258203794772085854", # Animated Lightning
    "MOVERS": "6129792056589031358", # Animated Fire
    "INFO": "5213092056750122243", # Animated Document
    "DEV":  "5816539591812845173", # Animated Crown
    "REFRESH": "5030872266716480568", # Animated Refresh
    "BACK": "5474534700401833481", # Animated Home
    "PLUS": "5451827186833051828", # Animated Plus
    "FILE": "5213092056750122243", # Document
    "SEARCH": "5408854995359524419" # Search / Diamond
}


def styled_btn(
    text: str,
    callback_data: str = None,
    url: str = None,
    style: str = "primary",
    icon_id: str = None
) -> InlineKeyboardButton:
    # [Authored by Aryan | https://t.me/thatonearyan]
    kwargs = {}
    api_kwargs = {}
    if style:
        api_kwargs["style"] = style
    if icon_id:
        api_kwargs["icon_custom_emoji_id"] = str(icon_id)
    if callback_data:
        kwargs["callback_data"] = callback_data
    if url:
        kwargs["url"] = url
    if api_kwargs:
        kwargs["api_kwargs"] = api_kwargs
    return InlineKeyboardButton(text=text, **kwargs)


def master_home_keyboard() -> InlineKeyboardMarkup:
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Master Dashboard with clean single-icon typography and developer button."""
    return InlineKeyboardMarkup([
        # Row 1: Primary Star Assets
        [
            styled_btn("GRAM Card", callback_data="price_GRAM", style="primary", icon_id=EMOJI_ICONS["GRAM"]),
            styled_btn("BTC Card", callback_data="price_BTC", style="primary", icon_id=EMOJI_ICONS["BTC"]),
            styled_btn("ETH Card", callback_data="price_ETH", style="primary", icon_id=EMOJI_ICONS["ETH"])
        ],
        # Row 2: Ecosystem Altcoins
        [
            styled_btn("SOL", callback_data="price_SOL", style="primary", icon_id=EMOJI_ICONS["SOL"]),
            styled_btn("BNB", callback_data="price_BNB", style="primary", icon_id=EMOJI_ICONS["BNB"]),
            styled_btn("DOGS", callback_data="price_DOGS", style="primary", icon_id=EMOJI_ICONS["DOGS"]),
            styled_btn("HMSTR", callback_data="price_HMSTR", style="primary", icon_id=EMOJI_ICONS["HMSTR"])
        ],
        # Row 3: Market Telemetry & Arbitrage Hub
        [
            styled_btn("Market Matrix", callback_data="market", style="primary", icon_id=EMOJI_ICONS["MATRIX"]),
            styled_btn("P2P & USDT Hub", callback_data="p2p_hub", style="primary", icon_id=EMOJI_ICONS["P2P"])
        ],
        # Row 4: Power Tools & Financial Calculators
        [
            styled_btn("Fiat Matrix", callback_data="fiat_matrix", style="primary", icon_id=EMOJI_ICONS["FIAT"]),
            styled_btn("Math Engine", callback_data="calc_guide", style="primary", icon_id=EMOJI_ICONS["MATH"]),
            styled_btn("PnL Calculator", callback_data="pnl_calculator", style="primary", icon_id=EMOJI_ICONS["PNL"])
        ],
        # Row 5: Guide, Presets, Movers
        [
            styled_btn("How to Use", callback_data="how_to_use", style="primary", icon_id=EMOJI_ICONS["GUIDE"]),
            styled_btn("Quick Presets", callback_data="presets", style="primary", icon_id=EMOJI_ICONS["PRESETS"]),
            styled_btn("Top Movers", callback_data="top_movers", style="primary", icon_id=EMOJI_ICONS["MOVERS"])
        ],
        # Row 6: Check Wallet / Address Feature
        [
            styled_btn("Audit Wallet / Check Address", callback_data="wallet_guide", style="primary", icon_id=EMOJI_ICONS["FILE"])
        ],
        # Row 7: Engine Specs & Developer Redirect
        [
            styled_btn("Engine Specs", callback_data="about", style="primary", icon_id=EMOJI_ICONS["INFO"]),
            styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"])
        ]
    ])


def coin_card_action_keyboard(symbol: str) -> InlineKeyboardMarkup:
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Action bar attached directly under each generated card with Developer redirect."""
    return InlineKeyboardMarkup([
        # Row 1: Live Controls
        [
            styled_btn("Live Refresh", callback_data=f"price_{symbol}", style="primary", icon_id=EMOJI_ICONS["REFRESH"]),
            styled_btn("Full Matrix", callback_data="market", style="primary", icon_id=EMOJI_ICONS["MATRIX"])
        ],
        # Row 2: Instant Multipliers
        [
            styled_btn(f"+10 {symbol}", callback_data=f"mult_{symbol}_10", style="primary", icon_id=EMOJI_ICONS["PLUS"]),
            styled_btn(f"+100 {symbol}", callback_data=f"mult_{symbol}_100", style="primary", icon_id=EMOJI_ICONS["PLUS"]),
            styled_btn(f"+1,000 {symbol}", callback_data=f"mult_{symbol}_1000", style="primary", icon_id=EMOJI_ICONS["PLUS"])
        ],
        # Row 3: Quick Switch Cards
        [
            styled_btn("GRAM", callback_data="price_GRAM", style="primary", icon_id=EMOJI_ICONS["GRAM"]),
            styled_btn("BTC", callback_data="price_BTC", style="primary", icon_id=EMOJI_ICONS["BTC"]),
            styled_btn("SOL", callback_data="price_SOL", style="primary", icon_id=EMOJI_ICONS["SOL"]),
            styled_btn("BNB", callback_data="price_BNB", style="primary", icon_id=EMOJI_ICONS["BNB"])
        ],
        # Row 4: Check Wallet Action
        [
            styled_btn("Audit Wallet / Check", callback_data="wallet_guide", style="primary", icon_id=EMOJI_ICONS["FILE"])
        ],
        # Row 5: Developer Redirect & Dashboard Home
        [
            styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"]),
            styled_btn("Dashboard Home", callback_data="home", style="danger", icon_id=EMOJI_ICONS["BACK"])
        ]
    ])


def wallet_audit_keyboard(query_key: str, page: int = 1, total_pages: int = 3) -> InlineKeyboardMarkup:
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Adaptive pagination keyboard for On-Chain Wallet Intelligence & HTML Export."""
    nav_row = []
    if total_pages > 1:
        if page == 1:
            nav_row = [
                styled_btn(f"• Page 1/{total_pages} •", callback_data=f"wa_p:{query_key}:1", style="primary"),
                styled_btn("Next ➔", callback_data=f"wa_p:{query_key}:2", style="primary")
            ]
        elif page == total_pages:
            nav_row = [
                styled_btn("⬅️ Prev", callback_data=f"wa_p:{query_key}:{page-1}", style="primary"),
                styled_btn(f"• Page {page}/{total_pages} •", callback_data=f"wa_p:{query_key}:{page}", style="primary")
            ]
        else:
            nav_row = [
                styled_btn("⬅️ Prev", callback_data=f"wa_p:{query_key}:{page-1}", style="primary"),
                styled_btn(f"• {page}/{total_pages} •", callback_data=f"wa_p:{query_key}:{page}", style="primary"),
                styled_btn("Next ➔", callback_data=f"wa_p:{query_key}:{page+1}", style="primary")
            ]

    buttons = []
    if nav_row:
        buttons.append(nav_row)

    # Export Full HTML File Button
    buttons.append([
        styled_btn("Export Full HTML Audit Report", callback_data=f"wa_exp:{query_key}", style="success", icon_id=EMOJI_ICONS["FILE"])
    ])

    # Dev & Home
    buttons.append([
        styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"]),
        styled_btn("Dashboard Home", callback_data="home", style="danger", icon_id=EMOJI_ICONS["BACK"])
    ])

    return InlineKeyboardMarkup(buttons)


def wallet_menu_keyboard() -> InlineKeyboardMarkup:
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Menu with 1-tap sample audits."""
    return InlineKeyboardMarkup([
        [
            styled_btn("Audit aryan.ton", callback_data="wa_sample:aryan.ton", style="primary", icon_id=EMOJI_ICONS["GRAM"]),
            styled_btn("Audit wallet.ton", callback_data="wa_sample:wallet.ton", style="primary", icon_id=EMOJI_ICONS["GRAM"])
        ],
        [
            styled_btn("Audit vitalik.eth", callback_data="wa_sample:vitalik.eth", style="primary", icon_id=EMOJI_ICONS["ETH"]),
            styled_btn("Audit Bitcoin Genesis", callback_data="wa_sample:1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa", style="primary", icon_id=EMOJI_ICONS["BTC"])
        ],
        [
            styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"]),
            styled_btn("Dashboard Home", callback_data="home", style="danger", icon_id=EMOJI_ICONS["BACK"])
        ]
    ])


def how_to_use_keyboard() -> InlineKeyboardMarkup:
    # [Authored by Aryan | https://t.me/thatonearyan]
    return InlineKeyboardMarkup([
        [
            styled_btn("Know in Detail (Page 1/3)", callback_data="how_detail_page_1", style="primary", icon_id=EMOJI_ICONS["GUIDE"])
        ],
        [
            styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"]),
            styled_btn("Dashboard Home", callback_data="home", style="danger", icon_id=EMOJI_ICONS["BACK"])
        ]
    ])


def how_to_use_detail_keyboard(page: int = 1) -> InlineKeyboardMarkup:
    # [Authored by Aryan | https://t.me/thatonearyan]
    nav_row = []
    if page == 1:
        nav_row = [
            styled_btn("• Page 1/3 •", callback_data="how_detail_page_1", style="primary"),
            styled_btn("Next (Page 2) ➔", callback_data="how_detail_page_2", style="primary")
        ]
    elif page == 2:
        nav_row = [
            styled_btn("⬅️ Prev (Page 1)", callback_data="how_detail_page_1", style="primary"),
            styled_btn("• Page 2/3 •", callback_data="how_detail_page_2", style="primary"),
            styled_btn("Next (Page 3) ➔", callback_data="how_detail_page_3", style="primary")
        ]
    elif page == 3:
        nav_row = [
            styled_btn("⬅️ Prev (Page 2)", callback_data="how_detail_page_2", style="primary"),
            styled_btn("• Page 3/3 •", callback_data="how_detail_page_3", style="primary")
        ]

    return InlineKeyboardMarkup([
        nav_row,
        [
            styled_btn("Back to Quick Guide", callback_data="how_to_use", style="primary", icon_id=EMOJI_ICONS["BACK"])
        ],
        [
            styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"]),
            styled_btn("Dashboard Home", callback_data="home", style="danger", icon_id=EMOJI_ICONS["BACK"])
        ]
    ])


def p2p_hub_keyboard() -> InlineKeyboardMarkup:
    # [Authored by Aryan | https://t.me/thatonearyan]
    return InlineKeyboardMarkup([
        [
            styled_btn("USDT/INR", callback_data="p2p_inr", style="primary", icon_id=EMOJI_ICONS["P2P"]),
            styled_btn("USD/INR Forex", callback_data="p2p_usd_forex", style="primary", icon_id=EMOJI_ICONS["FIAT"])
        ],
        [
            styled_btn("USDT/AED", callback_data="p2p_aed", style="primary", icon_id=EMOJI_ICONS["FIAT"]),
            styled_btn("USDT/PKR", callback_data="p2p_pkr", style="primary", icon_id=EMOJI_ICONS["FIAT"])
        ],
        [
            styled_btn("100 USDT ➔ INR", callback_data="quick_usdt_100", style="primary", icon_id=EMOJI_ICONS["P2P"]),
            styled_btn("₹10,000 INR ➔ USDT", callback_data="quick_inr_10000", style="primary", icon_id=EMOJI_ICONS["P2P"])
        ],
        [
            styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"]),
            styled_btn("Dashboard Home", callback_data="home", style="danger", icon_id=EMOJI_ICONS["BACK"])
        ]
    ])


def presets_keyboard() -> InlineKeyboardMarkup:
    # [Authored by Aryan | https://t.me/thatonearyan]
    return InlineKeyboardMarkup([
        [
            styled_btn("100 GRAM", callback_data="mult_GRAM_100", style="primary", icon_id=EMOJI_ICONS["GRAM"]),
            styled_btn("1,000 GRAM", callback_data="mult_GRAM_1000", style="primary", icon_id=EMOJI_ICONS["GRAM"]),
            styled_btn("10,000 GRAM", callback_data="mult_GRAM_10000", style="primary", icon_id=EMOJI_ICONS["GRAM"])
        ],
        [
            styled_btn("0.05 BTC", callback_data="mult_BTC_005", style="primary", icon_id=EMOJI_ICONS["BTC"]),
            styled_btn("0.10 BTC", callback_data="mult_BTC_01", style="primary", icon_id=EMOJI_ICONS["BTC"]),
            styled_btn("1.00 BTC", callback_data="mult_BTC_1", style="primary", icon_id=EMOJI_ICONS["BTC"])
        ],
        [
            styled_btn("5 SOL", callback_data="mult_SOL_5", style="primary", icon_id=EMOJI_ICONS["SOL"]),
            styled_btn("25 SOL", callback_data="mult_SOL_25", style="primary", icon_id=EMOJI_ICONS["SOL"]),
            styled_btn("100 SOL", callback_data="mult_SOL_100", style="primary", icon_id=EMOJI_ICONS["SOL"])
        ],
        [
            styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"]),
            styled_btn("Dashboard Home", callback_data="home", style="danger", icon_id=EMOJI_ICONS["BACK"])
        ]
    ])


def group_trigger_keyboard(symbol: str = None) -> InlineKeyboardMarkup:
    # [Authored by Aryan | https://t.me/thatonearyan]
    buttons = [
        styled_btn("Full Matrix", callback_data="market", style="primary", icon_id=EMOJI_ICONS["MATRIX"]),
        styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"])
    ]
    if symbol:
        return InlineKeyboardMarkup([
            [
                styled_btn(f"View {symbol} Card", callback_data=f"price_{symbol}", style="primary", icon_id=EMOJI_ICONS.get(symbol, EMOJI_ICONS["GRAM"])),
                styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"])
            ]
        ])
    return InlineKeyboardMarkup([buttons])


def back_home_keyboard() -> InlineKeyboardMarkup:
    # [Authored by Aryan | https://t.me/thatonearyan]
    return InlineKeyboardMarkup([
        [
            styled_btn("Developer", url=DEVELOPER_URL, style="success", icon_id=EMOJI_ICONS["DEV"]),
            styled_btn("Dashboard Home", callback_data="home", style="danger", icon_id=EMOJI_ICONS["BACK"])
        ]
    ])

# Backward compatibility alias
coin_card_keyboard = coin_card_action_keyboard
home_keyboard = master_home_keyboard
