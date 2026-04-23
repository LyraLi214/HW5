---
name: meeting-time-pinner
description: Precisely calculates cross-timezone meeting times and validates if participants are within working hours. Handles Daylight Saving Time (DST) offsets and identifies conflicts near the end of the work day.
---

# meeting-time-pinner

## Activation Logic
Activate this skill when the user wants to:
- "Schedule a meeting between [City A] and [City B]"
- "Check what time [Local Time] in [City X] corresponds to in [City Y]"
- "Verify if a specific time works for a global team"
- "Coordinate a sync across multiple time zones"

## Expected Inputs
1. **base_time**: The anchor time in "YYYY-MM-DD HH:MM" format.
2. **base_tz**: The IANA timezone name of the meeting organizer (e.g., "America/New_York", "Europe/London").
3. **participants**: A comma-separated list of IANA timezone names or major cities for all attendees (e.g., "Asia/Shanghai, Europe/Paris").

## Instructions
1. Parse the user's request to extract the base date, time, and the list of involved cities.
2. If a city name is ambiguous, use the most likely IANA timezone string (e.g., "London" -> "Europe/London").
3. Call the Python script located at `scripts/main.py`.
   - Command: `python scripts/main.py "[base_time]" "[base_tz]" "[participants]"`
4. Present the resulting Markdown table to the user.
5. **Critically Analyze Results**: 
   - If any participant's status is "❌ Off-duty", suggest alternative times.
   - If a status shows "⚠️ Warning", mention that the meeting might be cut short as someone is about to leave.

## Limitations
- Default business hours are defined as 09:00 (9 AM) to 18:00 (6 PM).
- It does not automatically check calendar availability, only timezone-based working hours.
- Requires valid IANA timezone names to function correctly.