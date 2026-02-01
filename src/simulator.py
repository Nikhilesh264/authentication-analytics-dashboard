import random
import pandas as pd
import os
from datetime import datetime, timedelta


NUM_ROWS = 15000
NUM_USERS = 500


def random_ip():
    return ".".join(str(random.randint(1, 255)) for _ in range(4))


def generate_logs():

    users = [f"user_{i}" for i in range(NUM_USERS)]
    devices = ["mobile", "desktop", "tablet"]
    locations = ["India", "USA", "UK", "Canada", "Germany"]

    rows = []

    start_time = datetime.now() - timedelta(days=7)

    for _ in range(NUM_ROWS):

        user = random.choice(users)

        timestamp = start_time + timedelta(
            seconds=random.randint(0, 7 * 24 * 3600)
        )

        attempt = random.randint(1, 4)
        success = 1 if random.random() < 0.75 else 0
        verification_time = round(random.uniform(2, 40), 2)
        expired = 1 if verification_time > 30 else 0

        rows.append([
            user,
            timestamp,
            attempt,
            success,
            verification_time,
            random.choice(devices),
            random_ip(),
            random.choice(locations),
            expired
        ])

    df = pd.DataFrame(rows, columns=[
        "user_id",
        "timestamp",
        "attempt_number",
        "success",
        "verification_time",
        "device",
        "ip_address",
        "location",
        "expired"
    ])

    # SAFE PATH (never breaks)
    base_dir = os.path.dirname(os.path.dirname(__file__))
    output_path = os.path.join(base_dir, "data", "raw_logs.csv")

    df.to_csv(output_path, index=False)

    print("Dataset generated → data/raw_logs.csv")


if __name__ == "__main__":
    generate_logs()
