# 11.5–11.7.4 Nhận dạng Mẫu / Học máy, Hình ảnh Y khoa & Xử lý Ngôn ngữ Tự nhiên Lâm sàng (NLP)

!!! abstract "Tình trạng học tập"
    - **Trạng thái:** [ ] Chưa học | [ ] Đang học | [ ] Đã hoàn thành
    - **Tài liệu tham khảo chính:** Rajpurkar P, Chen E, Banerjee O, Topol EJ. **AI trong Y tế và Y học** (*Nat Med* 2022); Esteva A và cs. Thị giác Máy tính Y khoa Nền Học sâu (*NPJ Digit Med* 2021); Campanella G và cs. Giải phẫu bệnh Tính toán Chuẩn Lâm sàng (*Nat Med* 2019) & Thẩm định PathAI; Lång K và cs. **Thử nghiệm Ngẫu nhiên MASAI về Nhũ ảnh Hỗ trợ AI** (*Lancet Oncol* 2023); Singhal K và cs. **LLM Mã hóa Tri thức Lâm sàng** (*Nature* 2023).

## 11.5. Nhận dạng Mẫu và Học máy trong Chẩn đoán Lâm sàng

### 1. Kiến thức cốt lõi
- **11.5.1. Kỹ thuật Học máy Nhận dạng Mẫu trong Dữ liệu Lâm sàng:** Nhận dạng mẫu lâm sàng gồm 4 nhóm thuật toán chủ lực: (1) **Học có giám sát** (hồi quy điều chuẩn, SVM, Rừng ngẫu nhiên, Cây tăng cường độ dốc [**XGBoost/LightGBM/CatBoost** — vẫn dẫn đầu trên dữ liệu bảng xét nghiệm lâm sàng!] và Mạng nơ-ron sâu); (2) **Học không giám sát** (phân cụm k-means, phân cấp, PCA/UMAP, autoencoder khám phá phân nhóm bệnh học mới); (3) **Tiền huấn luyện Tự giám sát & Mô hình Nền tảng** (học tương phản trên hàng triệu tiêu bản/ảnh chưa gán nhãn giúp giảm 10 lần nhu cầu nhãn chuyên gia!); và (4) **Học Đa Thể hiện (Multiple Instance Learning — MIL)** (xương sống của giải phẫu bệnh số kích thước gigapixel khi chỉ có nhãn ở mức toàn tiêu bản!).
- **11.5.2. Phát hiện Bệnh Sớm qua Phân tích Mẫu (PathAI):** Các nền tảng giải phẫu bệnh tính toán như **PathAI** (và các mô hình nền tảng như UNI/Prov-GigaPath/Paige Prostate [FDA De Novo]) phân tích **Ảnh Toàn bộ Tiêu bản (WSI)** ở độ phân giải tế bào bằng CNN/ViT + MIL để: (1) giảm sai biệt giữa các bác sĩ giải phẫu bệnh trong **chấm điểm xơ hóa gan MASH/NASH** (AIM-MASH được FDA công nhận là Công cụ Phát triển Thuốc!), **định lượng hóa mô miễn dịch PD-L1/HER2-thấp** và đếm **lympho xâm nhập u (TIL)**; và (2) dự báo **đặc tính di truyền phân tử ngay từ tiêu bản nhuộm H&E thường quy** (như **sàng lọc MSI-H/dMMR trong ung thư đại trực tràng**, đột biến *BRAF/EGFR* và nguy cơ tái phát ung thư vú!).
- **11.5.3. Phát triển Mô hình Dự báo cho Chẩn đoán Chính xác:** Mô hình chẩn đoán đáng tin cậy phải trải qua **thẩm định theo thời gian + ngoại kiểm đa địa lý** (kiểm thử trên các năm sau và bệnh viện độc lập!), đánh giá đồng thời **độ phân biệt** (AUROC, AUPRC), **độ hiệu chuẩn** (điểm Brier, độ dốc hiệu chuẩn $\approx 1,0$) và **Lợi ích Lâm sàng Thực tế** qua **Phân tích Đường cong Quyết định (Decision Curve Analysis — DCA, Lợi ích Ròng trên các ngưỡng hành động lâm sàng!)**.
- **11.5.4. Triển khai Thuật toán ML trong Diễn giải Dữ liệu Y tế:** Tích hợp mô hình đã thẩm định vào quy trình lâm sàng qua **dịch vụ suy luận chuẩn FHIR**, ngưỡng phân tầng nguy cơ rõ ràng (Thấp/Trung bình/Cao gắn với hành động cụ thể) và **giải thích minh bạch (SHAP)**, đồng thời đào tạo bác sĩ tránh **thiên lệch tự động hóa** (tin mù quáng dự báo AI sai) lẫn **ác cảm thuật toán** (phớt lờ cảnh báo AI đúng!).

