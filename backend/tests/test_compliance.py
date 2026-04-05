from app.services.compliance.guardrails import apply_compliance


def test_compliance_suffix_and_identity() -> None:
    response = apply_compliance("这是一个健康管理建议。")
    assert "我是葆婴AI健康助手，由大模型驱动。" in response
    assert response.endswith("温馨提示：保健食品不能代替药物，请咨询医师")
