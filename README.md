# Meeting Time Pinner - Reusable AI Skill

## Overview
**Meeting Time Pinner** is a reusable AI skill designed to solve the common problem of AI models "hallucinating" or miscalculating global time offsets, especially during **Daylight Saving Time (DST)** transitions. 

While LLMs are great at prose, they often fail at deterministic date/time math. This skill offloads the precision work to a Python script using the `pytz` library, ensuring that meeting participants' local times and working statuses are 100% accurate.

## Why this Skill? (Load-bearing Script)
Prose alone is insufficient for this task because:
1. **DST Complexity**: Timezone offsets change throughout the year. AI models often use outdated or static offsets.
2. **Deterministic Logic**: This skill applies a strict rule (9 AM - 6 PM working hours) and identifies a "Warning" state for meetings starting within 30 minutes of the end-of-day—a level of detail that requires reliable calculation.

## How to Use
In a supported Agent environment (e.g., Claude Code, Codex, or VS Code Copilot Agent), simply describe your meeting needs:
- *"Schedule a sync for London, New York, and Shanghai at 10 AM London time tomorrow."*
- *"Check if a meeting at 3 PM NYC time works for my team in Tokyo."*

The Agent will automatically detect the `.agents/skills/meeting-time-pinner` folder, read the `SKILL.md` instructions, and execute the Python script.

## The Script (`scripts/main.py`)
The script performs the following:
- Localizes the base meeting time.
- Converts it to each participant's specific IANA timezone.
- Categorizes the status: 
    - ✅ **Working**: Within 09:00 - 18:00.
    - ⚠️ **Warning**: Within 30 minutes of 18:00.
    - ❌ **Off-duty**: Outside office hours.

## Demo Video

https://youtu.be/7a35zTlwZ_Y


## Success & Limitations
- **What worked well**: The Agent successfully switches from "conversational mode" to "tool-execution mode" once it sees the city list, providing a structured Markdown table.
- **Limitations**: Currently requires valid IANA timezone names (e.g., "Asia/Shanghai"). Future iterations could include a fuzzy-search for city names.