## 11.6. Diễn giải Hình ảnh Y khoa bằng AI

### 1. Kiến thức cốt lõi
- **11.6.1. Hệ thống AI Phát hiện và Phân loại Bất thường trên Hình ảnh Y khoa:** Thị giác máy tính thực hiện 4 tác vụ cốt lõi: (1) **Phân luồng Cấp cứu / Phân loại** (đẩy ngay các ca **xuất huyết nội sọ, tắc mạch máu lớn đột quỵ [LVO], thuyên tắc phổi, tràn khí màng phổi** lên đầu hàng đợi đọc phim — như Viz.ai, Aidoc, rút ngắn ngoạn mục thời gian lấy huyết khối đột quỵ!); (2) **Phát hiện Đối tượng** (khoanh vùng nốt phổi trên CT liều thấp hoặc polyp đại tràng khi nội soi); (3) **Phân đoạn Ngữ nghĩa** (đo thể tích cơ quan/khối u mức voxel bằng **U-Net / nnU-Net**, như tự động đo Tổng Thể tích Thận [TKV] trong ADPKD hoặc định lượng buồng tim/LGE trên CMR!); và (4) **Tái tạo & Khử nhiễu Hình ảnh** (giảm liều tia CT và tăng tốc chụp MRI!).
- **11.6.2. Học sâu trong X-quang, MRI và CT:**
  - **X-quang Phổi & Nhũ ảnh:** Mô hình DenseNet/ViT đạt độ chính xác ngang bác sĩ chuyên khoa cho tràn khí/lao/tràn dịch; **Thử nghiệm Ngẫu nhiên Có Đối chứng kinh điển MASAI (*Lancet Oncol* 2023, >80.000 phụ nữ)** chứng minh sàng lọc nhũ ảnh có AI hỗ trợ **tăng tỷ lệ phát hiện ung thư vú thêm ~20% đồng thời giảm 44% khối lượng đọc phim của bác sĩ** mà không làm tăng dương tính giả!
  - **Chụp CT:** CNN 3D xuất sắc trong phân luồng thần kinh mạch máu cấp (ICH/LVO), chấm điểm vôi hóa mạch vành, theo dõi nốt phổi Lung-RADS và tầm soát cơ hội loãng xương/thiểu cơ từ CT bụng thường quy!
  - **Chụp MRI:** Tự động phân đoạn u não, phát hiện tổn thương tiền liệt tuyến **PI-RADS**, định lượng buồng tim/sức căng/xơ hóa trên CMR và đánh giá trưởng thành chất trắng não nhi khoa!
- **11.6.3. Công cụ AI Cải thiện Độ chính xác và Tốc độ Chẩn đoán Hình ảnh:** Ngoài độ nhạy độc lập, **đọc kép có AI hỗ trợ** giúp bắt các tổn thương tinh tế dễ bỏ sót do "hiệu ứng thỏa mãn tìm kiếm" (gãy xương thứ hai, tràn khí đỉnh phổi nhỏ, vi vôi hóa vú) và tự động hóa các phép đo lặp lại (đánh giá đáp ứng khối u RECIST, góc vẹo cột sống Cobb, tuổi xương!).
- **11.6.4. Triển khai AI cho Ra quyết định Lâm sàng Dựa trên Hình ảnh:** **BẪY AN TOÀN SỐNG CÒN — Học Đường tắt (Shortcut Learning / Hiệu ứng Clever Hans):** Mạng CNN chẩn đoán hình ảnh có thể đạt độ chính xác nội kiểm cực cao chỉ bằng cách đọc **yếu tố gây nhiễu giả tạo** thay vì tổn thương thực — như **chữ in "PORTABLE" của phim chụp tại giường ICU, hình ảnh ống dẫn lưu màng phổi, hay dấu hiệu riêng của dòng máy chụp**! Biện pháp phòng ngừa bắt buộc: **kiểm chứng bản đồ chú ý Grad-CAM**, **ngoại kiểm đa hãng máy/đa bệnh viện** và **chạy ẩn tiến cứu (shadow validation)** trước khi triển khai chính thức trên PACS!

## 11.7. Xử lý Ngôn ngữ Tự nhiên (NLP) Hồ sơ Bệnh án cho Chẩn đoán Lâm sàng

