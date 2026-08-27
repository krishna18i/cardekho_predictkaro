import plotly.express as px
import streamlit as st
from pages._shared import load_data, setup_page
from utils.helpers import format_inr
setup_page('Market insights', '📊')
df = load_data()
st.html('<section class="page-intro"><p class="section-label">MARKET INSIGHTS</p><h1>Used car market insights.</h1><p>Explore price patterns from the project’s real used-car listings.</p></section>')
most_common_fuel = df['fuel_type'].mode().iat[0]
metrics = [('Total cars', f'{len(df):,}'), ('Average price', format_inr(df.selling_price.mean())), ('Median price', format_inr(df.selling_price.median())), ('Most common fuel', most_common_fuel)]
st.html('<div class="metric-grid">' + ''.join(f'<div class="metric-card"><span>{x}</span><b>{y}</b></div>' for x, y in metrics) + '</div>')
def style(fig, title, x, y):
    fig.update_layout(template='plotly_dark', title=title, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='#dbeafe', margin=dict(l=20,r=20,t=55,b=20), xaxis_title=x, yaxis_title=y)
    return fig
left, right = st.columns(2)
with left:
    fig = px.histogram(df, x='selling_price', nbins=55, color_discrete_sequence=['#38bdf8'])
    st.plotly_chart(style(fig, 'Price distribution', 'Selling price (₹)', 'Listings'), use_container_width=True)
with right:
    fuel = df.groupby('fuel_type', as_index=False).selling_price.mean().sort_values('selling_price', ascending=False)
    fig = px.bar(fuel, x='fuel_type', y='selling_price', color_discrete_sequence=['#22d3ee'])
    st.plotly_chart(style(fig, 'Average price by fuel type', 'Fuel type', 'Average price (₹)'), use_container_width=True)
left, right = st.columns(2)
with left:
    transmission = df.groupby('transmission_type', as_index=False).selling_price.mean()
    fig = px.bar(transmission, x='transmission_type', y='selling_price', color_discrete_sequence=['#818cf8'])
    st.plotly_chart(style(fig, 'Average price by transmission', 'Transmission', 'Average price (₹)'), use_container_width=True)
with right:
    fig = px.scatter(df.sample(min(4000, len(df)), random_state=7), x='vehicle_age', y='selling_price', opacity=.45, color_discrete_sequence=['#60a5fa'])
    st.plotly_chart(style(fig, 'Price vs vehicle age', 'Vehicle age (years)', 'Selling price (₹)'), use_container_width=True)
top_models = df.groupby('model', as_index=False).selling_price.mean().nlargest(10, 'selling_price').sort_values('selling_price')
fig = px.bar(top_models, x='selling_price', y='model', orientation='h', color_discrete_sequence=['#06b6d4'])
st.plotly_chart(style(fig, 'Top models by average price', 'Average price (₹)', 'Model'), use_container_width=True)

# -----------------------------------------------------------------------------
# MINI ML MARKET SIMULATOR (additive analytics component)
# -----------------------------------------------------------------------------
from utils.helpers import format_lakh
from utils.prediction import predict_price

st.html('''<section class="market-simulator"><p class="section-label">🚗 MARKET SCENARIO SIMULATOR</p><h2>Market Scenario Simulator</h2><p>Build a hypothetical car and see its estimated resale value.</p></section>''')

sim_models = sorted(df['model'].dropna().astype(str).unique())
sim_sellers = sorted(df['seller_type'].dropna().astype(str).unique())
sim_fuels = sorted(df['fuel_type'].dropna().astype(str).unique())
sim_transmissions = sorted(df['transmission_type'].dropna().astype(str).unique())
sim_seats = sorted(int(value) for value in df['seats'].dropna().unique() if value > 0)

def simulator_range(column: str, minimum: float | None = None) -> tuple[float, float, float]:
    values = df[column].dropna()
    low = float(values.min())
    return max(low, minimum) if minimum is not None else low, float(values.max()), float(values.median())

