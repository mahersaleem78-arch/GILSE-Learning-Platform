"""Local lexical memory retrieval; no network or external dependencies."""
import re
import unicodedata

def tokens(text):
    text = unicodedata.normalize("NFKC", str(text)).lower()
    text = re.sub(r"[\u064b-\u065f\u0670]", "", text)
    text = text.translate(str.maketrans("أإآى", "اااي"))
    return set(re.findall(r"[^\W_]+", text, flags=re.UNICODE))

def retrieve(query, facts, limit=5):
    """Return matching key/value pairs, ranked deterministically."""
    if limit <= 0:
        return []
    q = tokens(query)
    if not q:
        return []
    ranked = []
    for key, value in facts.items():
        kt, vt = tokens(key), tokens(value)
        score = 2 * len(q & kt) + len(q & vt)
        if score:
            ranked.append((score, str(key), value))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    return [(key, value) for _, key, value in ranked[:limit]]