### 1. Kiến thức cốt lõi
- **11.7.1. Sử dụng NLP Trích xuất Thông tin Trọng yếu từ Bệnh án:** Khoảng **~80% thông tin chẩn đoán lâm sàng giàu giá trị** (thời điểm khởi phát triệu chứng, dấu hiệu hình thái, chi tiết phả hệ gia đình, mô bệnh học, phản ứng phụ thuốc) nằm trong **văn bản tự do không cấu trúc**! **NLP Lâm sàng** hiện đại tiến hóa từ biểu thức chính quy/cTAKES $\rightarrow$ bộ mã hóa Transformer chuyên ngành (**BioBERT, ClinicalBERT, PubMedBERT, GatorTron**) $\rightarrow$ **Mô hình Ngôn ngữ Lớn (LLM)** thực hiện **Nhận diện Thực thể Có tên (NER)**, **Phát hiện Phủ định / Chủ thể (Assertion Detection)** (phân biệt sống còn giữa *"không đau ngực"*, *"mẹ bị ung thư vú"*, *"cần loại trừ hội chứng Marfan"* với bệnh lý đang hiện hữu ở bệnh nhân!!), **Trích xuất Quan hệ Thời gian** và **Liên kết Thực thể** về **SNOMED-CT / UMLS / HPO**!
- **11.7.2. Hệ thống AI Phân tích Ghi chú Bác sĩ và Báo cáo Bệnh nhân:** Các đường ống NLP lâm sàng quét dọc hồ sơ đa chuyên khoa, giấy ra viện, mô tả hình ảnh và tệp PDF xét nghiệm gen — phát hiện kịp thời các khuyến cáo theo dõi bị bỏ quên (như nốt phổi tình cờ hoặc kết quả IHC hội chứng Lynch dương tính chưa được chuyển gửi di truyền!), tự động sàng lọc tiêu chuẩn thử nghiệm lâm sàng và tăng tốc **kiểu hình hóa hệ gen NICU khẩn cấp** (trích xuất tự động EHR sang HPO rút thời gian từ 60 phút xuống <2 phút!).
- **11.7.3. Công cụ AI Tóm tắt và Phân loại Hồ sơ Bệnh án:** Hệ thống thư ký y khoa AI (ambient scribes như Nuance DAX / Abridge) và bộ tóm tắt EHR dùng LLM tổng hợp bệnh án nhiều năm thành bản bàn giao theo vấn đề và tóm tắt dễ hiểu cho người bệnh — đòi hỏi kiểm toán nghiêm ngặt chống **lỗi bỏ sót** (rơi mất tiền sử dị ứng hay nguy cơ di truyền!) và **ảo giác ngoại lai** (bịa ra kết quả xét nghiệm không tồn tại!).
- **11.7.4. NLP Nhận diện Triệu chứng và Chẩn đoán từ Văn bản Lâm sàng:** Trong di truyền lâm sàng, các công cụ NLP chuyên biệt (**ClinPhen, Doc2HPO, PhenoBERT, bộ trích xuất LLM-HPO**) chuyển hóa trực tiếp ghi chú phòng khám thành hồ sơ **HPO** xếp hạng để nạp thẳng vào công cụ ưu tiên biến thể hệ gen (**Exomiser / LIRICAL**), nâng cao mạnh mẽ hiệu suất chẩn đoán bệnh hiếm!

| Lĩnh vực Chẩn đoán AI | Kiến trúc Mô hình Cốt lõi | Ứng dụng Lâm sàng Tiêu biểu | Bẫy Trọng yếu & Biện pháp Kiểm soát |
| :--- | :--- | :--- | :--- |
| **Học máy Bảng & Giải phẫu bệnh** | XGBoost/LightGBM; **ViT + MIL** (PathAI, Paige) | Phân tầng nhiễm khuẩn huyết/AKI; **xơ hóa MASH, PD-L1/HER2, H&E $\rightarrow$ dự báo MSI-H** | Sai biệt nhuộm/máy quét $\rightarrow$ chuẩn hóa màu nhuộm & thẩm định đa lab |
| **Học sâu Hình ảnh Y khoa** | **CNN 2D/3D (ResNet/DenseNet), U-Net/nnU-Net, ViT** | **Phân luồng Đột quỵ LVO / ICH (Viz.ai/Aidoc)**, **Nhũ ảnh MASAI**, đo thể tích CMR/TKV | **Học đường tắt** (chữ PORTABLE/ống dẫn lưu) $\rightarrow$ **Grad-CAM + ngoại kiểm đa hãng máy!** |
| **NLP Lâm sàng & LLM** | **ClinicalBERT / PubMedBERT, LLM Y khoa + RAG** | **NER phủ định/tiền sử gia đình**, **EHR $\rightarrow$ HPO bệnh hiếm (ClinPhen/Doc2HPO)**, tóm tắt bệnh án | **Lỗi phủ định & ảo giác** $\rightarrow$ bộ phân loại khẳng định + **kiểm chứng có trích dẫn nguồn!** |

