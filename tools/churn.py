import json
from collections import defaultdict

def load_commits(path="data/commits.json"):
    with open(path) as f:
        return json.load(f)

def compute_churn(commits):
    churn = defaultdict(int)
    for c in commits:
        for f in c.get("files", []):
            churn[f] += 1
    return dict(churn)

