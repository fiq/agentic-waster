import subprocess

def llm(prompt, model="llama3.1:8b"):
    """Call local Ollama model"""
    out = subprocess.check_output(
        ["ollama", "run", model],
        input=prompt.encode("utf-8")
    )
    return out.decode().strip()
