# Thiết kế Bản mô tả công việc (JD) và Khung năng lực vị trí

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Kho độc lập:** `vbc-official/hr-job-description-competency` | **Giấy phép:** MIT

Xây dựng Bản mô tả công việc (Job Description - JD) chuẩn mực, gắn kết với Khung năng lực (Competency Framework) và chỉ số đo lường hiệu suất (KPI), phục vụ đồng bộ cho tuyển dụng, đào tạo và đánh giá nhân sự.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết kế Bản mô tả công việc (JD) và Khung năng lực vị trí** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi mở vị trí tuyển dụng mới hoặc chuẩn hóa hệ thống chức danh toàn công ty.
- Khi cần phân định rõ trách nhiệm giữa các phòng ban tránh chồng chéo hoặc đùn đẩy công việc.
- Khi làm căn cứ giao việc trong HĐLĐ và xây dựng tiêu chuẩn đánh giá hoàn thành công việc.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hr-job-description-competency` để thực hiện: Thiết kế Bản mô tả công việc (JD) và Khung năng lực vị trí."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết kế Bản mô tả công việc (JD) và Khung năng lực vị trí."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết kế Bản mô tả công việc (JD) và Khung năng lực vị trí."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Chuẩn mực quản trị nhân sự hiện đại (SHRM / ASK Model: Attitude - Skill - Knowledge).
- Bộ luật Lao động 2019 (Điều 8 về nghiêm cấm phân biệt đối xử trong tuyển dụng, sử dụng lao động; Điều 21 về mô tả công việc trong HĐLĐ).
- Khung tham chiếu trình độ và thời gian thử việc theo Điều 25 Bộ luật Lao động 2019.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin định danh vị trí** | Chức danh, cấp bậc, phòng ban, báo cáo trực tiếp cho ai, quản lý bao nhiêu nhân sự. |
| **Mục tiêu cốt lõi của vị trí (Job Purpose)** | Vị trí này tồn tại để giải quyết bài toán gì cho tổ chức. |
| **Danh sách nhiệm vụ chính** | Các đầu việc hàng ngày, hàng tuần, định kỳ và tỷ trọng thời gian ước tính. |
| **Yêu cầu đầu vào và năng lực** | Trình độ học vấn, kinh nghiệm tối thiểu, kỹ năng chuyên môn và năng lực hành vi. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin định danh vị trí": "<Chức danh, cấp bậc, phòng ban, báo cáo trực tiếp>",
  "Mục tiêu cốt lõi của vị trí (Job Purpose)": "<Vị trí này tồn tại để giải quyết bài toán gì cho>",
  "Danh sách nhiệm vụ chính": "<Các đầu việc hàng ngày, hàng tuần, định kỳ và tỷ>",
  "Yêu cầu đầu vào và năng lực": "<Trình độ học vấn, kinh nghiệm tối thiểu, kỹ năng>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân tích công việc (Job Analysis) với quản lý trực tiếp
  - Phỏng vấn trưởng bộ phận để làm rõ đầu ra mong đợi của vị trí trong 6-12 tháng tới.
  - Xác định ranh giới quyền hạn (quyền quyết định, quyền đề xuất, quyền phối hợp) để tránh chồng chéo với vị trí khác.

### Bước 2: Viết Mục tiêu vị trí và Nhiệm vụ chính theo nhóm
  - Tóm tắt Job Purpose trong 2-3 câu ngắn gọn, tập trung vào giá trị tạo ra.
  - Nhóm các nhiệm vụ thành 4-6 cụm trách nhiệm chính (KRA - Key Result Areas), mỗi cụm bắt đầu bằng động từ hành động cụ thể và gắn tỷ trọng %.

### Bước 3: Xây dựng Khung năng lực theo mô hình ASK (5 cấp độ)
  - Phân tách thành 3 nhóm: Năng lực cốt lõi (Core Competencies theo văn hóa công ty), Năng lực chuyên môn (Functional), Năng lực lãnh đạo (Leadership - nếu là quản lý).
  - Định nghĩa mức độ thành thạo yêu cầu (ví dụ từ bậc 1 đến bậc 5) cho từng năng lực.

### Bước 4: Gắn chỉ số đo lường (KPIs) và Tiêu chuẩn tuyển dụng
  - Liệt kê 3-5 chỉ số KPI định lượng dùng để đánh giá vị trí này.
  - Tách rõ yêu cầu 'Bắt buộc có' (Must-have) và 'Ưu tiên' (Nice-to-have) về bằng cấp, kinh nghiệm (lưu ý khớp với tiêu chuẩn thời gian thử việc 30/60/180 ngày).

### Bước 5: Rà soát tính không phân biệt đối xử và ban hành
  - Loại bỏ các tiêu chí mang tính phân biệt đối xử không liên quan đến năng lực công việc (giới tính, tuổi tác, vùng miền, tình trạng hôn nhân) theo BLLĐ 2019.
  - Ký duyệt bởi Quản lý trực tiếp, HR và đính kèm làm phụ lục giao việc cho nhân sự.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc viết nhiệm vụ: Động từ hành động + Đối tượng tác động + Kết quả/Mục đích (tổng tỷ trọng các cụm KRA = 100%).
- Sự nhất quán pháp lý: Yêu cầu trình độ trên JD (ví dụ Đại học/Cao đẳng) là căn cứ hợp pháp để áp dụng thời gian thử việc 60 ngày.
- Độ dài chuẩn: 1-2 trang A4 súc tích, tránh liệt kê quá 15 đầu việc vụn vặt.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Sao chép JD tràn lan từ mạng xuống dẫn đến không khớp thực tế vận hành của công ty.
- [!] Đưa tiêu chí phân biệt đối xử (ví dụ 'chỉ tuyển nam', 'tuổi dưới 28', 'ngoại hình ưa nhìn' khi công việc không đòi hỏi) vi phạm Điều 8 BLLĐ 2019.
- [!] Thiếu tiêu chuẩn đo lường đầu ra khiến sau này không có căn cứ đánh giá thử việc hoặc đánh giá KPI.

### Checklist đầu ra bắt buộc
- [ ] Bản mô tả công việc (JD) hoàn chỉnh gồm: Định danh, Mục tiêu, KRA, Quyền hạn, Yêu cầu đầu vào.
- [ ] Bảng Khung năng lực vị trí (ASK) kèm thang đo cấp độ thành thạo 1-5.
- [ ] Danh sách 3-5 KPI mẫu tương ứng với vị trí.
- [ ] Phiên bản tóm tắt dùng để đăng tin tuyển dụng (Job Posting) thu hút ứng viên.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hr-job-description-competency.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hr-job-description-competency` (Windows) hoặc `~/.gemini/config/plugins/hr-job-description-competency` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hr-job-description-competency/` vào `.agents/skills/hr-job-description-competency` hoặc `.claude/skills/hr-job-description-competency`.

### Cấu trúc tệp trong Repository
```text
hr-job-description-competency/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hr-job-description-competency/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
