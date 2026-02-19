import requests
import time
from datetime import datetime, time as dtime
import pytz

# ================= CONFIG =================
LOGIN_URL = "https://rdtest.rantcell.com/service/api/get_token"
RUN_TEST_URL = "https://rdtest.rantcell.com/service/api/remote_test/run"

EMAIL = "chiranjeevi@megrontech.in"
PASSWORD = "Chiru67807@"

RUN_INTERVAL = 15  # seconds
IST = pytz.timezone("Asia/Kolkata")

START_TIME = dtime(9, 0)   # 09:00 AM IST
END_TIME = dtime(18, 0)   # 06:00 PM IST
# =========================================

def get_token():
    response = requests.post(
        LOGIN_URL,
        json={
            "email": EMAIL,
            "password": PASSWORD
        },
        timeout=10
    )
    response.raise_for_status()
    return response.json()["token"]


def run_test(token):
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    payload = {
        "email": EMAIL,
        "group_id": "Bexcat_chiranjeevi@megrontech.in",
        "campaign_name": "PingTest",
        "config": {
            "PingTest": {
                "host": "139.84.139.47",
                "packet_size": 34
            }
        }
    }

    return requests.post(
        RUN_TEST_URL,
        headers=headers,
        json=payload,
        timeout=10
    )


# ========== SCRIPT START ==========
print("Automation started | Runs daily from 9:00 AM to 6:00 PM IST")

token = None

while True:
    current_time = datetime.now(IST).time()

    # Check working hours
    if START_TIME <= current_time <= END_TIME:
        try:
            # Fetch token only once or when expired
            if not token:
                token = get_token()
                print(datetime.now(IST), "Token generated successfully")

            response = run_test(token)
            print(datetime.now(IST), "Run status:", response.status_code)

            # Token expired or invalid
            if response.status_code in (401, 403):
                print("Token expired. Re-authenticating...")
                token = None

        except Exception as e:
            print("Error:", e)
            token = None  # force token refresh next run

        time.sleep(RUN_INTERVAL)

    else:
        # Outside working hours
