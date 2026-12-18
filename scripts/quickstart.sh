#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="163"
SKILL_SLUG="mkt-b2b-whitepaper-case-study"
REPO_URL="https://github.com/vbc-official/mkt-b2b-whitepaper-case-study.git"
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
  printf '  - %s: %s\n' "Thông tin dự án / Chủ đề chuyên sâu" "Với Case Study: tên khách hàng (hoặc mô tả ẩn danh), bài toán ban đầu, giải pháp triển khai, kết quả đo lường. Với Whitepaper: chủ đề/xu hướng ngành và góc nhìn độc quyền."
  printf '  - %s: %s\n' "Số liệu chứng minh (Hard Metrics)" "Tỷ lệ tiết kiệm chi phí, thời gian hoàn vốn, năng suất tăng thêm hoặc dữ liệu khảo sát thực tế."
  printf '  - %s: %s\n' "Trích dẫn nhân vật (Quotes)" "Phát biểu của đại diện khách hàng (Case Study) hoặc chuyên gia nội bộ (Whitepaper)."
  printf '  - %s: %s\n' "Tình trạng bảo mật (NDA)" "Khách hàng có cho phép công khai tên/logo và số liệu tuyệt đối hay chỉ dùng tỷ lệ % và mô tả ngành."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Dàn ý chi tiết và Bản thảo hoàn chỉnh cho Case Study hoặc Whitepaper."
  printf '%s\n' "2. [ ] Khối Executive Summary (3 chỉ số nổi bật) và Bảng so sánh Trước - Sau."
  printf '%s\n' "3. [ ] Gợi ý biểu đồ/visual minh họa và CTA cuối tài liệu."
  printf '%s\n' "4. [ ] Checklist kiểm tra quyền công bố thông tin (NDA) và nguồn trích dẫn số liệu."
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
