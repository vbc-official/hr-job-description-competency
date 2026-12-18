#!/usr/bin/env python3
"""Python runner and input validator for hr-job-description-competency."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "068",
  "slug": "hr-job-description-competency",
  "title": "Thiết kế Bản mô tả công việc (JD) và Khung năng lực vị trí",
  "description": "Xây dựng Bản mô tả công việc (Job Description - JD) chuẩn mực, gắn kết với Khung năng lực (Competency Framework) và chỉ số đo lường hiệu suất (KPI), phục vụ đồng bộ cho tuyển dụng, đào tạo và đánh giá nhân sự.",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin định danh vị trí",
      "detail": "Chức danh, cấp bậc, phòng ban, báo cáo trực tiếp cho ai, quản lý bao nhiêu nhân sự."
    },
    {
      "field": "Mục tiêu cốt lõi của vị trí (Job Purpose)",
      "detail": "Vị trí này tồn tại để giải quyết bài toán gì cho tổ chức."
    },
    {
      "field": "Danh sách nhiệm vụ chính",
      "detail": "Các đầu việc hàng ngày, hàng tuần, định kỳ và tỷ trọng thời gian ước tính."
    },
    {
      "field": "Yêu cầu đầu vào và năng lực",
      "detail": "Trình độ học vấn, kinh nghiệm tối thiểu, kỹ năng chuyên môn và năng lực hành vi."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân tích công việc (Job Analysis) với quản lý trực tiếp",
      "actions": [
        "Phỏng vấn trưởng bộ phận để làm rõ đầu ra mong đợi của vị trí trong 6-12 tháng tới.",
        "Xác định ranh giới quyền hạn (quyền quyết định, quyền đề xuất, quyền phối hợp) để tránh chồng chéo với vị trí khác."
      ]
    },
    {
      "stepTitle": "Viết Mục tiêu vị trí và Nhiệm vụ chính theo nhóm",
      "actions": [
        "Tóm tắt Job Purpose trong 2-3 câu ngắn gọn, tập trung vào giá trị tạo ra.",
        "Nhóm các nhiệm vụ thành 4-6 cụm trách nhiệm chính (KRA - Key Result Areas), mỗi cụm bắt đầu bằng động từ hành động cụ thể và gắn tỷ trọng %."
      ]
    },
    {
      "stepTitle": "Xây dựng Khung năng lực theo mô hình ASK (5 cấp độ)",
      "actions": [
        "Phân tách thành 3 nhóm: Năng lực cốt lõi (Core Competencies theo văn hóa công ty), Năng lực chuyên môn (Functional), Năng lực lãnh đạo (Leadership - nếu là quản lý).",
        "Định nghĩa mức độ thành thạo yêu cầu (ví dụ từ bậc 1 đến bậc 5) cho từng năng lực."
      ]
    },
    {
      "stepTitle": "Gắn chỉ số đo lường (KPIs) và Tiêu chuẩn tuyển dụng",
      "actions": [
        "Liệt kê 3-5 chỉ số KPI định lượng dùng để đánh giá vị trí này.",
        "Tách rõ yêu cầu 'Bắt buộc có' (Must-have) và 'Ưu tiên' (Nice-to-have) về bằng cấp, kinh nghiệm (lưu ý khớp với tiêu chuẩn thời gian thử việc 30/60/180 ngày)."
      ]
    },
    {
      "stepTitle": "Rà soát tính không phân biệt đối xử và ban hành",
      "actions": [
        "Loại bỏ các tiêu chí mang tính phân biệt đối xử không liên quan đến năng lực công việc (giới tính, tuổi tác, vùng miền, tình trạng hôn nhân) theo BLLĐ 2019.",
        "Ký duyệt bởi Quản lý trực tiếp, HR và đính kèm làm phụ lục giao việc cho nhân sự."
      ]
    }
  ],
  "rules": [
    "Quy tắc viết nhiệm vụ: Động từ hành động + Đối tượng tác động + Kết quả/Mục đích (tổng tỷ trọng các cụm KRA = 100%).",
    "Sự nhất quán pháp lý: Yêu cầu trình độ trên JD (ví dụ Đại học/Cao đẳng) là căn cứ hợp pháp để áp dụng thời gian thử việc 60 ngày.",
    "Độ dài chuẩn: 1-2 trang A4 súc tích, tránh liệt kê quá 15 đầu việc vụn vặt."
  ],
  "pitfalls": [
    "Sao chép JD tràn lan từ mạng xuống dẫn đến không khớp thực tế vận hành của công ty.",
    "Đưa tiêu chí phân biệt đối xử (ví dụ 'chỉ tuyển nam', 'tuổi dưới 28', 'ngoại hình ưa nhìn' khi công việc không đòi hỏi) vi phạm Điều 8 BLLĐ 2019.",
    "Thiếu tiêu chuẩn đo lường đầu ra khiến sau này không có căn cứ đánh giá thử việc hoặc đánh giá KPI."
  ],
  "checklist": [
    "Bản mô tả công việc (JD) hoàn chỉnh gồm: Định danh, Mục tiêu, KRA, Quyền hạn, Yêu cầu đầu vào.",
    "Bảng Khung năng lực vị trí (ASK) kèm thang đo cấp độ thành thạo 1-5.",
    "Danh sách 3-5 KPI mẫu tương ứng với vị trí.",
    "Phiên bản tóm tắt dùng để đăng tin tuyển dụng (Job Posting) thu hút ứng viên."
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
