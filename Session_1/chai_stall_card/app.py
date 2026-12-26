import datetime
import streamlit as st

st.set_page_config(page_title="Porbandar Spice & Chai Corner", page_icon="☕", layout="centered")

st.title("Porbandar Spice & Chai Corner")
st.write("Welcome to our freshly brewed digital menu card — crafted by Harish Mansukhbhai Baleja.")

st.header("Menu")
st.markdown(
    """
- **Masala Cutting Chai** — ₹20
- **Adrak Elaichi Chai** — ₹25
- Pudina Ginger Tea — ₹25
- Sulaimani Black Tea — ₹20
- Bun Maska — ₹35
- Veg Cheese Grill Toast — ₹60
- Kesar Badam Milk — ₹50
"""
)

st.write("Opening hours: 6:30 AM – 10:30 PM (Monday to Sunday)")
st.write(f"Last updated: {datetime.datetime.now().strftime('%H:%M:%S')}")
st.caption("Prices are in INR. Display-only digital menu card built with Streamlit.")
