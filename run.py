#!/usr/bin/env python3
"""نقطة الدخول: بوت مركز الشفاء الطبي من سطر الأوامر.

الاستخدام:
    export ZAI_API_KEY='your-key-here'
    python run.py
    python run.py --question "متى تفتحون؟"
"""

import argparse
import sys

from src import answer, format_report


def main() -> int:
    parser = argparse.ArgumentParser(
        description="بوت مركز الشفاء الطبي - يجاوب من الأسئلة الشائعة فقط",
    )
    parser.add_argument(
        "--question",
        "-q",
        help="سؤال مباشر (بدون هذا الخيار يدخل في وضع المحادثة)",
    )
    parser.add_argument(
        "--cost",
        action="store_true",
        help="عرض تكلفة 1000 سؤال فقط",
    )
    args = parser.parse_args()

    if args.cost:
        print(format_report())
        return 0

    if args.question:
        reply = answer(args.question)
        print(reply)
        return 0

    # وضع المحادثة التفاعلية
    print("بوت مركز الشفاء الطبي")
    print("اكتب 'خروج' للإنهاء.\n")
    while True:
        try:
            question = input("السؤال: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nمع السلامة.")
            break
        if question in ("خروج", "exit", "quit"):
            print("مع السلامة.")
            break
        if not question:
            continue
        reply = answer(question)
        print(f"\nالجواب: {reply}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
