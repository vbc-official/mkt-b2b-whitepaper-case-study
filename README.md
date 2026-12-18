# Biên soạn Whitepaper và Case Study thuyết phục khách hàng B2B

> **Nhóm chuyên môn:** SEO, Nội dung, Social & Thương hiệu | **Kho độc lập:** `vbc-official/mkt-b2b-whitepaper-case-study` | **Giấy phép:** MIT

Hướng dẫn cấu trúc và biên soạn tài liệu chuyên sâu Whitepaper (báo cáo phân tích giải pháp/ngành) và Case Study (nghiên cứu tình huống thực tế) giúp doanh nghiệp B2B chứng minh năng lực, rút ngắn chu kỳ bán hàng và thu hút Lead chất lượng cao.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Biên soạn Whitepaper và Case Study thuyết phục khách hàng B2B** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp B2B (phần mềm, giải pháp công nghiệp, tư vấn, logistics, sản xuất) cần tài liệu thuyết phục Ban Giám đốc và Hội đồng mua hàng của đối tác.
- Cần tài sản nội dung cao cấp (Lead Magnet) để chạy quảng cáo LinkedIn/Search thu thập thông tin khách hàng doanh nghiệp.
- Đội ngũ Sales cần bộ hồ sơ chứng minh hiệu quả thực tế (ROI) của các dự án đã triển khai thành công.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mkt-b2b-whitepaper-case-study` để thực hiện: Biên soạn Whitepaper và Case Study thuyết phục khách hàng B2B."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Biên soạn Whitepaper và Case Study thuyết phục khách hàng B2B."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Biên soạn Whitepaper và Case Study thuyết phục khách hàng B2B."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nguyên tắc Bảo mật thông tin hợp đồng và NDA (Non-Disclosure Agreement): chỉ công bố tên, số liệu khách hàng khi có văn bản đồng ý hoặc ẩn danh đúng quy ước.
- Luật Sở hữu trí tuệ về trích dẫn nguồn số liệu nghiên cứu thị trường trong Whitepaper.
- Cấu trúc ra quyết định của Ủy ban mua hàng B2B (Buying Committee: Người dùng cuối, Trưởng bộ phận kỹ thuật, Giám đốc tài chính/CEO).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin dự án / Chủ đề chuyên sâu** | Với Case Study: tên khách hàng (hoặc mô tả ẩn danh), bài toán ban đầu, giải pháp triển khai, kết quả đo lường. Với Whitepaper: chủ đề/xu hướng ngành và góc nhìn độc quyền. |
| **Số liệu chứng minh (Hard Metrics)** | Tỷ lệ tiết kiệm chi phí, thời gian hoàn vốn, năng suất tăng thêm hoặc dữ liệu khảo sát thực tế. |
| **Trích dẫn nhân vật (Quotes)** | Phát biểu của đại diện khách hàng (Case Study) hoặc chuyên gia nội bộ (Whitepaper). |
| **Tình trạng bảo mật (NDA)** | Khách hàng có cho phép công khai tên/logo và số liệu tuyệt đối hay chỉ dùng tỷ lệ % và mô tả ngành. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin dự án / Chủ đề chuyên sâu": "<Với Case Study: tên khách hàng (hoặc mô tả ẩn da>",
  "Số liệu chứng minh (Hard Metrics)": "<Tỷ lệ tiết kiệm chi phí, thời gian hoàn vốn, năn>",
  "Trích dẫn nhân vật (Quotes)": "<Phát biểu của đại diện khách hàng (Case Study) h>",
  "Tình trạng bảo mật (NDA)": "<Khách hàng có cho phép công khai tên/logo và số >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định Mục tiêu thuyết phục và Đối tượng đọc B2B
  - Xác định người đọc chính (CEO quan tâm ROI/rủi ro, hay Trưởng phòng kỹ thuật quan tâm kiến trúc/triển khai) để chọn độ sâu thuật ngữ phù hợp.
  - Kiểm tra phạm vi cho phép công bố theo hợp đồng/NDA trước khi đưa bất kỳ tên thương hiệu hoặc số liệu nhạy cảm nào vào bản thảo.

### Bước 2: Cấu trúc Case Study theo mô hình STAR / Bối cảnh - Giải pháp - Kết quả
  - Tóm tắt điều hành (Executive Summary Box): 3 con số kết quả nổi bật nhất đặt ngay trang đầu cho lãnh đạo bận rộn.
  - Triển khai 4 phần: (1) Hồ sơ khách hàng & Thách thức ban đầu, (2) Quá trình lựa chọn & Triển khai giải pháp, (3) Kết quả định lượng (Trước vs. Sau), (4) Đánh giá của khách hàng (Quote).

### Bước 3: Cấu trúc Whitepaper chuẩn học thuật - thực tiễn (Problem - Insight - Framework)
  - Mở đầu bằng bức tranh thị trường và bài toán cấp bách (kèm số liệu trích nguồn uy tín), không biến Whitepaper thành tài liệu quảng cáo sản phẩm thô thiển.
  - Đưa ra khung phân tích, dữ liệu nghiên cứu hoặc mô hình giải pháp độc quyền ở 70% dung lượng giữa, và chỉ giới thiệu năng lực doanh nghiệp ở 15% cuối bài.

### Bước 4: Trực quan hóa Dữ liệu và Thiết kế Bố cục dễ quét (Skimmability)
  - Chuyển các số liệu so sánh Trước - Sau thành biểu đồ cột, bảng đối chiếu hoặc Callout số lớn.
  - Chia đoạn ngắn, dùng tiêu đề phụ mô tả kết quả (ví dụ thay vì 'Kết quả', hãy viết 'Giảm 38% thời gian xử lý đơn hàng sau 60 ngày').

### Bước 5: Hoàn thiện CTA và Kịch bản phân phối cho Sales & Marketing
  - Đặt CTA phù hợp ở trang cuối: Đặt lịch tư vấn 1-1, Tải bản tính ROI hoặc Yêu cầu bản demo tùy chỉnh theo ngành.
  - Biến tấu 1 bản dài thành: bản PDF tải về (Lead Magnet), bản tóm tắt 1 trang (One-pager) cho Sales gửi email và 3 bài đăng LinkedIn.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tỷ lệ Vàng Whitepaper: 85% kiến thức khách quan, phân tích ngành, số liệu chuyên sâu - 15% giải pháp và năng lực của doanh nghiệp.
- Công thức Tiêu đề Case Study: [Cách doanh nghiệp X / Ngành Y] + [Kết quả định lượng cụ thể] + [Trong thời gian bao lâu] + [Bằng giải pháp gì].
- Quy tắc Bảo mật NDA: Nếu chưa có xác nhận bằng văn bản của khách hàng, bắt buộc ẩn danh theo mẫu '[Một doanh nghiệp Bán lẻ Top 10 tại Việt Nam]' và quy đổi số liệu sang tỷ lệ %.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Viết Case Study nhưng chỉ kể công mình giỏi mà không nêu rõ bối cảnh khó khăn thực tế và số liệu đo lường trước/sau.
- [!] Biến Whitepaper thành một cuốn Brochure bán hàng toàn lời khen sản phẩm khiến khách hàng B2B mất niềm tin ngay lập tức.
- [!] Tự ý công bố tên đối tác và số liệu doanh thu/chi phí nội bộ vi phạm điều khoản bảo mật hợp đồng.

### Checklist đầu ra bắt buộc
- [ ] Dàn ý chi tiết và Bản thảo hoàn chỉnh cho Case Study hoặc Whitepaper.
- [ ] Khối Executive Summary (3 chỉ số nổi bật) và Bảng so sánh Trước - Sau.
- [ ] Gợi ý biểu đồ/visual minh họa và CTA cuối tài liệu.
- [ ] Checklist kiểm tra quyền công bố thông tin (NDA) và nguồn trích dẫn số liệu.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mkt-b2b-whitepaper-case-study.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mkt-b2b-whitepaper-case-study` (Windows) hoặc `~/.gemini/config/plugins/mkt-b2b-whitepaper-case-study` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mkt-b2b-whitepaper-case-study/` vào `.agents/skills/mkt-b2b-whitepaper-case-study` hoặc `.claude/skills/mkt-b2b-whitepaper-case-study`.

### Cấu trúc tệp trong Repository
```text
mkt-b2b-whitepaper-case-study/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mkt-b2b-whitepaper-case-study/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
