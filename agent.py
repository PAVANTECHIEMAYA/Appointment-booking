from calendar_utils import get_available_days, get_slots_for_date, book_slot
from email_invite import send_invite
import re

def handle_user_query(message, session_state):
    message = message.strip().lower()

    if "available" in message:
        days = get_available_days()
        if days:
            response = "📅 Available days for the upcoming week:\n" + "\n".join(days)
            response += "\n\n💡 Type a date (e.g., '2026-03-05') to see available times for that day."
            return response
        else:
            return "❌ No available days found."

    # Check if message looks like a date (YYYY-MM-DD format)
    elif re.match(r'\d{4}-\d{2}-\d{2}', message):
        try:
            slots = get_slots_for_date(message)
            if slots:
                response = f"⏰ Available times for {message}:\n" + "\n".join([f"  🕐 {slot}" for slot in slots])
                response += f"\n\n💡 Type 'book {message} [time]' (e.g., 'book {message} 10:00') to book a slot."
                return response
            else:
                return f"❌ No available slots on {message}."
        except Exception as e:
            return f"❌ Invalid date format. Please use YYYY-MM-DD format."

    elif message.startswith("book"):
        if not session_state.get("client_email"):
            session_state["awaiting_email_for_booking"] = message  # store message
            return "📧 Please provide your email to book this slot."

        try:
            datetime_str = message.replace("book", "").strip()
            book_slot(session_state["client_email"], datetime_str)
            try:
                send_invite(session_state["client_email"], datetime_str)
                return f"✅ Appointment booked for {datetime_str} and invite sent to {session_state['client_email']}."
            except Exception as e:
                return f"✅ Appointment booked for {datetime_str}. Email failed: {str(e)}"
        except ValueError:
            return "❌ Please use format: book 2025-07-18 10:00"
        except Exception as e:
            return f"❌ Could not book. Error: {str(e)}"

    elif re.match(r"[^@]+@[^@]+\.[^@]+", message):
        if "awaiting_email_for_booking" in session_state:
            session_state["client_email"] = message
            datetime_str = session_state.pop("awaiting_email_for_booking").replace("book", "").strip()
            book_slot(session_state["client_email"], datetime_str)
            try:
                send_invite(session_state["client_email"], datetime_str)
                return f"✅ Appointment booked for {datetime_str} and invite sent to {message}."
            except Exception as e:
                return f"✅ Appointment booked for {datetime_str}. Email failed: {str(e)}"
        else:
            session_state["client_email"] = message
            return f"✅ Got it! Your email is set to {message}."

    return "🤖 You can type:\n• 'available' to see available days\n• 'YYYY-MM-DD' to see times for a specific date\n• 'book YYYY-MM-DD HH:MM' to book a slot\n• Or provide your email to start."
