import re
def redact(t): return re.sub(r'[\w.]+@[\w.]+','[email]',t)
def summarize(notes): return redact(notes.strip().splitlines()[0]) if notes.strip() else ''
