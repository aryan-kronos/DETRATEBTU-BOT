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
import os
from PIL import Image, ImageDraw, ImageFont

# Master Asset Theme Palettes
PALETTES = {
    "GRAM": {"primary": (99, 107, 47),  "pill_bg": (240, 244, 230), "pill_text": (61, 65, 39), "tag": "DEX SPOT"},
    "BTC":  {"primary": (235, 135, 15), "pill_bg": (255, 244, 230), "pill_text": (140, 75, 5), "tag": "BINANCE SPOT"},
    "ETH":  {"primary": (85, 115, 225), "pill_bg": (235, 242, 255), "pill_text": (40, 60, 140), "tag": "BINANCE SPOT"},
    "SOL":  {"primary": (16, 185, 129), "pill_bg": (230, 250, 240), "pill_text": (10, 100, 70), "tag": "BINANCE SPOT"},
    "BNB":  {"primary": (220, 160, 20), "pill_bg": (255, 248, 230), "pill_text": (130, 90, 5), "tag": "BINANCE SPOT"},
    "USDT": {"primary": (38, 161, 123), "pill_bg": (230, 250, 240), "pill_text": (10, 100, 70), "tag": "P2P VERIFIED"},
    "DEFAULT": {"primary": (99, 107, 47), "pill_bg": (240, 244, 230), "pill_text": (61, 65, 39), "tag": "LIVE ORACLE"}
}

COLOR_BORDER_SAGE  = (186, 192, 149)
COLOR_CONTAINER_BG = (248, 250, 246)
COLOR_TEXT_DARK    = (20, 26, 16)
COLOR_TEXT_MUTED   = (105, 115, 95)
COLOR_DIVIDER      = (226, 232, 220)

FONTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'fonts')


import functools

@functools.lru_cache(maxsize=32)
def _get_font(name: str, size: int):
    # [Authored by Aryan | https://t.me/thatonearyan]
    path = os.path.join(FONTS_DIR, name)
    if os.path.exists(path):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()


def format_inr_display(val: float) -> str:
    # [Authored by Aryan | https://t.me/thatonearyan]
    if val >= 10000000:
        return f"₹{val/10000000:,.2f} CRORE"
    elif val >= 100000:
        return f"₹{val/100000:,.2f} LAKH"
    elif val >= 1000:
        return f"₹{val:,.2f} INR"
    elif val >= 1:
        return f"₹{val:,.2f} INR"
    elif val >= 0.01:
        return f"₹{val:,.4f} INR"
    else:
        return f"₹{val:,.6f} INR"


def draw_centered_text(draw, box, text, font, fill):
    # [Authored by Aryan | https://t.me/thatonearyan]
    x1, y1, x2, y2 = box
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = x1 + (x2 - x1 - tw) / 2 - bbox[0]
    ty = y1 + (y2 - y1 - th) / 2 - bbox[1]
    draw.text((tx, ty), text, font=font, fill=fill)


