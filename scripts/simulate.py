import random
import time
import requests
from datetime import datetime, timedelta

BASE_URL = "http://127.0.0.1:5000"
NUM_USERS = 1000

SOURCES = ["google", "facebook", "linkedin", "twitter"]
DEVICES = ["mobile", "desktop"]

FUNNEL = [
    "signup",
    "page_view",
    "add_to_cart",
    "purchase"
]

DROP_OFF = {
    "signup": 0.0,
    "page_view": 0.2,
    "add_to_cart": 0.4,
    "purchase": 0.6
}

# Realistic delay ranges (minutes)
DELAYS = {
    "page_view": (1, 10),
    "add_to_cart": (5, 30),
    "purchase": (10, 120)
}


def create_user():
    payload = {
        "source": random.choice(SOURCES),
        "device": random.choice(DEVICES)
    }
    r = requests.post(f"{BASE_URL}/users", json=payload)
    r.raise_for_status()
    return r.json()["user_id"]


def send_event(user_id, event_name, event_time):
    payload = {
        "user_id": user_id,
        "event_name": event_name,
        "event_time": event_time.isoformat()
    }
    r = requests.post(f"{BASE_URL}/events", json=payload)
    r.raise_for_status()


def run():
    print(f"Generating {NUM_USERS} users with realistic delays...\n")

    for i in range(NUM_USERS):
        user_id = create_user()

        current_time = datetime.utcnow()

        for step in FUNNEL:
            if random.random() < DROP_OFF[step]:
                break

            # Add delay except signup
            if step != "signup":
                delay_min, delay_max = DELAYS[step]
                delay = random.randint(delay_min, delay_max)
                current_time += timedelta(minutes=delay)

            send_event(user_id, step, current_time)

        if i % 100 == 0:
            print(f"{i} users processed")

    print("\n Data generation complete")


if __name__ == "__main__":
    run()
