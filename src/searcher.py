import json

def load_index(path="data/index.json"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def search_files(query, data):
    if not query:
        return data

    query = query.lower()

    results = [
        item for item in data
        if query in item["name"].lower()
    ]

    return results