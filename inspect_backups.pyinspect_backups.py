import json

files = [
    "blog_backup.json",
    "codevault-data.json",
    "content_backup.json",
    "posts.json"
]

for filename in files:
    print("\n==========", filename, "==========")

    try:
        with open(filename, "r", encoding="utf-8-sig") as f:
            data = json.load(f)

        if isinstance(data, list):
            print("Type: List")
            print("Records:", len(data))
            if data:
                print("First record keys:", list(data[0].keys()))

        elif isinstance(data, dict):
            print("Type: Dictionary")
            print("Keys:", list(data.keys()))

    except Exception as e:
        print("ERROR:", e)