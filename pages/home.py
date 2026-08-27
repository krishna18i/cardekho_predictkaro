import streamlit as st

from utils.helpers import load_css

st.set_page_config(
    page_title='Home | CarDekho Predict Karo',
    page_icon='🚗',
    layout='wide',
)
load_css('assets/style.css')

st.html('''
<section class="hero-section">
  <div class="hero-copy">
    <div class="hero-badge">🚗 CARDEKHO PREDICT KARO</div>
    <h1>Smart Used-Car<br><span>Valuation &amp; Market Insights</span></h1>
    <p class="hero-description">Predict your car's estimated resale value, explore used-car market insights, and experiment with different vehicle scenarios using machine learning.</p>
  </div>
</section>
<section class="section-heading">
  <p class="section-label">EXPLORE YOUR CAR'S MARKET VALUE</p>
  <h2>Choose how you want to explore your car's market value.</h2>
</section>
''')

predict_column, analytics_column, simulator_column = st.columns(3)

with predict_column:
    st.html('''
    <div class="feature-card">
      <div class="feature-icon">🔮</div>
      <h3>Predict Your Car</h3>
      <p>Get an estimated resale value for your car using our trained machine learning model.</p>
    </div>
    ''')
    if st.button('Make a Prediction →', key='home_gateway_predict', type='primary', use_container_width=True):
        st.switch_page('pages/predict.py')

with analytics_column:
    st.html('''
    <div class="feature-card">
      <div class="feature-icon">📊</div>
      <h3>Explore Analytics</h3>
      <p>Explore used-car market trends, patterns, and insights through interactive analytics.</p>
    </div>
    ''')
    if st.button('Explore Analytics →', key='home_gateway_analytics', use_container_width=True):
        st.switch_page('pages/analytics.py')

with simulator_column:
    st.html('''
    <div class="feature-card">
      <div class="feature-icon">🧪</div>
      <h3>Market Scenario Simulator</h3>
      <p>Experiment with different vehicle configurations and see how the existing ML model's estimated value responds.</p>
    </div>
    ''')
    if st.button('Try Market Simulator →', key='home_gateway_simulator', use_container_width=True):
        st.switch_page('pages/analytics.py')

st.html('<p class="section-label" style="margin-top:2.5rem; text-align:center;">PREDICT &nbsp;•&nbsp; ANALYZE &nbsp;•&nbsp; EXPERIMENT</p>')
