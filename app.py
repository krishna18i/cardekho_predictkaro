import streamlit as st
from utils.helpers import load_css
st.set_page_config(page_title='CarDekho Predict Karo', page_icon='🚗', layout='wide', initial_sidebar_state='expanded')
load_css('assets/style.css')
st.html('''
<section class="hero-section home-hero"><div class="hero-copy"><div class="hero-badge">🚗 USED CAR VALUATION</div><h1>Predict the value of your<br><span>used car.</span></h1><p class="hero-description">Get an intelligent estimate of your used car's resale value using real-world vehicle data.</p></div><div class="hero-visual" aria-hidden="true"><div class="road-glow"></div><div class="car-silhouette">🚘</div><div class="speed-line line-one"></div><div class="speed-line line-two"></div></div></section>''')
left, right = st.columns(2)
with left:
    if st.button('Predict Car Price →', type='primary', use_container_width=True): st.switch_page('pages/predict.py')
with right:
    if st.button('Explore Market Insights →', use_container_width=True): st.switch_page('pages/analytics.py')
st.html('''<section class="section-heading"><p class="section-label">BUILT FOR CLEAR DECISIONS</p><h2>Know where your car stands.</h2></section><div class="feature-grid"><div class="feature-card"><div class="feature-icon">✦</div><h3>Personalised estimate</h3><p>Enter a few vehicle details and receive a clear indicative resale value.</p></div><div class="feature-card"><div class="feature-icon">◌</div><h3>Market-aware</h3><p>See patterns from real used-car listings, not made-up market figures.</p></div><div class="feature-card"><div class="feature-icon">↗</div><h3>Easy to explore</h3><p>Compare the characteristics that shape a typical used-car valuation.</p></div></div>''')
