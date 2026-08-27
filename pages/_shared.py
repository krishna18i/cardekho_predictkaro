from pathlib import Path
import pandas as pd
import streamlit as st
from utils.helpers import load_css
ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT_DIR / 'data' / 'cardekho_imputated.csv'
FEATURE_COLUMNS = ['model', 'vehicle_age', 'km_driven', 'seller_type', 'fuel_type', 'transmission_type', 'mileage', 'engine', 'max_power', 'seats']
def setup_page(title: str, icon: str) -> None:
    st.set_page_config(page_title=f'{title} | CarDekho Predict Karo', page_icon=icon, layout='wide')
    load_css('assets/style.css')
    with st.sidebar:
        st.html('<div class="brand">CARDEKHO <span>PREDICT KARO</span></div>')
        st.caption('Used-car valuation')
@st.cache_data(show_spinner=False)
def load_data() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)
