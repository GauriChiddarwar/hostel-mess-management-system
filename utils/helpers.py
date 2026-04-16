# utils/helpers.py
import requests
from datetime import datetime


def get_daily_quote():
    """
    Fetches a daily motivational quote from a public API
    """
    try:
        response = requests.get("https://dummyjson.com/quotes", timeout=5)
        if response.status_code == 200:
            data = response.json()
            return f"{data['content']} — {data['author']}"
        else:
            return "Have a great day! "
    except Exception as e:
        print(f"Error fetching quote: {e}")
        return "Have a great day! "
    



def get_current_time():
    """
    Fetch current date and time from WorldTimeAPI.
    If API fails, fallback to local server time.
    """
    try:
        url = "https://time.now/developer/api/timezone/Asia/Kolkata" 
        response = requests.get(url, timeout=5)  
        if response.status_code == 200:
            data = response.json()
            datetime_str = data.get('datetime', '')
            if datetime_str:
                date, time = datetime_str.split('T')
                time = time.split('.')[0]  
                return f"{date} {time}"
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        print(f"Error fetching time from API: {e}")
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")