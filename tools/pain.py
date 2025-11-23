import json

def load_pain_points(path="data/pain_points.json"):
    with open(path) as f:
        return json.load(f)

def summarize_pain(pain_points):
    summary = {}
    for p in pain_points:
        for f in p["related_files"]:
            summary[f] = summary.get(f, 0) + p["hours_lost"]
    return summary
