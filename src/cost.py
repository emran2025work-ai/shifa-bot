"""حساب التكلفة التقريبية لكل 1000 سؤال."""

# أسعار Z.ai الرسمية (المصدر: https://docs.z.ai/guides/overview/pricing)
# النموذج المختار: GLM-4.5-Flash — مجاني تمامًا (إدخال وإخراج)
PRICE_INPUT_PER_M = 0.0  # دولار لكل مليون رمز إدخال
PRICE_OUTPUT_PER_M = 0.0  # دولار لكل مليون رمز إخراج

# للمقارنة: أسعار GLM-4.5-Air (نموذج مدفوع)
PAID_PRICE_INPUT_PER_M = 0.20  # دولار لكل مليون رمز إدخال
PAID_PRICE_OUTPUT_PER_M = 1.10  # دولار لكل مليون رمز إخراج

# تقدير متوسط الرموز لكل سؤال (system prompt ~1000 + 12 سؤال شائع ~1000 + سؤال قصير)
AVG_INPUT_TOKENS = 1200
AVG_OUTPUT_TOKENS = 80


def cost_per_question(input_price: float, output_price: float) -> float:
    """يحسب التكلفة التقريبية لسؤال واحد بأسعار معطاة."""
    input_cost = (AVG_INPUT_TOKENS / 1_000_000) * input_price
    output_cost = (AVG_OUTPUT_TOKENS / 1_000_000) * output_price
    return input_cost + output_cost


def cost_per_1000() -> float:
    """يحسب التكلفة التقريبية لكل 1000 سؤال بالنموذج المختار (مجاني)."""
    return cost_per_question(PRICE_INPUT_PER_M, PRICE_OUTPUT_PER_M) * 1000


def paid_cost_per_1000() -> float:
    """يحسب التكلفة على GLM-4.5-Air للمقارنة."""
    return cost_per_question(PAID_PRICE_INPUT_PER_M, PAID_PRICE_OUTPUT_PER_M) * 1000


def format_report() -> str:
    """يرجع تقرير نصي بالتكلفة."""
    free_per_q = cost_per_question(PRICE_INPUT_PER_M, PRICE_OUTPUT_PER_M)
    free_per_1000 = cost_per_1000()
    paid_per_1000 = paid_cost_per_1000()
    return (
        "النموذج المختار: GLM-4.5-Flash عبر Z.ai\n"
        f"السعر: مجاني تمامًا (إدخال وإخراج)\n"
        f"متوسط الرموز لكل سؤال: "
        f"{AVG_INPUT_TOKENS} إدخال + {AVG_OUTPUT_TOKENS} إخراج\n\n"
        "=== الخطة المجانية (المختارة) ===\n"
        f"التكلفة لكل سؤال: ${free_per_q:.6f}\n"
        f"التكلفة لكل 1000 سؤال: ${free_per_1000:.4f}\n\n"
        "=== للمقارنة: GLM-4.5-Air (مدفوع) ===\n"
        f"السعر: ${PAID_PRICE_INPUT_PER_M}/1M إدخال، "
        f"${PAID_PRICE_OUTPUT_PER_M}/1M إخراج\n"
        f"التكلفة لكل 1000 سؤال: ${paid_per_1000:.4f}\n\n"
        "المصدر: https://docs.z.ai/guides/overview/pricing"
    )


if __name__ == "__main__":
    print(format_report())
