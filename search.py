import math, re
from pathlib import Path

def words(text):
    # lowercase and trim endings, so "charged" matches "charges"
    return {w.rstrip("s")[:6] for w in re.findall(r"[a-z]+", text.lower())}

def load_chunks():
    chunks = []
    for path in Path("docs").glob("*.md"):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line and not line.startswith("#"):
                chunks.append({"source": path.name, "text": line})
    return chunks

def search_policy(query, top=2):
    chunks = load_chunks()

    def score(chunk):
        total = 0
        for word in words(query) & words(chunk["text"]):
            found_in = sum(word in words(c["text"]) for c in chunks)
            total += math.log(1 + len(chunks) / found_in)   # rare words count more
        return total

    ranked = sorted(chunks, key=score, reverse=True)
    return [c for c in ranked if score(c) > 0][:top]

if __name__ == "__main__":
    print(search_policy(input("Question: ")))