import time
import streamlit as st
from pages._shared import load_data, setup_page
from utils.helpers import format_inr, format_lakh
from utils.prediction import predict_price
setup_page('Predict your car', '🚗')
df = load_data()
st.html('<section class="page-intro"><p class="section-label">CAR VALUATION</p><h1>What’s your car worth?</h1><p>Tell us a little about your car and we’ll estimate its current resale value.</p></section>')
def bounds(column, fallback, minimum=None):
    values = df[column].dropna()
    low, high = float(values.min()), float(values.max())
    return (max(minimum, low) if minimum is not None else low, high, float(values.median()) if not values.empty else fallback)
model_options = sorted(df['model'].dropna().astype(str).unique())
seller_options = sorted(df['seller_type'].dropna().astype(str).unique())
fuel_options = sorted(df['fuel_type'].dropna().astype(str).unique())
transmission_options = sorted(df['transmission_type'].dropna().astype(str).unique())
age_min, age_max, age_default = bounds('vehicle_age', 5, 0)
km_min, km_max, km_default = bounds('km_driven', 50000, 0)
mileage_min, mileage_max, mileage_default = bounds('mileage', 18, 0)
engine_min, engine_max, engine_default = bounds('engine', 1200, 0)
power_min, power_max, power_default = bounds('max_power', 90, 0)
seats = sorted(int(x) for x in df['seats'].dropna().unique() if x > 0)
with st.form('valuation_form'):
    st.html('<h2 class="form-heading">Car information</h2>')
    car_model = st.selectbox('Model', model_options, help='Models available in the training data.')
    st.html('<h2 class="form-heading">Vehicle details</h2>')
    left, right, third = st.columns(3)
    with left:
        vehicle_age = st.number_input('Vehicle age (years)', min_value=int(age_min), max_value=int(age_max), value=int(age_default), step=1)
        mileage = st.number_input('Mileage (km/l)', min_value=float(mileage_min), max_value=float(mileage_max), value=float(mileage_default), step=0.1)
    with right:
        km_driven = st.number_input('KM driven', min_value=int(km_min), max_value=int(km_max), value=int(km_default), step=1000)
        engine = st.number_input('Engine (CC)', min_value=int(engine_min), max_value=int(engine_max), value=int(engine_default), step=1)
    with third:
        max_power = st.number_input('Max power (bhp)', min_value=float(power_min), max_value=float(power_max), value=float(power_default), step=0.1)
        seats_value = st.selectbox('Seats', seats, index=seats.index(5) if 5 in seats else 0)
    st.html('<h2 class="form-heading">Ownership & configuration</h2>')
    one, two, three = st.columns(3)
    with one: seller_type = st.selectbox('Seller type', seller_options)
    with two: fuel_type = st.selectbox('Fuel type', fuel_options)
    with three: transmission_type = st.selectbox('Transmission type', transmission_options)
    submitted = st.form_submit_button('Calculate My Car Price →', type='primary', use_container_width=True)
if submitted:
    details = {'model': car_model, 'vehicle_age': vehicle_age, 'km_driven': km_driven, 'seller_type': seller_type, 'fuel_type': fuel_type, 'transmission_type': transmission_type, 'mileage': mileage, 'engine': engine, 'max_power': max_power, 'seats': seats_value}
    loading = st.empty()
    for message in ['Analyzing your car…', 'Comparing vehicle characteristics…', 'Estimating market value…', 'Calculating resale price…']:
        loading.html(f'<div class="loading-card"><div class="loading-car">🚗 <span>━━━━━━━━━━━━</span> 🏁</div><p>{message}</p></div>')
        time.sleep(0.55)
    try:
        price = predict_price(details)
        loading.empty()
        low, high = max(0, price * .91), price * 1.09
        st.html(f'''<section class="result-card"><p class="section-label">YOUR ESTIMATED CAR VALUE</p><div class="price-result">{format_inr(price)}</div><p>Estimated resale value · {format_lakh(price)}</p><div class="range">Indicative price range: <b>{format_lakh(low)} – {format_lakh(high)}</b></div></section>''')
        st.caption('This indicative range is an approximate market guide, not a statistical confidence interval.')
        st.html('<section class="section-heading compact"><p class="section-label">WHY THIS ESTIMATE?</p><h2>The vehicle details considered</h2></section>')
        cards = [('Vehicle age', f'{vehicle_age} years'), ('Distance', f'{km_driven:,} km'), ('Mileage', f'{mileage:g} km/l'), ('Engine', f'{engine:,} CC'), ('Power', f'{max_power:g} bhp'), ('Configuration', f'{fuel_type} · {transmission_type}')]
        st.html('<div class="metric-grid">' + ''.join(f'<div class="metric-card"><span>{label}</span><b>{value}</b></div>' for label, value in cards) + '</div>')
        st.button('Predict Another Car', on_click=lambda: None, use_container_width=True)
    except Exception:
        loading.empty()
        st.error('We could not generate a valuation right now. Please try again after confirming the application dependencies are installed.')
