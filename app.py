import streamlit as st
from agent import handle_user_query
from calendar_utils import get_available_days, get_slots_for_date
import re

st.title("🤖 Smart Appointment Assistant")

# Initialize session state variables
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "selected_date" not in st.session_state:
    st.session_state.selected_date = None
if "booking_step" not in st.session_state:
    st.session_state.booking_step = "start"  # start, select_date, select_time, book

# Helper function to add message to chat
def add_message(role, text):
    st.session_state.chat_history.append((role, text))

# Main booking flow
if st.session_state.booking_step == "start":
    st.subheader("📅 Book an Appointment")
    
    # Auto-show available days on first load
    if not st.session_state.chat_history:
        days = get_available_days()
        if days:
            add_message("Agent", "📅 Available days for the upcoming week:\n" + "\n".join(days))
            st.session_state.booking_step = "select_date"
        else:
            add_message("Agent", "❌ No available days found.")
    else:
        if st.button("Show Available Days"):
            days = get_available_days()
            if days:
                add_message("Agent", "📅 Available days for the upcoming week:\n" + "\n".join(days))
                st.session_state.booking_step = "select_date"
            else:
                add_message("Agent", "❌ No available days found.")

elif st.session_state.booking_step == "select_date":
    st.subheader("📅 Select a Date")
    
    days = get_available_days()
    if days:
        for day in days:
            # Extract date from string like "📅 Tuesday (2026-03-06)"
            date_match = re.search(r'\((\d{4}-\d{2}-\d{2})\)', day)
            if date_match:
                date_str = date_match.group(1)
                if st.button(day, key=f"date_{date_str}"):
                    st.session_state.selected_date = date_str
                    st.session_state.booking_step = "select_time"
                    add_message("User", f"Selected date: {date_str}")
                    st.rerun()
    
    if st.button("← Back to Start"):
        st.session_state.booking_step = "start"
        st.rerun()

elif st.session_state.booking_step == "select_time":
    st.subheader(f"⏰ Available Times for {st.session_state.selected_date}")
    
    slots = get_slots_for_date(st.session_state.selected_date)
    if slots:
        for slot in slots:
            if st.button(f"🕐 {slot}", key=f"time_{slot}"):
                st.session_state.selected_time = slot
                st.session_state.booking_step = "book"
                add_message("User", f"Selected time: {slot}")
                st.rerun()
    else:
        add_message("Agent", f"❌ No available slots on {st.session_state.selected_date}.")
        st.session_state.booking_step = "select_date"
        st.rerun()
    
    if st.button("← Back to Date Selection"):
        st.session_state.booking_step = "select_date"
        st.rerun()

elif st.session_state.booking_step == "book":
    st.subheader("📧 Enter Your Email")
    
    datetime_str = f"{st.session_state.selected_date} {st.session_state.selected_time}"
    st.info(f"Booking: {datetime_str}")
    
    email = st.text_input("Your email address:")
    
    if st.button("Book Appointment"):
        if email and re.match(r"[^@]+@[^@]+\.[^@]+", email):
            try:
                from calendar_utils import book_slot
                from email_invite import send_invite
                
                book_slot(email, datetime_str)
                send_invite(email, datetime_str)
                
                add_message("Agent", f"✅ Appointment booked for {datetime_str} and invite sent to {email}.")
                st.session_state.booking_step = "start"
                st.session_state.selected_date = None
                st.session_state.selected_time = None
                st.rerun()
            except Exception as e:
                add_message("Agent", f"✅ Appointment booked for {datetime_str}. Email failed: {str(e)}")
                st.session_state.booking_step = "start"
                st.session_state.selected_date = None
                st.session_state.selected_time = None
                st.rerun()
        else:
            st.error("Please enter a valid email address.")
    
    if st.button("← Back to Time Selection"):
        st.session_state.booking_step = "select_time"
        st.rerun()

# Display chat history
if st.session_state.chat_history:
    st.subheader("💬 Chat History")
    for role, text in st.session_state.chat_history:
        st.chat_message(role).write(text)

# Manual chat input for advanced users
st.subheader("💬 Or Type Commands")
user_input = st.chat_input("Type 'available', a date, or 'book YYYY-MM-DD HH:MM'")

if user_input:
    add_message("User", user_input)
    response = handle_user_query(user_input, st.session_state)
    add_message("Agent", response)
    st.rerun()
