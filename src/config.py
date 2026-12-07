"""إعدادات بوت مركز الشفاء الطبي."""

import os
from pathlib import Path

# مسار ملف الأسئلة الشائعة
BASE_DIR = Path(__file__).resolve().parent.parent
FAQ_FILE = BASE_DIR / "data" / "faq.json"

# إعدادات النموذج (Z.ai - GLM-4.5-Flash، متوافق مع OpenAI)
MODEL_NAME = "glm-4.5-flash"
API_BASE_URL = "https://api.z.ai/api/paas/v4"
API_KEY_ENV = "ZAI_API_KEY"

# درجة الحرارة منخفضة لمنع الاختراع
TEMPERATURE = 0.0
MAX_TOKENS = 300

# رسالة الجواب الافتراضي عند عدم وجود معلومة
UNKNOWN_ANSWER = "ما عندي معلومة عن هذا، " "تواصل معنا على {phone} " "وسيساعدك فريقنا."


def get_api_key() -> str:
    """يجلب مفتاح API من متغيرات البيئة."""
    key = os.environ.get(API_KEY_ENV, "").strip()
    if not key:
        raise RuntimeError(f"ضبط مفتاح API عبر: export {API_KEY_ENV}='your-key-here'")
    return key
