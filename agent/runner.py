import json
from tools.churn import load_commits, compute_churn
from tools.pain import load_pain_points, summarize_pain
from llm.generate import llm

def run_agent():
    commits = load_commits()
    churn = compute_churn(commits)

    pain_points = load_pain_points()
    pain_summary = summarize_pain(pain_points)

    # Determine top candidate file
    top_file = max(churn, key=lambda f: churn[f] + pain_summary.get(f,0))

    prompt = f"""
You are a local coding assistant.
Top candidate for refactor: {top_file}
Touched {churn[top_file]} times, pain points total {pain_summary.get(top_file,0)} hours.
Return only a single valid JSON with these fields:
- action: one of "REFACTOR", "PROCESS_IMPROVEMENT", "NEW_TOOL"
- target: file name
- content: short justification

DO NOT include markdown, extra text or code blocks. ONLY JSON!
"""
    suggestion = llm(prompt)
    try:
        suggestion_json = json.loads(suggestion)
    except json.JSONDecodeError:
        suggestion_json = {"error": suggestion}
    print(json.dumps(suggestion_json, indent=2))

if __name__ == "__main__":
    run_agent()
