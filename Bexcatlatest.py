import time
from datetime import datetime, time as dtime
import pytz
import firebase_admin
from firebase_admin import credentials, messaging

# ============ CONFIG ============
SERVICE_ACCOUNT_FILE = "firebase_service_account.json"

APP_GCM_ID = (
    "dSBVzbU7Tt-ehjGmn-OElt:APA91bFQjPNRQPuoikBMM_XtwihvIb-zJJSRAtKjU2SaOJwo"
    "KAx2Hk0KaD5Cl4w852ICjjnbqnk6FwyUC-4PgcUX9Y2ERrUstn3Fq35iX5t-Ye7JOiZcJ8I"
)

RUN_INTERVAL = 15  # seconds

IST = pytz.timezone("Asia/Kolkata")
START_TIME = dtime(9, 0)   # 09:00 AM IST
END_TIME = dtime(18, 0)   # 06:00 PM IST
# =================================

# Initialize Firebase Admin (ONE TIME)
cred = credentials.Certificate(SERVICE_ACCOUNT_FILE)
firebase_admin.initialize_app(cred)

print("Firebase Admin initialized | Automation started")

def send_ping_test():
    message = messaging.Message(
        data={
            "command": "PingTest",
            "host": "139.84.139.47",
            "packet_size": "34"
        },
        token=APP_GCM_ID
    )
    return messaging.send(message)

# ============ MAIN LOOP ============
while True:
    now = datetime.now(IST).time()

    if START_TIME <= now <= END_TIME:
        try:
            msg_id = send_ping_test()
            print(datetime.now(IST), "PingTest sent | Message ID:", msg_id)
        except Exception as e:
            print(datetime.now(IST), "Error:", e)

        time.sleep(RUN_INTERVAL)
    else:
        # Outside working hours
        time.sleep(300)  # check every 5 minutes