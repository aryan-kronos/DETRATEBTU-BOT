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

import ast
import operator
import re
import math

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

ALLOWED_FUNCS = {
    'sqrt': math.sqrt,
    'sin': math.sin,
    'cos': math.cos,
    'tan': math.tan,
    'log': math.log10,
    'ln': math.log,
    'abs': abs,
    'round': round
}


def _eval_node(node):
    # [Authored by Aryan | https://t.me/thatonearyan]
    if isinstance(node, ast.Constant):
        return node.value
    elif isinstance(node, ast.BinOp):
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        op_type = type(node.op)
        if op_type in OPERATORS:
            return OPERATORS[op_type](left, right)
    elif isinstance(node, ast.UnaryOp):
        operand = _eval_node(node.operand)
        op_type = type(node.op)
        if op_type in OPERATORS:
            return OPERATORS[op_type](operand)
    elif isinstance(node, ast.Call):
        func_name = node.func.id.lower()
        if func_name in ALLOWED_FUNCS:
            args = [_eval_node(arg) for arg in node.args]
            return ALLOWED_FUNCS[func_name](*args)
    raise ValueError("Unsupported operation")


def safe_calculate(expr_str: str):
    # [Authored by Aryan | https://t.me/thatonearyan]
    clean = expr_str.strip().lower()
    clean = clean.replace('×', '*').replace('x', '*').replace('÷', '/').replace('^', '**')

    # 1. Compound Percentage Preprocessing (e.g. '712*82/12345 - 10%', '500 + 18%', '18% of 500')
    m_of = re.match(r'^([0-9\.]+)\s*%\s*(?:of|in)\s*(.+)$', clean)
    if m_of:
        pct = float(m_of.group(1)) / 100.0
        clean = f"({m_of.group(2)}) * {pct}"
    else:
        m_end_add = re.match(r'^(.+?)\s*\+\s*([0-9\.]+)%$', clean)
        m_end_sub = re.match(r'^(.+?)\s*\-\s*([0-9\.]+)%$', clean)
        m_end_mul = re.match(r'^(.+?)\s*\*\s*([0-9\.]+)%$', clean)
        m_end_div = re.match(r'^(.+?)\s*\/\s*([0-9\.]+)%$', clean)

        if m_end_add:
            pct = float(m_end_add.group(2)) / 100.0
            clean = f"({m_end_add.group(1)}) * (1.0 + {pct})"
        elif m_end_sub:
            pct = float(m_end_sub.group(2)) / 100.0
            clean = f"({m_end_sub.group(1)}) * (1.0 - {pct})"
        elif m_end_mul:
            pct = float(m_end_mul.group(2)) / 100.0
            clean = f"({m_end_mul.group(1)}) * {pct}"
        elif m_end_div:
            pct = float(m_end_div.group(2)) / 100.0
            clean = f"({m_end_div.group(1)}) / {pct}"
        else:
            clean = re.sub(r'([0-9\.]+)%', r'(\1 / 100.0)', clean)

    if not re.match(r'^[0-9\+\-\*\/\(\)\.\s\^,sqrt|sin|cos|tan|log|ln|abs|round]+$', clean):
        return None

    if re.match(r'^\d{1,2}/\d{1,2}/\d{2,4}$', clean) or re.match(r'^\+?\d{9,15}$', clean):
        return None

    if not any(op in clean for op in ['+', '-', '*', '/', '**', '%', 'sqrt']):
        return None

    try:
        parsed = ast.parse(clean, mode='eval')
        res = _eval_node(parsed.body)
        if isinstance(res, float) and res.is_integer():
            return int(res)
        elif isinstance(res, float):
            return round(res, 4)
        return res
    except Exception:
        return None
