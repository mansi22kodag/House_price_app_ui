import streamlit as st
import requests

# Page config
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

# Title
st.title("🏠 House Price Predictor")
st.markdown("Enter the house details below to get an instant price estimate.")
st.divider()

# Your live API URL
API_URL = "https://house-price-prediction-duou.onrender.com/predict"

# Input form — two columns side by side
col1, col2 = st.columns(2)

with col1:
    overall_qual = st.slider(
        "Overall Quality (1-10)",
        min_value=1, max_value=10, value=7,
        help="1 = Very Poor, 10 = Excellent"
    )
    gr_liv_area = st.number_input(
        "Living Area (sqft)",
        min_value=300, max_value=6000, value=1500
    )
    garage_cars = st.selectbox(
        "Garage Size (cars)",
        options=[0, 1, 2, 3, 4], index=2
    )
    total_bsmt = st.number_input(
        "Basement Area (sqft)",
        min_value=0, max_value=3000, value=800
    )

with col2:
    full_bath = st.selectbox(
        "Full Bathrooms",
        options=[0, 1, 2, 3, 4], index=2
    )
    year_built = st.number_input(
        "Year Built",
        min_value=1872, max_value=2025, value=2005
    )
    year_remod = st.number_input(
        "Year Remodelled",
        min_value=1950, max_value=2025, value=2010
    )
    lot_area = st.number_input(
        "Lot Area (sqft)",
        min_value=1000, max_value=50000, value=8000
    )

st.divider()

# Predict button
if st.button("🔍 Predict Price", use_container_width=True, type="primary"):

    # Show spinner while waiting for API
    with st.spinner("Contacting prediction model..."):

        # Build the request payload
        payload = {
            "OverallQual":  overall_qual,
            "GrLivArea":    gr_liv_area,
            "GarageCars":   garage_cars,
            "TotalBsmtSF":  float(total_bsmt),
            "FullBath":     full_bath,
            "YearBuilt":    year_built,
            "YearRemodAdd": year_remod,
            "LotArea":      lot_area
        }

        try:
            # Call your live FastAPI
            response = requests.post(API_URL, json=payload, timeout=60)

            if response.status_code == 200:
                data = response.json()
                usd  = data["predicted_price_usd"]
                inr  = data["predicted_price_inr"]

                # Show results
                st.success("Prediction complete!")

                res1, res2 = st.columns(2)
                with res1:
                    st.metric(
                        label="Predicted Price (USD)",
                        value=f"${usd:,}"
                    )
                with res2:
                    st.metric(
                        label="Predicted Price (INR)",
                        value=f"₹{inr:,}"
                    )

                st.caption("Model accuracy: R² = 0.91 on test data")

            else:
                st.error(f"API error: {response.status_code}")

        except requests.exceptions.Timeout:
            st.warning(
                "The prediction server is waking up (free tier sleeps after inactivity). "
                "Please wait 30 seconds and try again!"
            )
        except Exception as e:
            st.error(f"Something went wrong: {e}")

st.divider()
st.caption("Built with XGBoost + FastAPI + Streamlit")