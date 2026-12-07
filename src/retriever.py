"""بناء السياق من الأسئلة الشائعة لتمريره للنموذج."""

from typing import Dict, List


def build_context(faq_pairs: List[Dict[str, str]]) -> str:
    """يبني نص السياق من كل أزواج الأسئلة والأجوبة.

    بما أن عدد الأسئلة 10 فقط، نمرّرها كلها في السياق
    لضمان دقة الجواب وعدم فوات أي معلومة.
    """
    lines = []
    for i, pair in enumerate(faq_pairs, start=1):
        q = pair["question"]
        a = pair["answer"]
        lines.append(f"السؤال {i}: {q}\nالجواب: {a}")
    return "\n\n".join(lines)
