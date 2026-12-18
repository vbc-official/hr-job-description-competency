import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
