from datetime import datetime


def getToday() -> str:
    return datetime.now().strftime("%Y-%m-%d")