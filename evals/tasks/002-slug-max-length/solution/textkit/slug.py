"""URL slugs for post titles."""
import re
import unicodedata
from typing import Optional


def slugify(title: str, max_length: Optional[int] = None) -> str:
    text = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    words = re.findall(r"[a-z0-9]+", text.lower())
    if max_length is None:
        return "-".join(words)
    if max_length < 1:
        raise ValueError("max_length must be at least 1")
    out = ""
    for word in words:
        candidate = word if not out else out + "-" + word
        if len(candidate) > max_length:
            break
        out = candidate
    return out or words[0][:max_length] if words else ""
