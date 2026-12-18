#!/usr/bin/env python3
"""Python runner and input validator for mkt-b2b-whitepaper-case-study."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "163",
  "slug": "mkt-b2b-whitepaper-case-study",
  "title": "Biên soạn Whitepaper và Case Study thuyết phục khách hàng B2B",
  "description": "Hướng dẫn cấu trúc và biên soạn tài liệu chuyên sâu Whitepaper (báo cáo phân tích giải pháp/ngành) và Case Study (nghiên cứu tình huống thực tế) giúp doanh nghiệp B2B chứng minh năng lực, rút ngắn chu kỳ bán hàng và thu hút Lead chất lượng cao.",
  "category": "SEO, Nội dung, Social & Thương hiệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin dự án / Chủ đề chuyên sâu",
      "detail": "Với Case Study: tên khách hàng (hoặc mô tả ẩn danh), bài toán ban đầu, giải pháp triển khai, kết quả đo lường. Với Whitepaper: chủ đề/xu hướng ngành và góc nhìn độc quyền."
    },
    {
      "field": "Số liệu chứng minh (Hard Metrics)",
      "detail": "Tỷ lệ tiết kiệm chi phí, thời gian hoàn vốn, năng suất tăng thêm hoặc dữ liệu khảo sát thực tế."
    },
    {
      "field": "Trích dẫn nhân vật (Quotes)",
      "detail": "Phát biểu của đại diện khách hàng (Case Study) hoặc chuyên gia nội bộ (Whitepaper)."
    },
    {
      "field": "Tình trạng bảo mật (NDA)",
      "detail": "Khách hàng có cho phép công khai tên/logo và số liệu tuyệt đối hay chỉ dùng tỷ lệ % và mô tả ngành."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định Mục tiêu thuyết phục và Đối tượng đọc B2B",
      "actions": [
        "Xác định người đọc chính (CEO quan tâm ROI/rủi ro, hay Trưởng phòng kỹ thuật quan tâm kiến trúc/triển khai) để chọn độ sâu thuật ngữ phù hợp.",
        "Kiểm tra phạm vi cho phép công bố theo hợp đồng/NDA trước khi đưa bất kỳ tên thương hiệu hoặc số liệu nhạy cảm nào vào bản thảo."
      ]
    },
    {
      "stepTitle": "Cấu trúc Case Study theo mô hình STAR / Bối cảnh - Giải pháp - Kết quả",
      "actions": [
        "Tóm tắt điều hành (Executive Summary Box): 3 con số kết quả nổi bật nhất đặt ngay trang đầu cho lãnh đạo bận rộn.",
        "Triển khai 4 phần: (1) Hồ sơ khách hàng & Thách thức ban đầu, (2) Quá trình lựa chọn & Triển khai giải pháp, (3) Kết quả định lượng (Trước vs. Sau), (4) Đánh giá của khách hàng (Quote)."
      ]
    },
    {
      "stepTitle": "Cấu trúc Whitepaper chuẩn học thuật - thực tiễn (Problem - Insight - Framework)",
      "actions": [
        "Mở đầu bằng bức tranh thị trường và bài toán cấp bách (kèm số liệu trích nguồn uy tín), không biến Whitepaper thành tài liệu quảng cáo sản phẩm thô thiển.",
        "Đưa ra khung phân tích, dữ liệu nghiên cứu hoặc mô hình giải pháp độc quyền ở 70% dung lượng giữa, và chỉ giới thiệu năng lực doanh nghiệp ở 15% cuối bài."
      ]
    },
    {
      "stepTitle": "Trực quan hóa Dữ liệu và Thiết kế Bố cục dễ quét (Skimmability)",
      "actions": [
        "Chuyển các số liệu so sánh Trước - Sau thành biểu đồ cột, bảng đối chiếu hoặc Callout số lớn.",
        "Chia đoạn ngắn, dùng tiêu đề phụ mô tả kết quả (ví dụ thay vì 'Kết quả', hãy viết 'Giảm 38% thời gian xử lý đơn hàng sau 60 ngày')."
      ]
    },
    {
      "stepTitle": "Hoàn thiện CTA và Kịch bản phân phối cho Sales & Marketing",
      "actions": [
        "Đặt CTA phù hợp ở trang cuối: Đặt lịch tư vấn 1-1, Tải bản tính ROI hoặc Yêu cầu bản demo tùy chỉnh theo ngành.",
        "Biến tấu 1 bản dài thành: bản PDF tải về (Lead Magnet), bản tóm tắt 1 trang (One-pager) cho Sales gửi email và 3 bài đăng LinkedIn."
      ]
    }
  ],
  "rules": [
    "Tỷ lệ Vàng Whitepaper: 85% kiến thức khách quan, phân tích ngành, số liệu chuyên sâu - 15% giải pháp và năng lực của doanh nghiệp.",
    "Công thức Tiêu đề Case Study: [Cách doanh nghiệp X / Ngành Y] + [Kết quả định lượng cụ thể] + [Trong thời gian bao lâu] + [Bằng giải pháp gì].",
    "Quy tắc Bảo mật NDA: Nếu chưa có xác nhận bằng văn bản của khách hàng, bắt buộc ẩn danh theo mẫu '[Một doanh nghiệp Bán lẻ Top 10 tại Việt Nam]' và quy đổi số liệu sang tỷ lệ %."
  ],
  "pitfalls": [
    "Viết Case Study nhưng chỉ kể công mình giỏi mà không nêu rõ bối cảnh khó khăn thực tế và số liệu đo lường trước/sau.",
    "Biến Whitepaper thành một cuốn Brochure bán hàng toàn lời khen sản phẩm khiến khách hàng B2B mất niềm tin ngay lập tức.",
    "Tự ý công bố tên đối tác và số liệu doanh thu/chi phí nội bộ vi phạm điều khoản bảo mật hợp đồng."
  ],
  "checklist": [
    "Dàn ý chi tiết và Bản thảo hoàn chỉnh cho Case Study hoặc Whitepaper.",
    "Khối Executive Summary (3 chỉ số nổi bật) và Bảng so sánh Trước - Sau.",
    "Gợi ý biểu đồ/visual minh họa và CTA cuối tài liệu.",
    "Checklist kiểm tra quyền công bố thông tin (NDA) và nguồn trích dẫn số liệu."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
