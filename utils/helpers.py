from pathlib import Path
import streamlit as st
ROOT_DIR = Path(__file__).resolve().parents[1]
def load_css(css_file: str) -> None:
    st.markdown(f"<style>{(ROOT_DIR / css_file).read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)
def format_inr(price: float) -> str:
    value = int(round(float(price)))
    sign = '-' if value < 0 else ''
    digits = str(abs(value))
    if len(digits) > 3:
        tail, head, pieces = digits[-3:], digits[:-3], []
        while head:
            pieces.append(head[-2:]); head = head[:-2]
        digits = ','.join(reversed(pieces)) + ',' + tail
    return f'₹ {sign}{digits}'
def format_lakh(price: float) -> str:
    return f'₹{float(price) / 100000:.2f} Lakh'
