from datetime import datetime

def now():
    date_format = "%Y-%m-%d %H:%M:%S"
    return datetime.now().strftime(date_format)