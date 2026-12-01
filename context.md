# Project Context — Advanced Clinical Genetics & AI Portal

> **Mục đích file này**: Cung cấp toàn bộ bối cảnh dự án để mọi agent và sub-agent nắm vững mục tiêu, cấu trúc song ngữ 100%, chuẩn nội dung y khoa và quy tắc kỹ thuật mà không cần nhắc lại.

---

## 1. Thông tin chung & Tác giả
- **Tên dự án**: Advanced Clinical Genetics & AI Portal *(Tiếng Việt: Cổng Học tập Di truyền Lâm sàng Nâng cao & AI Y khoa)*
- **Tác giả**: BS. ThS. Nguyễn Thị Thanh Thanh (Thanh-Thanh Thi Nguyen, MD, MSc)
- **Thư mục dự án**: `C:\Users\admin\.gemini\antigravity\scratch\advanced-genetics-portal`
- **Thư mục đồng bộ đích**: `E:\Down\NGS-thanh\advanced-genetics-docs` (giữ nguyên thư mục `structure/` làm bản sao lưu gốc)
- **Nền tảng**: MkDocs 1.6.1 + Material for MkDocs 9.8.2 + PyMdown Extensions 13.1.2 (Python 3.12), MathJax 3, Mermaid.js.

## 2. Kiến trúc Song ngữ 100% (EN ↔ VI Toggle — KHÔNG nửa Anh nửa Việt)
- **Nguyên tắc tuyệt đối**: Khi ở chế độ tiếng Anh (`/`), 100% giao diện, thanh điều hướng, nội dung bài học, bảng, sơ đồ, tiến độ học tập và câu hỏi lượng giá là **tiếng Anh**. Khi bấm nút chuyển sang tiếng Việt (`/vi/`), **100%** mọi thành phần chuyển sang **tiếng Việt chuyên ngành y khoa** (chỉ giữ ký hiệu gen chuẩn HGNC như *BRCA1*, *FBN1*, *MLH1* và mã cơ sở dữ liệu quốc tế như OMIM/ClinVar/ACMG kèm giải nghĩa tiếng Việt).
- **Cấu trúc build kép (Dual MkDocs Build)**:
  - `mkdocs.yml` (`docs_dir: docs/en`, `theme.language: en`, `site_dir: site`) → xuất bản tại `/`
  - `mkdocs.vi.yml` (`docs_dir: docs/vi`, `theme.language: vi`, `site_dir: site/vi`) → xuất bản tại `/vi/`
  - `build_site.py` đồng bộ tài nguyên dùng chung (`docs/shared/stylesheets`, `docs/shared/javascripts`, `docs/shared/assets`) vào cả `docs/en` và `docs/vi`, sau đó build chuẩn `--strict` cả hai phiên bản và tạo `robots.txt`.
- **Nút chuyển ngôn ngữ 1 chạm (`lang-switcher.js`)**: Đặt trực tiếp trên thanh tiêu đề (Header) cho cả Desktop và Mobile. Khi bấm chuyển đổi tại bất kỳ bài học nào (ví dụ `/03-cardiovascular-diseases/01-cardiomyopathies/`), hệ thống chuyển thẳng sang đúng bài học tương ứng (`/vi/03-cardiovascular-diseases/01-cardiomyopathies/`), đồng thời giữ nguyên tiến độ học tập trong `localStorage`.

## 3. Phong cách Hình ảnh & Nội dung Khoa học
- **Hình ảnh tối giản (Minimal Visuals)**: Không lạm dụng hình ảnh trang trí; chỉ dùng 1 logo/favicon tối giản và 1 ảnh bìa Hero tinh tế cho trang chủ. Trọng tâm tối đa là **chất lượng học thuật**, bảng tra cứu gen/bệnh học rõ ràng, sơ đồ Mermaid quy trình lâm sàng/AI, và dẫn nguồn khoa học đáng tin cậy.
- **Chuẩn học thuật (Literature-Grounded)**:
  - Dựa trên các hướng dẫn lâm sàng & báo cáo khoa học uy tín: ACMG/AMP (2015 & cập nhật ClinGen SVI), GeneReviews, OMIM, ClinVar, NCCN Hereditary Cancer Guidelines, ESC/AHA Cardiomyopathy & Aortopathy Guidelines, Orphanet, FDA AI/ML-Enabled Medical Devices, Nature Medicine, NEJM AI, Lancet Digital Health.
  - Mọi bài học đều có: Trạng thái học tập + Tài liệu tham khảo chính thức, Kiến thức cốt lõi (Cơ chế, Gen/Marker/Thuật toán, Điểm lâm sàng cốt yếu), Ứng dụng lâm sàng & Quy trình chẩn đoán/triển khai (kèm bảng tóm tắt & sơ đồ Mermaid), Ca lâm sàng thực tế (Case Study), và Câu hỏi tự lượng giá kèm đáp án ẩn (`??? question`).

## 4. Kiến trúc 12 Modules (36 Bài học × 2 Ngôn ngữ = 72 Trang bài học)
- **Nhóm I — Nền tảng & Kỹ thuật Chẩn đoán (Modules 1–2, 8 bài)**
- **Nhóm II — Di truyền Lâm sàng Đa chuyên khoa (Modules 3–10, 21 bài)**
- **Nhóm III — AI trong Chẩn đoán & Quản lý Bệnh nhân (Modules 11–12, 7 bài)**
