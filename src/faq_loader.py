"""تحميل وقراءة ملف الأسئلة الشائعة."""

import json
from typing import Dict, List

from .config import FAQ_FILE


def load_faq() -> Dict:
    """يحمّل محتوى ملف FAQ بالكامل."""
    with open(FAQ_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def get_center_info(data: Dict) -> Dict[str, str]:
    """يستخرج معلومات المركز العامة."""
    return {
        "name": data["center_name"],
        "city": data["city"],
        "phone": data["contact_phone"],
    }


def get_faq_pairs(data: Dict) -> List[Dict[str, str]]:
    """يستخرج قائمة الأسئلة والأجوبة."""
    return [
        {"question": item["question"], "answer": item["answer"]} for item in data["faq"]
    ]
