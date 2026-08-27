"""Safe integration point for the existing trained model and preprocessor."""
from pathlib import Path
from typing import Any
import joblib
import pandas as pd
import streamlit as st
ROOT_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT_DIR / 'models' / 'random_forest_model.pkl'
PREPROCESSOR_PATH = ROOT_DIR / 'models' / 'preprocessor.pkl'
FEATURE_COLUMNS = ['model', 'vehicle_age', 'km_driven', 'seller_type', 'fuel_type', 'transmission_type', 'mileage', 'engine', 'max_power', 'seats']
@st.cache_resource(show_spinner=False)
def load_artifacts() -> tuple[Any, Any]:
    try:
        return joblib.load(MODEL_PATH), joblib.load(PREPROCESSOR_PATH)
    except Exception as exc:
        raise RuntimeError('The valuation engine could not be loaded. Please verify the project dependencies and saved model files.') from exc
def predict_price(input_dict: dict[str, Any]) -> float:
    missing, extra = set(FEATURE_COLUMNS) - set(input_dict), set(input_dict) - set(FEATURE_COLUMNS)
    if missing or extra:
        raise ValueError('Car details do not match the expected valuation schema.')
    frame = pd.DataFrame([{name: input_dict[name] for name in FEATURE_COLUMNS}])
    model, preprocessor = load_artifacts()
    transformed = preprocessor.transform(frame)
    if getattr(model, 'n_features_in_', transformed.shape[1]) != transformed.shape[1]:
        raise RuntimeError('The saved model and preprocessing pipeline are incompatible.')
    return float(model.predict(transformed)[0])
