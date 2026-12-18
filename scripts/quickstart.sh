#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="068"
SKILL_SLUG="hr-job-description-competency"
REPO_URL="https://github.com/vbc-official/hr-job-description-competency.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin định danh vị trí" "Chức danh, cấp bậc, phòng ban, báo cáo trực tiếp cho ai, quản lý bao nhiêu nhân sự."
  printf '  - %s: %s\n' "Mục tiêu cốt lõi của vị trí (Job Purpose)" "Vị trí này tồn tại để giải quyết bài toán gì cho tổ chức."
  printf '  - %s: %s\n' "Danh sách nhiệm vụ chính" "Các đầu việc hàng ngày, hàng tuần, định kỳ và tỷ trọng thời gian ước tính."
  printf '  - %s: %s\n' "Yêu cầu đầu vào và năng lực" "Trình độ học vấn, kinh nghiệm tối thiểu, kỹ năng chuyên môn và năng lực hành vi."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản mô tả công việc (JD) hoàn chỉnh gồm: Định danh, Mục tiêu, KRA, Quyền hạn, Yêu cầu đầu vào."
  printf '%s\n' "2. [ ] Bảng Khung năng lực vị trí (ASK) kèm thang đo cấp độ thành thạo 1-5."
  printf '%s\n' "3. [ ] Danh sách 3-5 KPI mẫu tương ứng với vị trí."
  printf '%s\n' "4. [ ] Phiên bản tóm tắt dùng để đăng tin tuyển dụng (Job Posting) thu hút ứng viên."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
