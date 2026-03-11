import streamlit as st
import joblib
import numpy as np
import pandas as pd
import time
from database import init_db, save_prediction, get_all_predictions
from styles import get_css, get_theme_colors

# Page config
st.set_page_config(page_title='Iris Flower Classifier', page_icon='🌸', layout='centered')

# Initialize database and load model
init_db()
model = joblib.load('iris_svm_model.joblib')
scaler = joblib.load('iris_scaler.joblib')

species_map = {0: 'Setosa', 1: 'Versicolor', 2: 'Virginica'}
species_emoji = {'Setosa': '🌸', 'Versicolor': '🌺', 'Virginica': '🌷'}

# Session state for input reset and theme
if 'input_key' not in st.session_state:
    st.session_state.input_key = 0
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False

is_dark = st.session_state.dark_mode
c = get_theme_colors(is_dark)
st.markdown(get_css(is_dark), unsafe_allow_html=True)

# Header with toggle button
toggle_label = '☀️' if is_dark else '🌙'
col_header, col_btn = st.columns([5, 1])
with col_header:
    st.markdown("""
        <div class="header-box">
            <h1>🌸 Iris Flower Species Classifier</h1>
            <p>Enter the flower measurements below to identify the species</p>
        </div>
    """, unsafe_allow_html=True)
with col_btn:
    st.markdown('<div class="toggle-wrap">', unsafe_allow_html=True)
    if st.button(toggle_label):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# Input section
st.markdown('<div class="input-card"><p class="section-title">📏 Flower Measurements</p>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    sepal_length = st.text_input('Sepal Length (cm)', value='', placeholder='e.g. 5.1', key=f'sl_{st.session_state.input_key}')
    petal_length = st.text_input('Petal Length (cm)', value='', placeholder='e.g. 1.4', key=f'pl_{st.session_state.input_key}')
with col2:
    sepal_width = st.text_input('Sepal Width (cm)', value='', placeholder='e.g. 3.5', key=f'sw_{st.session_state.input_key}')
    petal_width = st.text_input('Petal Width (cm)', value='', placeholder='e.g. 0.2', key=f'pw_{st.session_state.input_key}')

st.markdown('</div>', unsafe_allow_html=True)

# Predict button
if st.button('🔍 Predict Species'):
    if not all([sepal_length, sepal_width, petal_length, petal_width]):
        st.warning('Please fill in all measurement fields before predicting.')
        st.stop()
    try:
        sepal_length = float(sepal_length)
        sepal_width = float(sepal_width)
        petal_length = float(petal_length)
        petal_width = float(petal_width)
    except ValueError:
        st.error('Please enter valid numbers only.')
        st.stop()

    if any(v > 10.0 for v in [sepal_length, sepal_width, petal_length, petal_width]):
        st.error('All measurements must be 10.0 cm or below.')
        st.stop()

    if any(v < 0.0 for v in [sepal_length, sepal_width, petal_length, petal_width]):
        st.error('All measurements must be 0.0 cm or above.')
        st.stop()

    input_data = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)[0]
    species = species_map[prediction]
    emoji = species_emoji[species]

    st.markdown(f"""
        <div class="result-box">
            {emoji} Predicted Species: {species}
        </div>
    """, unsafe_allow_html=True)

    save_prediction(sepal_length, sepal_width, petal_length, petal_width, species)
    db_msg = st.success('Prediction saved to database.')
    time.sleep(3)
    db_msg.empty()

    st.session_state.input_key += 1
    st.rerun()

# Prediction history
st.markdown('<div class="history-card"><p class="section-title">📋 Prediction History</p>', unsafe_allow_html=True)

records = get_all_predictions()
if records:
    df_records = pd.DataFrame(records, columns=['ID', 'Sepal Length', 'Sepal Width', 'Petal Length', 'Petal Width', 'Species', 'Timestamp'])
    st.dataframe(
        df_records.style.format({
            'Sepal Length': '{:.2f}',
            'Sepal Width': '{:.2f}',
            'Petal Length': '{:.2f}',
            'Petal Width': '{:.2f}'
        }).set_properties(**{'text-align': 'center'}),
        use_container_width=True,
        hide_index=True
    )
else:
    st.info('No predictions yet. Make your first prediction above.')

st.markdown('</div>', unsafe_allow_html=True)
