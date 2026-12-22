import json

with open("codevault_backup.json", "r", encoding="utf-8") as file:
    data = json.load(file)

excluded_models = {
    "admin.logentry",
    "sessions.session",
}

clean_data = [
    item for item in data
    if item["model"] not in excluded_models
]

with open("codevault_restore.json", "w", encoding="utf-8") as file:
    json.dump(clean_data, file, indent=2, ensure_ascii=False)

print(f"Backup prepared successfully: {len(clean_data)} records")