# core/session.py
sessions = {}

def track_session(user: str):
    if user not in sessions:
        sessions[user] = {"count": 0}
    sessions[user]["count"] += 1