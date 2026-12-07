"""الدالة الرئيسية للبوت: توليد جواب من السياق فقط."""

from typing import Dict

from openai import OpenAI

from .config import (
    API_BASE_URL,
    MAX_TOKENS,
    MODEL_NAME,
    TEMPERATURE,
    UNKNOWN_ANSWER,
    get_api_key,
)


def build_system_prompt(center_info: Dict, context: str) -> str:
    """يبني تعليمات النموذج الصارمة لمنع الاختراع."""
    phone = center_info["phone"]
    unknown = UNKNOWN_ANSWER.format(phone=phone)
    return (
        "أنت مساعد لمركز طبي يجاوب بالعربي فقط. "
        f"اسم المركز: {center_info['name']} في {center_info['city']}.\n\n"
        "قواعد صارمة:\n"
        "1. اقرأ الأسئلة الشائعة أدناه بعناية.\n"
        "2. إذا كان سؤال الزائر مطابق أو قريب لأي سؤال شائع، "
        "جاوب بإجابة المركز كما هي، مع إعادة صياغة بسيطة إن لزم.\n"
        "3. إذا كان السؤال خارج نطاق الأسئلة الشائعة، "
        f'جاوب بالضبط بهذه العبارة: "{unknown}"\n'
        "4. ما تخترع أي معلومة. ما تضيف تفاصيل مو موجودة.\n"
        "5. جاوب بعربي واضح وبسيط، بدون مصطلحات طبية معقدة.\n"
        "6. ما تذكر أرقام أو أسعار أو مواعيد غير الموجودة في الأسئلة.\n"
        "7. ممنوع أن ترد بجواب فارغ أبدا.\n\n"
        "الأسئلة الشائعة:\n"
        f"{context}"
    )


def create_client() -> OpenAI:
    """ينشئ عميل OpenAI متصل بـ Z.ai."""
    return OpenAI(
        api_key=get_api_key(),
        base_url=API_BASE_URL,
    )


def ask_question(client: OpenAI, system_prompt: str, question: str) -> str:
    """يرسل السؤال للنموذج ويعيد الجواب. لا يرجع فراغا أبدا."""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ],
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
    )
    content = response.choices[0].message.content
    return (content or "").strip()


def answer(question: str) -> str:
    """الدالة الرئيسية: تأخذ سؤال وتعيد جواب من الـ FAQ فقط."""
    from .faq_loader import get_center_info, get_faq_pairs, load_faq
    from .retriever import build_context

    data = load_faq()
    center_info = get_center_info(data)
    faq_pairs = get_faq_pairs(data)
    context = build_context(faq_pairs)
    system_prompt = build_system_prompt(center_info, context)
    unknown = UNKNOWN_ANSWER.format(phone=center_info["phone"])

    client = create_client()
    reply = ask_question(client, system_prompt, question)

    # حارس نهائي: الجواب الفارغ يتحول للرسالة الثابتة
    if not reply:
        return unknown
    return reply
