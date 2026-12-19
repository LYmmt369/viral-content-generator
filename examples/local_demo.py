"""Run a deterministic demo without an API key."""

import sys

from viral_content.core.conversion_funnel import ConversionFunnel, ConversionGoal


def _force_utf8_stdio() -> None:
    """Windows consoles default to a legacy codepage; our output is Chinese."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def main() -> None:
    _force_utf8_stdio()
    topic = "AI 工具让团队少开一半无效会议"
    funnel = ConversionFunnel(ConversionGoal.LEADS)
    print("主题:", topic)
    print("目标: leads")
    print("结构:", funnel.get_content_structure())
    print("CTA 建议:", funnel.get_cta_suggestions()[:2])
    print("质量标准:", funnel.get_quality_standards())
    print("\n这是本地规则演示，不会调用模型，也不会发送任何数据。")


if __name__ == "__main__":
    main()
