"""v4.2.0 compliance and default-model contract tests."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_compliance_doc_and_links_exist():
    doc = ROOT / "docs/platform-compliance-2026.md"
    assert doc.exists()
    text = doc.read_text(encoding="utf-8")
    assert "标识办法" in text and "小红书" in text and "抖音" in text
    for name in ("README.md", "README.en.md", "SKILL.md"):
        assert "platform-compliance-2026.md" in (ROOT / name).read_text(encoding="utf-8")


def test_no_evasion_guidance():
    assert "不要删除或隐匿" in (ROOT / "README.md").read_text(encoding="utf-8")
    assert "不提供规避" in (ROOT / "SKILL.md").read_text(encoding="utf-8")


def test_default_models_current():
    from viral_content.config.constants import PLATFORM_DEFAULT_MODELS
    assert PLATFORM_DEFAULT_MODELS["openai"] == "gpt-6.2-sol"
    assert PLATFORM_DEFAULT_MODELS["claude"] == "claude-sonnet-5-5"
    assert PLATFORM_DEFAULT_MODELS["gemini"] == "gemini-3.8-flash"


def test_historical_clutter_deleted():
    for rel in ("GitHub仓库创建指南.md", "GitHub发布完整指南.md", "GitHub发布指南.md",
                "skill_v3.0.md", "viral_content/resources/skill_v3.0.md",
                "examples/短视频脚本示例.md", "examples/长文创作示例.md"):
        assert not (ROOT / rel).exists(), rel


def test_revision_reminder_constant():
    import viral_content_revision as rev
    assert "AI 生成内容标识" in rev.AI_LABELING_REMINDER
