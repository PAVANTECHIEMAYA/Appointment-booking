import datetime
import os
from auth_utils import get_calendar_service
from dotenv import load_dotenv

load_dotenv()


def get_available_days():
    """Get available days for the upcoming week"""
    service = get_calendar_service()
    
    # Start from tomorrow in IST
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
    
    available_days = []
    
    for day_offset in range(1, 8):  # 1 to 7 days from tomorrow
        target_day = now + datetime.timedelta(days=day_offset)
        day_name = target_day.strftime("%A")
        date_str = target_day.strftime("%Y-%m-%d")

        # 9 AM to 5 PM in IST
        ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
        start_of_day_ist = datetime.datetime(target_day.year, target_day.month, target_day.day, 9, 0, tzinfo=ist)
        end_of_day_ist = datetime.datetime(target_day.year, target_day.month, target_day.day, 17, 0, tzinfo=ist)

        # Convert to UTC for API query
        start_of_day_utc = start_of_day_ist.astimezone(datetime.timezone.utc)
        end_of_day_utc = end_of_day_ist.astimezone(datetime.timezone.utc)

        events = service.events().list(
            calendarId='primary',
            timeMin=start_of_day_utc.isoformat(),
            timeMax=end_of_day_utc.isoformat(),
            singleEvents=True,
            orderBy='startTime'
        ).execute()

        busy_times = []
        for event in events.get('items', []):
            start = datetime.datetime.fromisoformat(event['start'].get('dateTime').replace('Z', '+00:00'))
            end = datetime.datetime.fromisoformat(event['end'].get('dateTime').replace('Z', '+00:00'))
            busy_times.append((start, end))

        # Check if any slots are available
        has_available = False
        current_ist = start_of_day_ist

        while current_ist + datetime.timedelta(hours=1) <= end_of_day_ist:
            current_utc = current_ist.astimezone(datetime.timezone.utc)
            slot_end_utc = (current_ist + datetime.timedelta(hours=1)).astimezone(datetime.timezone.utc)

            slot_free = all(
                slot_end_utc <= busy_start or current_utc >= busy_end
                for busy_start, busy_end in busy_times
            )

            if slot_free:
                has_available = True
                break

            current_ist += datetime.timedelta(hours=1)

        if has_available:
            available_days.append(f"📅 {day_name} ({date_str})")

    return available_days


def get_slots_for_date(selected_date):
    """Get available slots for a specific date"""
    service = get_calendar_service()
    
    # Parse the selected date
    target_day = datetime.datetime.strptime(selected_date, "%Y-%m-%d")
    day_name = target_day.strftime("%A")

    # 9 AM to 5 PM in IST
    ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
    start_of_day_ist = datetime.datetime(target_day.year, target_day.month, target_day.day, 9, 0, tzinfo=ist)
    end_of_day_ist = datetime.datetime(target_day.year, target_day.month, target_day.day, 17, 0, tzinfo=ist)

    # Convert to UTC for API query
    start_of_day_utc = start_of_day_ist.astimezone(datetime.timezone.utc)
    end_of_day_utc = end_of_day_ist.astimezone(datetime.timezone.utc)

    events = service.events().list(
        calendarId='primary',
        timeMin=start_of_day_utc.isoformat(),
        timeMax=end_of_day_utc.isoformat(),
        singleEvents=True,
        orderBy='startTime'
    ).execute()

    busy_times = []
    for event in events.get('items', []):
        start = datetime.datetime.fromisoformat(event['start'].get('dateTime').replace('Z', '+00:00'))
        end = datetime.datetime.fromisoformat(event['end'].get('dateTime').replace('Z', '+00:00'))
        busy_times.append((start, end))

    # Check slots in IST
    available_slots = []
    current_ist = start_of_day_ist

    while current_ist + datetime.timedelta(hours=1) <= end_of_day_ist:
        current_utc = current_ist.astimezone(datetime.timezone.utc)
        slot_end_utc = (current_ist + datetime.timedelta(hours=1)).astimezone(datetime.timezone.utc)

        slot_free = all(
            slot_end_utc <= busy_start or current_utc >= busy_end
            for busy_start, busy_end in busy_times
        )

        if slot_free:
            available_slots.append(current_ist.strftime("%H:%M"))  # return just time

        current_ist += datetime.timedelta(hours=1)

    return available_slots


def get_available_slots():
    """Legacy function - use get_available_days() instead"""
    return get_available_days()


def book_slot(client_email, datetime_str):
    service = get_calendar_service()

    # Parse time as IST
    ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
    start_dt = datetime.datetime.strptime(datetime_str, "%Y-%m-%d %H:%M").replace(tzinfo=ist)
    end_dt = start_dt + datetime.timedelta(hours=1)

    event = {
        'summary': 'Appointment Booking',
        'description': 'Booked via Smart Appointment Bot',
        'start': {
            'dateTime': start_dt.isoformat(),
            'timeZone': 'Asia/Kolkata',
        },
        'end': {
            'dateTime': end_dt.isoformat(),
            'timeZone': 'Asia/Kolkata',
        },
        'attendees': [
            {'email': client_email},
            {'email': os.getenv("EMAIL_ADDRESS")}
        ],
        'guestsCanModify': True,
        'guestsCanInviteOthers': False,
        'guestsCanSeeOtherGuests': True,
        'reminders': {
            'useDefault': True
        }
    }

    event = service.events().insert(
        calendarId='primary',
        body=event,
        sendUpdates='all'
    ).execute()

    return f"✅ Appointment booked for {datetime_str} IST.\n📅 [View Appointment]({event.get('htmlLink')})"
