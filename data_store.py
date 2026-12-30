
import json
import os

FILE_NAME = "study_records.json"

def load_records():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)

def save_record(subject, duration, level):
    records = load_records()
    record = {
        "subject": subject,
        "duration": duration,
        "level": level
    }
    records.append(record)
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)
