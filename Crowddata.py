import pandas as pd
import os

# ===== FOLDER PATHS =====
INPUT_FOLDER = r"C:\LatLongFilter\input_files"
OUTPUT_FOLDER = r"C:\LatLongFilter\output_files"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ===== COORDINATE RANGE =====
LAT_MIN = 50.169932
LAT_MAX = 57.859100
LON_MIN = -6.123098
LON_MAX = 1.360658

files = [f for f in os.listdir(INPUT_FOLDER) if f.lower().endswith(".xlsx")]
total_files = len(files)
matched_files = 0

for index, file in enumerate(files, start=1):
    input_path = os.path.join(INPUT_FOLDER, file)

    try:
        df = pd.read_excel(input_path)

        # ✅ EXACT COLUMN NAMES
        filtered_df = df[
            (df["Latitude"] >= LAT_MIN) &
            (df["Latitude"] <= LAT_MAX) &
            (df["Longitude"] >= LON_MIN) &
            (df["Longitude"] <= LON_MAX)
        ]

        if not filtered_df.empty:
            matched_files += 1
            output_path = os.path.join(OUTPUT_FOLDER, file)
            filtered_df.to_excel(output_path, index=False)

        # 🔹 LIVE PROGRESS
        print(f"Checked {index} / {total_files} files")

    except Exception as e:
        print(f"❌ Error in {file}: {e}")

print("=================================")
print(f"✅ Total files checked : {total_files}")
print(f"📍 Files with matches : {matched_files}")
print("🎉 Processing completed")
