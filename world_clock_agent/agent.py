from google.adk.agents.llm_agent import Agent
from zoneinfo import ZoneInfo,ZoneInfoNotFoundError
from datetime import datetime
from google.genai import types

def get_current_time(timezone:str)-> dict:
    """Get the current date and time in a given time zone.
    
    Use this whenever the user asks what time or date it is somewhere.
    
    Args:
        timezone: An IANA time zone name, e.g. "Asia/Kolkata",
            "America/New_York" or "Europe/London".
            
    Returns:
        A dict with "status" ("success" or "error").
        On success it also has 
        "timezone","date","time" and "weekday".On error it has "error_message"."""
        
    try:
            now=datetime.now(ZoneInfo(timezone))
            
    except ZoneInfoNotFoundError:
            return{
            "status":"error",
            "error_message":f"Unknown time zone '{timezone}'.Use an IANA name like 'Asia/Kolkata'."
        }
        
    return{
            "status":"sucess",
            "timezone":timezone,
            "date":now.strftime("%Y-%m-%d"),
            "time":now.strftime("%H:%M"),
            "weekday":now.strftime("%A"),
        }






root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction=("Answer user questions with short and precise answers. "
    "Whenever a user asks about the current date, time, or "
    "day of the week, always call the get_current_time tool. "
    "Never guess the current date or time. "
    "If the tool fails, report the error."),
    tools=[get_current_time],
    generate_content_config=types.GenerateContentConfig(
        max_output_tokens=250,  # Hard limit on output tokens
        temperature=0.2,        # Lower randomness keeps answers focused
    ),
)
