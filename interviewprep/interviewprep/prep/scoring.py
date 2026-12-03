"""
Answer scoring logic (keyword matching).

Ovvoru question-kum expected keywords irukkum. User answer-la ethana keyword
irukko, adha vachu score (0-100) kudukkum.
"""
import re


def evaluate(answer, keywords):
    """Returns (score_percent, matched_keywords, missed_keywords)."""
    text = (answer or "").lower()
    matched, missed = [], []
    for kw in keywords:
        # whole word / phrase match, so "id" doesn't match inside "provide"
        pattern = r"(?<!\w)" + re.escape(kw) + r"(?!\w)"
        if re.search(pattern, text):
            matched.append(kw)
        else:
            missed.append(kw)
    score = round(len(matched) / len(keywords) * 100, 1) if keywords else 0.0
    return score, matched, missed