```mermaid
flowchart TD
    A["Dữ liệu Lâm sàng Không cấu trúc (Tiêu bản WSI + Ảnh PACS X-quang/CT/MRI + Ghi chú EHR Tự do)"] --> B["Giải phẫu bệnh MIL / ViT (PathAI: Xơ hóa, Dấu ấn, H&E->MSI)"]
    A --> C["Chẩn đoán Hình ảnh CNN 3D / U-Net (Phân luồng ICH/LVO, Nhũ ảnh, Đo Thể tích)"]
    A --> D["NLP Lâm sàng / LLM (NER + Phủ định/Tiền sử Gia đình -> HPO / SNOMED)"]
    B --> E["Kiểm toán Giải thích & Hợp lý (Bản đồ Chú ý, Grad-CAM, Trích dẫn Nguồn)"]
    C --> E
    D --> E
    E --> F["Đánh giá Lợi ích Lâm sàng (Hiệu chuẩn, Lợi ích Ròng DCA & Hành động Bác sĩ)"]
```

!!! tip "Điểm lâm sàng cốt yếu — Cảnh giác Học Đường tắt ở AI Hình ảnh VÀ Lỗi Phủ định ở NLP Lâm sàng!"
    Hai lỗi âm thầm bắt buộc kiểm toán ở mọi hệ thống AI chẩn đoán: (1) **Học đường tắt hình ảnh** (CNN đoán bệnh nặng dựa vào nhãn chữ `"PORTABLE"` thay vì nhu mô phổi); và (2) **Lỗi phủ định/chủ thể NLP** (nhầm câu *"mẹ bị ung thư vú BRCA1"* hoặc *"chưa thấy dấu hiệu Marfan"* thành bệnh đang mắc của bệnh nhân!).

