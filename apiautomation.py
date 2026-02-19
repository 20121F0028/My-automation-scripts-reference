import requests
import schedule
import time
import pandas as pd
import os
from datetime import datetime

# --- API Endpoints ---
LOGIN_URL = "https://rdtest.rantcell.com/service/api/get_token"
RUN_TEST_URL = "https://rdtest.rantcell.com/service/api/remote_test/run"
STATUS_URL = "https://rdtest.rantcell.com/service/api/remote_test/status"
CAMPAIGN_RESULT_URL = "https://rdtest.rantcell.com/service/api/campaign/result_by_id"

# --- Login Credentials ---
CREDENTIALS = {
    "email": "testu321@gmail.com",
    "password": "m",
            "screenshotrequired": "True",
            "checkkeyword": "RAILWAYS"
        }
    }
}
def find_app_version(obj):
    if isinstance(obj, dict):
        for key, value in obj.items():
            if key.lower() == "appversion":
                return value
            elif isinstance(value, (dict, list)):
                result = find_app_version(value)
                if result:
                    return result
    elif isinstance(obj, list):
        for item in obj:
            result = find_app_version(item)
            if result:
                return result
    return None

def get_campaign_result(token, campaign_id):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    payload = {
        "email": "btsupport@rantcell.com",
        "campaign_id": campaign_id
    }

    try:
        print("Waiting 1 minute before fetching campaign result...")
        time.sleep(60)

        response = requests.post(CAMPAIGN_RESULT_URL, json=payload, headers=headers)
        print("\n[Campaign Result by ID]")
        print("Status Code:", response.status_code)
        data = response.json()
        print("Full Response:", data)

        # Flatten data and add timestamp
        df = pd.json_normalize(data, sep='_')
        df["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Append to master log file
        log_file = "campaign_log.xlsx"
        if not os.path.exists(log_file):
            df.to_excel(log_file, index=False)
            print(f"✅ New Excel file created: {log_file}")
        else:
            existing_df = pd.read_excel(log_file)
            combined_df = pd.concat([existing_df, df], ignore_index=True)
            combined_df.to_excel(log_file, index=False)
            print(f"📌 Appended result to {log_file}")

        # Check AppVersion
        expected_version = "7.9.121"
        found_version = find_app_version(data)

        if found_version:
            print("Found AppVersion:", found_version)
            if found_version == expected_version:
                print("✅ AppVersion is correct.")
            else:
                print(f"❌ AppVersion mismatch: found {found_version} instead of {expected_version}")
        else:
            print("⚠️ AppVersion not found in response.")

    except Exception as e:
        print("Error fetching campaign result:", e)

def check_test_status(token, queue_id):
    headers = {
        "Authorization": f"Bearer {token}"
    }
    status_payload = {
        "email": "btsupport@rantcell.com",
        "queue_id": queue_id
    }

    try:
        response = requests.post(STATUS_URL, json=status_payload, headers=headers)
        print("\n[Remote Test Status]")
        print("Status Code:", response.status_code)
        data = response.json()
        print("Response:", data)

        campaign_id = None
        responses_list = data.get("responses")
        if responses_list and isinstance(responses_list, list) and len(responses_list) > 0:
            campaign_id = responses_list[0].get("campaign_id")

        if campaign_id:
            get_campaign_result(token, campaign_id)
        else:
            print("No campaign_id found in remote test status response.")
    except Exception as e:
        print("Error checking remote test status:", e)

def run_remote_test(token):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    try:
        response = requests.post(RUN_TEST_URL, json=REMOTE_TEST_PAYLOAD, headers=headers)
        print("\n[Remote Test]")
        print("Status Code:", response.status_code)
        data = response.json()
        print("Response:", data)

        queue_id = data.get("queue_id") or data.get("unique_queue_id")

        if queue_id:
            print("Waiting 1 minute before checking test status...")
            time.sleep(60)
            check_test_status(token, queue_id)
        else:
            print("No queue_id found in remote test response.")
    except Exception as e:
        print("Error running remote test:", e)

def get_token_and_run_all():
    try:
        response = requests.post(LOGIN_URL, json=CREDENTIALS)
        print("\n[Token Request]")
        print("Status Code:", response.status_code)
        data = response.json()
        print("Response:", data)

        token = data.get("token")
        if token:
            run_remote_test(token)
        else:
            print("No token found in token response.")
    except Exception as e:
        print("Error during token request:", e)

def export_excel_backup():
    try:
        base_file = "campaign_log.xlsx"
        if os.path.exists(base_file):
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
            backup_file = f"campaign_backup_{timestamp}.xlsx"
            df = pd.read_excel(base_file)
            df.to_excel(backup_file, index=False)
            print(f"📦 Exported 6-hour backup: {backup_file}")
        else:
            print("⚠️ No data to back up yet.")
    except Exception as e:
        print("Error during export:", e)

# Run immediately once
get_token_and_run_all()

# Schedule jobs
schedule.every(2).minutes.do(get_token_and_run_all)
schedule.every(6).hours.do(export_excel_backup)

print("\nScheduler started. Running every 2 minutes for test and every 6 hours for backup.")
while True:
    schedule.run_pending()
    time.sleep(1)