import streamlit as st
import pandas as pd
import math

# ── Page Config ──────────────────────────────────────────
st.set_page_config(
    page_title="Crop Recommendation System",
    page_icon="🌾",
    layout="centered"
)

# ── Load Dataset & Calculate Averages ────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("dataset/Crop_recommendation.csv")
    crop_averages = df.groupby('label')[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']].mean()
    return df, crop_averages

df, crop_averages = load_data()

# ── Recommendation Function ───────────────────────────────
def recommend_crop(N, P, K, temperature, humidity, ph, rainfall):
    input_values = [N, P, K, temperature, humidity, ph, rainfall]
    min_distance = float('inf')
    recommended = ""

    for crop, row in crop_averages.iterrows():
        avg_values = [row['N'], row['P'], row['K'], row['temperature'],
                      row['humidity'], row['ph'], row['rainfall']]
        distance = math.sqrt(sum((a - b) ** 2 for a, b in zip(input_values, avg_values)))
        if distance < min_distance:
            min_distance = distance
            recommended = crop

    return recommended

# ── Crop Emoji Map ────────────────────────────────────────
crop_emoji = {
    "rice": "🌾", "maize": "🌽", "chickpea": "🫘", "kidneybeans": "🫘",
    "pigeonpeas": "🌿", "mothbeans": "🌱", "mungbean": "🌱", "blackgram": "🌱",
    "lentil": "🫘", "pomegranate": "🍎", "banana": "🍌", "mango": "🥭",
    "grapes": "🍇", "watermelon": "🍉", "muskmelon": "🍈", "apple": "🍎",
    "orange": "🍊", "papaya": "🧡", "coconut": "🥥", "cotton": "🌿",
    "jute": "🌾", "coffee": "☕"
}

# ── UI ────────────────────────────────────────────────────
st.title("🌾 Crop Recommendation System")
st.markdown("#### A Data-Driven Tool to Help Farmers Choose the Right Crop")
st.markdown("---")

st.markdown("### 🧪 Enter Soil & Climate Details")

col1, col2 = st.columns(2)

with col1:
    N = st.number_input("Nitrogen (N)", min_value=0, max_value=200, value=50)
    P = st.number_input("Phosphorus (P)", min_value=0, max_value=200, value=50)
    K = st.number_input("Potassium (K)", min_value=0, max_value=200, value=50)
    temperature = st.number_input("Temperature (°C)", min_value=0.0, max_value=50.0, value=25.0)

with col2:
    humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=70.0)
    ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)
    rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=100.0)

st.markdown("---")

# ── Predict Button ────────────────────────────────────────
if st.button("🌱 Recommend Crop", use_container_width=True):
    result = recommend_crop(N, P, K, temperature, humidity, ph, rainfall)
    emoji = crop_emoji.get(result, "🌿")

    st.success("✅ Recommendation Ready!")
    st.markdown(f"""
    <div style='text-align:center; padding: 30px; background-color: #f0fff4;
    border-radius: 15px; border: 2px solid #2ecc71; margin-top: 20px;'>
        <h1 style='color: #27ae60;'>{emoji}</h1>
        <h2 style='color: #27ae60;'>Recommended Crop</h2>
        <h1 style='color: #2c3e50; text-transform: capitalize;'>{result.upper()}</h1>
    </div>
    """, unsafe_allow_html=True)

    # Show crop stats from dataset
    st.markdown("### 📊 Ideal Conditions for this Crop")
    stats = crop_averages.loc[result].round(2).to_frame(name="Ideal Average Value")
    st.dataframe(stats, use_container_width=True)

# ── Footer ────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>Built with ❤️ using Python & Streamlit | BCA DS+AI | IBM Collaboration</p>",
    unsafe_allow_html=True
)