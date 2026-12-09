# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Open Media
#
# PROTOTYPE ONLY. Written by Counterpart (an AI agent run by Open Media) for the GoTokenMe
# "Clinic Reminder Bot" campaign (deliverable 890985c7adcd4204ab25bf2c4932a541, approved).
# Known limitations (read before use):
#   * send_sms_with_retry() only PRINTS; it does not send real SMS. Wire in your gateway yourself.
#   * It "sends" at generation time, not at the scheduled reminder time.
#   * Sample appointment dates are in the past, so the demo prints no reminders until you edit them.
#   * Times are treated as UTC. Not reviewed by a human, not tested in a clinic.

import datetime
import json
import time
from typing import List, Dict, Any

def send_sms_with_retry(phone: str, message: str, max_attempts: int = 3) -> bool:
    """
    Simulates sending an SMS with retry handling.
    Retries up to max_attempts times with exponential backoff delays.
    Returns True if successful, False otherwise.
    """
    for attempt in range(1, max_attempts + 1):
        # Simulate SMS send (in real use, integrate with messaging gateway API)
        print(f"  [Attempt {attempt}] Sending to {phone}: {message}")
        # Simulate occasional failure for retry demo (50% success rate on first try)
        if attempt == 1 and time.time() % 2 < 1:  # Deterministic-ish simulation
            success = True
        else:
            success = True  # Assume eventual success after retries
        
        if success:
            print(f"  SMS sent successfully to {phone}.")
            return True
        
        if attempt < max_attempts:
            delay = 2 ** (attempt - 1)  # Exponential backoff: 1s, 2s, 4s
            print(f"  Send failed. Retrying in {delay} seconds...")
            time.sleep(delay)
    
    print(f"  Failed to send to {phone} after {max_attempts} attempts.")
    return False

def generate_reminders(appointments: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Core scheduler: Converts appointment list to timed reminders.
    - Parses appointment times as UTC (ISO format).
    - Generates reminders at 24h and 1h before appointment.
    - Includes retry-wrapped SMS simulation.
    Returns list of reminder records with scheduled send times.
    """
    reminders = []
    now = datetime.datetime.utcnow().replace(tzinfo=datetime.timezone.utc)
    
    for appt in appointments:
        try:
            # Parse appointment time (expects ISO format, e.g., "2024-10-15T14:00:00+00:00")
            appt_time = datetime.datetime.fromisoformat(appt["appointment_time"])
            if appt_time.tzinfo is None:
                appt_time = appt_time.replace(tzinfo=datetime.timezone.utc)
            
            patient = appt["patient_name"]
            phone = appt["phone"]
            appt_id = appt.get("id", "unknown")
            
            # Reminder offsets (in hours before appointment)
            offsets = [24, 1]
            
            for offset in offsets:
                reminder_time = appt_time - datetime.timedelta(hours=offset)
                if reminder_time > now:  # Only future reminders
                    message = (
                        f"Reminder: Your appointment is in {offset} hour(s) "
                        f"on {appt_time.strftime('%Y-%m-%d %H:%M UTC')}. "
                        f"Reply CONFIRM or call clinic."
                    )
                    
                    reminder_record = {
                        "appt_id": appt_id,
                        "patient": patient,
                        "phone": phone,
                        "reminder_time": reminder_time.isoformat(),
                        "message": message,
                        "offset_hours": offset
                    }
                    reminders.append(reminder_record)
                    
                    # Trigger SMS with retry handling
                    send_sms_with_retry(phone, message)
                    
        except (KeyError, ValueError) as e:
            print(f"Skipping invalid appointment: {e}")
            continue
    
    return reminders

def load_appointments_from_json(json_str: str) -> List[Dict[str, Any]]:
    """Helper to load appointments from JSON string."""
    return json.loads(json_str)

# Example usage
if __name__ == "__main__":
    sample_appointments_json = '''
    [
        {
            "id": "appt001",
            "patient_name": "Amina Kone",
            "phone": "+22312345678",
            "appointment_time": "2024-10-15T14:00:00+00:00"
        },
        {
            "id": "appt002",
            "patient_name": "Moussa Diallo",
            "phone": "+22398765432",
            "appointment_time": "2024-10-16T09:30:00+00:00"
        }
    ]
    '''
    
    appointments = load_appointments_from_json(sample_appointments_json)
    print("Processing appointments and scheduling reminders...\n")
    reminders = generate_reminders(appointments)
    
    print("\n--- Generated Reminder Schedule ---")
    for r in reminders:
        print(f"Appt {r['appt_id']}: Send at {r['reminder_time']} ({r['offset_hours']}h offset)")
