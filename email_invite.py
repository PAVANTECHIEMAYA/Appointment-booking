import os
from dotenv import load_dotenv
from auth_utils import get_gmail_service
from email.mime.text import MIMEText
import base64

load_dotenv()

def send_invite(to_email, slot_time):
    service = get_gmail_service()
    host_email = os.getenv("EMAIL_ADDRESS")

    if not host_email:
        raise ValueError("EMAIL_ADDRESS must be set in environment variables.")

    # Single email to client with all information
    client_msg = MIMEText(f"""
Dear Client,

🎉 Your appointment has been successfully booked!

📅 Date & Time: {slot_time}
📍 Location: [Your Office/Online]
📧 Contact: {host_email}
📋 Status: Confirmed

✅ Calendar Event: A calendar invitation has been sent to your email. Please accept it to add to your calendar.

🤔 Please confirm:
- Reply "YES" to confirm this appointment
- Reply "NO" if you need to cancel
- Reply "RESCHEDULE" if you need a different time

We're looking forward to meeting you!

Best regards,
Your Appointment Team
""")
    client_msg['Subject'] = f"✅ Appointment Confirmed - {slot_time}"
    client_msg['From'] = host_email
    client_msg['To'] = to_email

    # Send single email to client
    raw_message = base64.urlsafe_b64encode(client_msg.as_bytes()).decode()
    service.users().messages().send(
        userId='me',
        body={'raw': raw_message}
    ).execute()