def generate_single_coin_card(coin_data: dict, p2p_usdt_inr: float = 95.91) -> io.BytesIO:
    # [Authored by Aryan | https://t.me/thatonearyan]
    """
    Generates a spacious, institutional Retina 2x (1200x560) Apple-grade WebP card.
    Watermark strictly branded as 'DetRate Oracle'.
    """
    width, height = 1200, 560
    img = Image.new("RGB", (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    sym = coin_data.get("symbol", "GRAM").upper()
    name = coin_data.get("name", "Gram Token")
    dex = coin_data.get("dex", "Real-Time Oracle")
    
    theme = PALETTES.get(sym, PALETTES["DEFAULT"])
    primary = theme["primary"]

    # 1. Outer Border & Top Accent Line
    draw.rounded_rectangle([0, 0, width - 1, height - 1], radius=32, outline=COLOR_BORDER_SAGE, width=3)
    draw.rectangle([0, 0, width, 8], fill=primary)

    # 2. Typography
    f_badge  = _get_font('JetBrainsMono-Bold.ttf', 24)
    f_title  = _get_font('Inter-Bold.ttf', 38)
    f_sub    = _get_font('Inter-Regular.ttf', 21)
    f_hero   = _get_font('Inter-Bold.ttf', 84)
    f_inr    = _get_font('Inter-Bold.ttf', 34)
    f_pill   = _get_font('Inter-Bold.ttf', 22)
    f_label  = _get_font('Inter-Regular.ttf', 20)
    f_val    = _get_font('Inter-Bold.ttf', 30)
    f_foot   = _get_font('Inter-Regular.ttf', 21)
    f_brand  = _get_font('Inter-Bold.ttf', 24)

    margin_left = 60
    margin_right = width - 60

    # -------------------------------------------------------------
    # 1. HEADER (Y: 42 to 96)
    # -------------------------------------------------------------
    # Ticker Badge
    sym_bbox = draw.textbbox((0, 0), sym[:6], font=f_badge)
    badge_w = max(110, (sym_bbox[2] - sym_bbox[0]) + 36)
    badge_box = [margin_left, 42, margin_left + badge_w, 92]
    draw.rounded_rectangle(badge_box, radius=12, fill=primary)
    draw_centered_text(draw, badge_box, sym[:6], f_badge, (255, 255, 255))

    # Name & Subtitle
    name_x = badge_box[2] + 24
    draw.text((name_x, 38), name, font=f_title, fill=COLOR_TEXT_DARK)
    draw.text((name_x, 82), dex.upper(), font=f_sub, fill=COLOR_TEXT_MUTED)

    # Live Status Pill (Right-Aligned)
    tag_text = theme["tag"]
    t_bbox = draw.textbbox((0, 0), tag_text, font=f_pill)
    tag_w = (t_bbox[2] - t_bbox[0]) + 60
    tag_box = [margin_right - tag_w, 42, margin_right, 92]
    draw.rounded_rectangle(tag_box, radius=100, fill=theme["pill_bg"], outline=COLOR_BORDER_SAGE, width=2)
    
    # Dot & Tag
    draw.ellipse([tag_box[0] + 18, 61, tag_box[0] + 30, 73], fill=primary)
    draw.text((tag_box[0] + 40, 53), tag_text, font=f_pill, fill=theme["pill_text"])

    # -------------------------------------------------------------
    # 2. HERO VALUATION (Y: 138 to 255)
    # -------------------------------------------------------------
    usd_val = coin_data.get("usd", 0.0)
    inr_val = coin_data.get("inr", round(usd_val * p2p_usdt_inr, 2))
    change  = coin_data.get("change_24h", 0.0)

    if usd_val >= 1000:
        usd_str = f"${usd_val:,.2f}"
    elif usd_val >= 1:
        usd_str = f"${usd_val:,.2f}"
    else:
        usd_str = f"${usd_val:,.6f}".rstrip('0')

    inr_str = format_inr_display(inr_val)

    draw.text((margin_left, 138), usd_str, font=f_hero, fill=COLOR_TEXT_DARK)
    draw.text((margin_left, 236), f"{inr_str}  /  {sym}", font=f_inr, fill=primary)

    # 24H Change Badge (Right-Aligned)
    chg_text = f"+{change:.2f}%" if change >= 0 else f"{change:.2f}%"
    chg_bg = (238, 244, 230) if change >= 0 else (255, 235, 235)
    chg_fg = (61, 65, 39) if change >= 0 else (192, 57, 43)
    
    chg_bbox = draw.textbbox((0, 0), chg_text, font=f_title)
    chg_w = max(170, (chg_bbox[2] - chg_bbox[0]) + 44)
    chg_box = [margin_right - chg_w, 155, margin_right, 225]
    draw.rounded_rectangle(chg_box, radius=16, fill=chg_bg, outline=COLOR_BORDER_SAGE, width=2)
    draw_centered_text(draw, chg_box, chg_text, f_title, chg_fg)

    # -------------------------------------------------------------
    # 3. TELEMETRY CONTAINER (Y: 295 to 435)
    # -------------------------------------------------------------
    container_box = [margin_left, 295, margin_right, 435]
    draw.rounded_rectangle(container_box, radius=20, fill=COLOR_CONTAINER_BG, outline=COLOR_BORDER_SAGE, width=2)

    # Left: Vector Sparkline (Width: 480px)
    curve_points = [
        (margin_left + 40, 382), (margin_left + 115, 345), (margin_left + 195, 365),
        (margin_left + 275, 330), (margin_left + 355, 355), (margin_left + 435, 320),
        (margin_left + 490, 332)
    ]
    for i in range(len(curve_points) - 1):
        draw.line([curve_points[i], curve_points[i+1]], fill=primary, width=4)

    # Vertical Separator
    draw.line([(margin_left + 540, 315), (margin_left + 540, 415)], fill=COLOR_DIVIDER, width=2)

    # Right: 2 Wide & Spacious Metric Columns
    vol = coin_data.get("volume_24h", 1240500)
    vol_str = f"${vol/1000000000:.2f}B" if vol >= 1000000000 else (f"${vol/1000000:.2f}M" if vol >= 1000000 else f"${vol/1000:.1f}K")

    # Column 1: 24H Volume (X = 610)
    col1_x = margin_left + 580
    draw.text((col1_x, 324), "24H VOLUME", font=f_label, fill=COLOR_TEXT_MUTED)
    draw.text((col1_x, 362), vol_str, font=f_val, fill=COLOR_TEXT_DARK)

    # Column 2: USDT Benchmark (X = 860)
    col2_x = margin_left + 830
    draw.text((col2_x, 324), "USDT BENCHMARK", font=f_label, fill=COLOR_TEXT_MUTED)
    draw.text((col2_x, 362), f"₹{p2p_usdt_inr:.2f} INR", font=f_val, fill=primary)

    # -------------------------------------------------------------
    # 4. FOOTER & BRANDING (DetRate Oracle)
    # -------------------------------------------------------------
    draw.line([(margin_left, 465), (margin_right, 465)], fill=COLOR_DIVIDER, width=2)
    draw.text((margin_left, 492), "24/7 Market Telemetry • Sub-Second Latency", font=f_foot, fill=COLOR_TEXT_MUTED)

    # Service Watermark: DetRate Oracle
    brand_label = "DetRate "
    brand_oracle = "Oracle"
    l_bbox = draw.textbbox((0, 0), brand_label, font=f_brand)
    n_bbox = draw.textbbox((0, 0), brand_oracle, font=f_brand)
    
    lw = l_bbox[2] - l_bbox[0]
    nw = n_bbox[2] - n_bbox[0]
    total_brand_w = lw + nw

    brand_start_x = margin_right - total_brand_w
    draw.text((brand_start_x, 488), brand_label, font=f_brand, fill=COLOR_TEXT_DARK)
    draw.text((brand_start_x + lw, 488), brand_oracle, font=f_brand, fill=primary)

    output = io.BytesIO()
    img.save(output, format="WEBP", quality=92, method=1)
    output.seek(0)
    return output
