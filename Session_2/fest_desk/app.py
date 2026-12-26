import streamlit as st
import pandas as pd

st.set_page_config(page_title="AuraFest 2026 — Registration Desk", page_icon="🎉", layout="wide")

EVENTS = {
    "Dance Night": 300,
    "Hackathon": 200,
    "Quiz League": 100,
    "Open Mic": 150,
}
COUPON_PRICE = 40

if "bookings" not in st.session_state:
    st.session_state["bookings"] = []

st.title("AuraFest 2026 — College Fest Booking Desk")
st.write("Manage visitor registrations, student discounts, and food coupons.")

with st.sidebar:
    st.header("New Booking")
    visitor_name = st.text_input("Visitor Name", placeholder="e.g., Aarav Patel")
    tickets = st.number_input("Tickets", min_value=1, max_value=10, value=1, step=1)
    event = st.selectbox("Event", list(EVENTS.keys()))
    visitor_type = st.radio("Visitor Type", ["Student", "Guest"])
    food_coupons = st.slider("Food Coupons (Rs 40 each)", min_value=0, max_value=5, value=0)
    add_clicked = st.button("Add booking")

# Live calculation
ticket_amount = EVENTS[event] * int(tickets)
discount = int(round(ticket_amount * 0.10)) if visitor_type == "Student" else 0
coupon_amount = int(food_coupons) * COUPON_PRICE
final_total = ticket_amount - discount + coupon_amount

st.subheader("Current Booking Breakdown")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Ticket Amount", f"Rs {ticket_amount:,}")
c2.metric("Discount (10% Student)", f"Rs {discount:,}")
c3.metric("Coupon Amount", f"Rs {coupon_amount:,}")
c4.metric("Final Total", f"Rs {final_total:,}")

if add_clicked:
    clean_name = visitor_name.strip()
    if clean_name:
        st.session_state["bookings"].append({
            "Visitor Name": clean_name,
            "Event": event,
            "Tickets": int(tickets),
            "Visitor Type": visitor_type,
            "Coupons": int(food_coupons),
            "Final Total (Rs)": final_total,
        })
        st.success(f"Added booking for {clean_name} — {event} (Rs {final_total:,}).")
    else:
        st.warning("Visitor name cannot be blank. Booking was ignored.")

st.divider()
st.subheader("Saved Bookings")
bookings = st.session_state["bookings"]
if bookings:
    df_bookings = pd.DataFrame(bookings)
    st.write(df_bookings)
    booking_count = len(bookings)
    grand_total = sum(b["Final Total (Rs)"] for b in bookings)
    m1, m2 = st.columns(2)
    m1.metric("Booking Count", booking_count)
    m2.metric("Grand Total", f"Rs {grand_total:,}")
else:
    st.write("No bookings added yet. Use the sidebar to add a booking.")
