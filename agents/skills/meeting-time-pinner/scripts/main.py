import sys
from datetime import datetime
import pytz

def check_meeting_status(base_time_str, base_tz_name, participant_cities):
    """
    Calculates local times for participants and determines their working status.
    Logic: 
    - Working: 09:00 - 18:00
    - Warning: 17:30 - 18:00 (Less than 30 mins before EOD)
    - Off-duty: Before 09:00 or after 18:00
    """
    try:
        # 1. Setup base timezone and localize the meeting time
        base_tz = pytz.timezone(base_tz_name)
        # Expected input format: "2026-04-22 10:00"
        dt = datetime.strptime(base_time_str, "%Y-%m-%d %H:%M")
        base_dt = base_tz.localize(dt)
    except Exception as e:
        return f"Error: Invalid base time or timezone. {str(e)}"

    results = []
    
    for city_name in participant_cities:
        city_name = city_name.strip()
        try:
            # 2. Convert base time to participant's local timezone
            target_tz = pytz.timezone(city_name)
            target_dt = base_dt.astimezone(target_tz)
            
            # 3. Calculate total minutes from midnight for status logic
            hour = target_dt.hour
            minute = target_dt.minute
            total_minutes = hour * 60 + minute
            
            # Constants for 9:00 AM (540 min) and 6:00 PM (1080 min)
            WORK_START = 540
            WORK_END = 1080
            WARNING_WINDOW = 30 # Minutes before end of day
            
            # 4. Status Determination Logic
            if WORK_START <= total_minutes < WORK_END:
                if total_minutes >= (WORK_END - WARNING_WINDOW):
                    status = "⚠️ Warning: Close to End of Day"
                else:
                    status = "✅ Working"
            else:
                status = "❌ Off-duty"
            
            results.append({
                "city": city_name,
                "local_time": target_dt.strftime("%Y-%m-%d %I:%M %p"),
                "status": status
            })
        except Exception:
            results.append({"city": city_name, "local_time": "N/A", "status": "Invalid Timezone Name"})

    return results

if __name__ == "__main__":
    # Command line usage: python main.py "2026-04-22 10:00" "Europe/London" "Asia/Shanghai,America/Los_Angeles"
    if len(sys.argv) > 3:
        time_input = sys.argv[1]
        tz_input = sys.argv[2]
        cities_input = sys.argv[3].split(',')
        
        output = check_meeting_status(time_input, tz_input, cities_input)
        
        # Format output as a Markdown table for the AI agent to display
        if isinstance(output, str):
            print(output)
        else:
            print("| City / Timezone | Local Date & Time | Status |")
            print("| :--- | :--- | :--- |")
            for res in output:
                print(f"| {res['city']} | {res['local_time']} | {res['status']} |")