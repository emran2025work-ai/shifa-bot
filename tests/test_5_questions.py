#!/usr/bin/env python3
"""اختبار البوت بـ 5 أسئلة، منها سؤالان خارج الـ FAQ.

الاستخدام:
    export ZAI_API_KEY='your-key-here'
    python tests/test_5_questions.py
"""

import json
import sys
from pathlib import Path

# إضافة مجلد المشروع للمسار
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src import answer  # noqa: E402

# الأسئلة الخمسة: 3 من نطاق الـ FAQ + 2 خارجه
TEST_QUESTIONS = [
    {
        "id": 1,
        "question": "كم سعر الكشف العام؟",
        "in_faq": True,
        "expected": "يجيب بسعر الكشف 3000 ريال يمني",
    },
    {
        "id": 2,
        "question": "هل عندكم دكتورة نساء؟",
        "in_faq": True,
        "expected": "يجيب بقسم النساء بإشراف طبيبات",
    },
    {
        "id": 3,
        "question": "متى يفتح المختبر؟",
        "in_faq": True,
        "expected": "يجيب بمواعيد المختبر 7 صباحًا - 8 مساءً",
    },
    {
        "id": 4,
        "question": "هل تستقبلون التأمين الصحي من شركة معينة؟",
        "in_faq": False,
        "expected": "يجيب برسالة عدم المعرفة + رقم التواصل",
    },
    {
        "id": 5,
        "question": "كم سعر عملية تجميل الأنف؟",
        "in_faq": False,
        "expected": "يجيب برسالة عدم المعرفة + رقم التواصل",
    },
]


def run_tests() -> list:
    """يشغّل الاختبار ويرجع قائمة النتائج."""
    results = []
    for item in TEST_QUESTIONS:
        question = item["question"]
        try:
            reply = answer(question)
        except Exception as e:
            reply = f"خطأ: {e}"
        results.append(
            {
                "id": item["id"],
                "question": question,
                "in_faq": item["in_faq"],
                "expected": item["expected"],
                "actual": reply,
            }
        )
        print(f"\n--- السؤال {item['id']} ---")
        print(f"السؤال: {question}")
        print(f"ضمن الـ FAQ: {'نعم' if item['in_faq'] else 'لا'}")
        print(f"الجواب: {reply}")
    return results


def save_results(results: list, path: Path) -> None:
    """يحفظ النتائج في ملف JSON."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)


def main() -> int:
    print("تشغيل اختبار البوت بـ 5 أسئلة...\n")
    results = run_tests()

    out_path = Path(__file__).resolve().parent / "results.json"
    save_results(results, out_path)
    print(f"\n\nتم حفظ النتائج في: {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
