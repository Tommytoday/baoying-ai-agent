from app.core.config import settings


FORBIDDEN_KEYWORDS = [
    "确诊",
    "治疗方案",
    "药物剂量",
    "处方",
    "替代药物",
]


def ensure_identity_prefix(text: str) -> str:
    if settings.assistant_identity in text:
        return text
    return f"{settings.assistant_identity}\n{text}"


def redact_medical_claims(text: str) -> str:
    masked = text
    for keyword in FORBIDDEN_KEYWORDS:
        masked = masked.replace(keyword, "专业诊疗建议")
    return masked


def ensure_compliance_suffix(text: str) -> str:
    content = text.strip()
    if content.endswith(settings.compliance_suffix):
        return content
    return f"{content}\n\n{settings.compliance_suffix}"


def apply_compliance(text: str) -> str:
    content = ensure_identity_prefix(text)
    content = redact_medical_claims(content)
    return ensure_compliance_suffix(content)
