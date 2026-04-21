import os
import json
from datetime import datetime

def create_index(folder_path, output_path="data/index.json"):
    index_data = []

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            full_path = os.path.join(root, file)

            try:
                stats = os.stat(full_path)

                index_data.append({
                    "name": file,
                    "path": full_path,
                    "size": stats.st_size,
                    "modified": datetime.fromtimestamp(stats.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
                })

            except Exception:
                continue

    os.makedirs("data", exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(index_data, f, indent=4)

    return len(index_data)