sim_age_min, sim_age_max, sim_age_default = simulator_range('vehicle_age', 0)
sim_km_min, sim_km_max, sim_km_default = simulator_range('km_driven', 0)
sim_mileage_min, sim_mileage_max, sim_mileage_default = simulator_range('mileage', 0)
sim_engine_min, sim_engine_max, sim_engine_default = simulator_range('engine', 0)
sim_power_min, sim_power_max, sim_power_default = simulator_range('max_power', 0)

with st.form('market_scenario_simulator'):
    sim_col1, sim_col2, sim_col3 = st.columns(3)
    with sim_col1:
        sim_age = st.slider('Vehicle Age', int(sim_age_min), int(sim_age_max), int(sim_age_default), key='sim_age')
        sim_engine = st.slider('Engine (CC)', int(sim_engine_min), int(sim_engine_max), int(sim_engine_default), key='sim_engine')
        sim_model = st.selectbox('Model', sim_models, key='sim_model')
    with sim_col2:
        sim_km = st.slider('KM Driven', int(sim_km_min), int(sim_km_max), int(sim_km_default), step=1000, key='sim_km')
        sim_power = st.slider('Max Power (bhp)', float(sim_power_min), float(sim_power_max), float(sim_power_default), step=0.1, key='sim_power')
        sim_fuel = st.selectbox('Fuel Type', sim_fuels, key='sim_fuel')
    with sim_col3:
        sim_mileage = st.slider('Mileage (km/l)', float(sim_mileage_min), float(sim_mileage_max), float(sim_mileage_default), step=0.1, key='sim_mileage')
        sim_seat_count = st.selectbox('Seats', sim_seats, index=sim_seats.index(5) if 5 in sim_seats else 0, key='sim_seats')
        sim_transmission = st.selectbox('Transmission Type', sim_transmissions, key='sim_transmission')
    sim_seller = st.selectbox('Seller Type', sim_sellers, key='sim_seller')
    run_simulation = st.form_submit_button('🚗 Simulate Market Value', type='primary', use_container_width=True)

if run_simulation:
    simulated_input = {
        'model': sim_model, 'vehicle_age': sim_age, 'km_driven': sim_km,
        'seller_type': sim_seller, 'fuel_type': sim_fuel,
        'transmission_type': sim_transmission, 'mileage': sim_mileage,
        'engine': sim_engine, 'max_power': sim_power, 'seats': sim_seat_count,
    }
    try:
        simulated_price = predict_price(simulated_input)
        st.session_state['market_simulation_current'] = (simulated_price, simulated_input)
        if 'market_simulation_base' not in st.session_state:
            st.session_state['market_simulation_base'] = (simulated_price, simulated_input)
    except Exception:
        st.error('We could not generate a market scenario right now. Please try again shortly.')

if 'market_simulation_current' in st.session_state:
    current_price, current_input = st.session_state['market_simulation_current']
    st.html(f'''<section class="market-simulator-result"><p class="section-label">MARKET ESTIMATE</p><div class="market-simulator-price">{format_lakh(current_price)}</div><p>Estimated resale value</p><div class="market-simulator-summary"><span>Vehicle Age <b>{current_input['vehicle_age']} years</b></span><span>KM Driven <b>{current_input['km_driven']:,} km</b></span><span>Fuel <b>{current_input['fuel_type']}</b></span><span>Transmission <b>{current_input['transmission_type']}</b></span></div></section>''')
    st.html(f'''<p class="market-simulator-insight"><b>Model estimate:</b> With this vehicle configuration, the Random Forest model estimates the resale value at {format_lakh(current_price)}.</p>''')
    base_price, _ = st.session_state['market_simulation_base']
    if current_price != base_price:
        change = current_price - base_price
        change_label = f"+{format_inr(change)}" if change >= 0 else format_inr(change)
        st.html(f'''<div class="market-simulator-comparison"><div><span>BASE SCENARIO</span><b>{format_lakh(base_price)}</b></div><div><span>NEW SCENARIO</span><b>{format_lakh(current_price)}</b></div><div><span>ESTIMATED VALUE CHANGE</span><b>{change_label}</b></div></div><p class="market-simulator-insight">The model's estimated value changed by {format_inr(abs(change))}.</p>''')