### 3. Ca lâm sàng & Phân tích thực hành
> **Tình huống lâm sàng:** Một hệ thống bệnh viện đại học lớn triển khai đường ống an toàn chất lượng kết hợp **NLP Lâm sàng + Giải phẫu bệnh Số** nhằm chặn tình trạng bỏ sót chẩn đoán **Hội chứng Lynch**. Thứ nhất, mô hình MIL trên tiêu bản H&E sàng lọc các ca ung thư đại trực tràng mới mổ có hình thái nghi **MSI-H/dMMR**; thứ hai, bộ máy NLP phát hiện khẳng định quét liên tục phiếu giải phẫu bệnh và ghi chú ung thư tại 8 bệnh viện để đảm bảo mọi bệnh nhân dMMR/MSI-H (*BRAF*-WT / không methyl hóa) đều hoàn tất chuyển gửi tư vấn di truyền. Trong 6 tháng, hệ thống bắt được **14 bệnh nhân ung thư đại trực tràng và nội mạc tử cung dMMR bị bỏ sót** do kết quả IHC nằm chìm trong tệp PDF quét không có lịch hẹn di truyền — phát hiện mới **5 gia đình Hội chứng Lynch** và tầm soát chuỗi kịp thời cho 19 thân nhân có nguy cơ!
>
> **Biện luận chẩn đoán & xử trí:** Thay vì cố "thay thế" bác sĩ giải phẫu bệnh hay bác sĩ di truyền, kết hợp **nhận dạng mẫu giải phẫu bệnh tính toán** với **mạng lưới an toàn NLP trên EHR** giải quyết trực diện một trong những khoảng trống chăm sóc lớn nhất của ung thư học thực tế (lịch sử có tới 40–60% bệnh nhân u dMMR không bao giờ hoàn tất xét nghiệm Lynch dòng mầm!), mang lại **Lợi ích Ròng (Net Benefit)** lâm sàng vượt trội mà không gây mệt mỏi cảnh báo!
>
> **Nguồn trích dẫn & Bằng chứng Ca lâm sàng:** *Tình huống triển khai hệ thống y tế minh họa xây dựng theo mô hình giải phẫu bệnh tính toán dự báo MSI-H/dMMR trực tiếp từ tiêu bản H&E kết hợp theo dõi chuyển tuyến tự động bằng NLP lâm sàng trên EHR cho Hội chứng Lynch.* Bằng chứng nền tảng: Kather JN và cs., Học sâu dự báo mất ổn định vi vệ tinh trực tiếp từ mô bệnh học ung thư tiêu hóa (*Nat Med* 2019; [PMID: 31160815](https://pubmed.ncbi.nlm.nih.gov/31160815/)); Campanella G và cs., Giải phẫu bệnh tính toán chuẩn lâm sàng bằng học sâu giám sát yếu (*Nat Med* 2019; [PMID: 31308507](https://pubmed.ncbi.nlm.nih.gov/31308507/)); Rajpurkar P và cs., AI trong Y tế và Y học (*Nat Med* 2022; [PMID: 35058619](https://pubmed.ncbi.nlm.nih.gov/35058619/)).

---

## Tự lượng giá & Ôn tập nhanh

??? question "Câu hỏi 1: Thử nghiệm ngẫu nhiên có đối chứng kinh điển MASAI (*Lancet Oncology*, 2023) đã chứng minh điều gì về sàng lọc nhũ ảnh ung thư vú có hỗ trợ AI?"
    **Đáp án:** Trên >80.000 phụ nữ tham gia sàng lọc, **phân luồng nhũ ảnh có AI hỗ trợ** (AI định tuyến ca nguy cơ thấp sang đọc đơn và ca nguy cơ cao sang đọc kép kèm đánh dấu vùng nghi ngờ) đã **tăng tỷ lệ phát hiện ung thư vú thêm ~20%** (chủ yếu ung thư xâm lấn và giai đoạn sớm nhỏ) mà **KHÔNG làm tăng tỷ lệ gọi chụp lại dương tính giả**, đồng thời giảm **44%** khối lượng công việc đọc phim của bác sĩ chẩn đoán hình ảnh!

??? question "Câu hỏi 2: Vì sao 'Phát hiện Chủ thể và Phủ định (Experiencer & Negation Assertion Detection)' là bước bắt buộc trước khi nạp triệu chứng trích xuất bằng NLP vào công cụ ưu tiên biến thể bệnh hiếm như Exomiser?"
    **Đáp án:** Ghi chú di truyền lâm sàng luôn chứa đầy các chẩn đoán loại trừ (*"không lệch thủy tinh thể, loại trừ Marfan"*) và kiểu hình của người thân (*"bố bị phình động mạch chủ và điếc"*). Bộ trích xuất từ khóa đơn giản không phân biệt phủ định và chủ thể sẽ bơm hàng loạt thuật ngữ HPO dương tính giả vào **Exomiser**, làm giảm thảm hại độ chính xác xếp hạng gen gây bệnh!


---

## Tài liệu Tham khảo & Nguồn Trích dẫn

1. Rajpurkar P, Chen E, Banerjee O, Topol EJ. AI in health and medicine. *Nat Med*. 2022;28(1):31–38. [PMID: 35058619](https://pubmed.ncbi.nlm.nih.gov/35058619/)
2. Esteva A, Chou K, Yeung S, et al. Deep learning-enabled medical computer vision. *NPJ Digit Med*. 2021;4(1):5. [PMID: 33420381](https://pubmed.ncbi.nlm.nih.gov/33420381/)
3. Campanella G, Hanna MG, Geneslaw L, et al. Clinical-grade computational pathology using weakly supervised deep learning on whole slide images. *Nat Med*. 2019;25(8):1301–1309. [PMID: 31308507](https://pubmed.ncbi.nlm.nih.gov/31308507/)
4. Kather JN, Pearson AT, Halama N, et al. Deep learning can predict microsatellite instability directly from histology in gastrointestinal cancer. *Nat Med*. 2019;25(7):1054–1056. [PMID: 31160815](https://pubmed.ncbi.nlm.nih.gov/31160815/)
5. Lång K, Josefsson V, Larsson AM, et al. Artificial intelligence-supported screen reading versus standard double reading in the Mammography Screening with Artificial Intelligence trial (MASAI): a clinical safety analysis. *Lancet Oncol*. 2023;24(8):936–944. [PMID: 37541274](https://pubmed.ncbi.nlm.nih.gov/37541274/)
6. Singhal K, Azizi S, Tu T, et al. Large language models encode clinical knowledge. *Nature*. 2023;620(7972):172–180. [PMID: 37438534](https://pubmed.ncbi.nlm.nih.gov/37438534/)
