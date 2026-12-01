# 12.4–12.6.4 Thủ thuật Y khoa, Liệu pháp Học máy & Phác đồ Điều trị Thích ứng

!!! abstract "Tình trạng học tập"
    - **Trạng thái:** [ ] Chưa học | [ ] Đang học | [ ] Đã hoàn thành
    - **Tài liệu tham khảo chính:** Maier-Hein L và cs. **Khoa học Dữ liệu Phẫu thuật — Từ Khái niệm đến Chuyển dịch Lâm sàng** (*Med Image Anal* 2022); Hashimoto DA và cs. **AI trong Phẫu thuật** (*Ann Surg* 2018); Gottesman O và cs. **Hướng dẫn Học Tăng cường trong Y tế** (*Nat Med* 2019); Katsoulakis E và cs. **Bản sao Số (Digital Twins) cho Y tế** (*NPJ Digit Med* 2024); Topol EJ. **Ung thư học Chính xác & Thử nghiệm Thích ứng Hỗ trợ AI**.

## 12.4. AI trong Lập kế hoạch và Thực hiện Thủ thuật Y khoa

### 1. Kiến thức cốt lõi
- **12.4.1. Tối ưu hóa Lập lịch Phẫu thuật và Thủ thuật:** Phòng mổ (OR) là nút thắt chi phí cao nhất của bệnh viện. Mô hình học máy dự báo thời lượng ca mổ (XGBoost/LightGBM sử dụng dữ liệu lịch sử từng phẫu thuật viên, phân độ ASA, BMI, bệnh nền và độ phức tạp thủ thuật) chính xác hơn ước lượng truyền thống **~25–40%**, kết hợp **bộ giải tối ưu hóa ràng buộc MILP** (như LeanTaaS iQueue) giúp giảm hủy mổ, giảm quá giờ kiệt sức nhân lực và xếp xen linh hoạt ca mổ cấp cứu!
- **12.4.2. Mô phỏng và Thực hành Thủ thuật Phẫu thuật:** **Tái tạo 3D Cá thể hóa & Bản sao Số Phẫu thuật (Surgical Digital Twins)** chuyển ảnh DICOM CT/MRI tiền phẫu qua **phân đoạn 3D U-Net tự động** thành mô hình giải phẫu VR/AR tương tác và mô hình in 3D — giúp phẫu thuật viên thần kinh, phẫu thuật tim bẩm sinh nhi (như sửa dị tật bất đồng vị/IAA-B phức tạp!) và gan mật diễn tập đường đi mạch máu và diện cắt trước khi rạch da, kèm chấm điểm kỹ năng khách quan tự động (**OSATS/GEARS**) từ video nội soi/robot!
- **12.4.3. Nâng cao Độ chính xác và Hiệu quả Thủ thuật Y khoa:** **Thị giác Máy tính & Thực tế Tăng cường (AR) Trong Mổ** nâng cao an toàn thời gian thực:
  - **Nhận diện Mốc An toàn Nội soi:** Lớp phủ học sâu thời gian thực xác nhận **Góc nhìn An toàn Thiết yếu (Critical View of Safety — CVS)** khi cắt túi mật nội soi (ngăn tổn thương thảm họa đường mật chính!) và tô nổi niệu quản/mạch máu ẩn!
  - **Dẫn đường Robot & Định vị:** Dẫn đường bắt vít cuống sống, robot thay khớp chính xác trục, **phát hiện/phân loại polyp thời gian thực (GI Genius)** khi nội soi tầm soát Lynch/FAP, và **tự động vẽ thể tích xạ trị thích ứng hằng ngày** (bám sát khối u thu nhỏ trong khi bảo vệ tối đa tủy sống/tim!).
- **12.4.4. Điều phối và Quản lý Nguồn lực Phẫu thuật:** Phân tích dự báo chu phẫu ước tính trước 24–72 giờ **nhu cầu giường hồi sức ICU**, **lượng chế phẩm ngân hàng máu**, bộ dụng cụ tiệt trùng và nhân lực phòng hồi tỉnh — ngăn chặn tình trạng hoãn mổ phút chót do tắc nghẽn giường ICU!

## 12.5. Thuật toán Học máy Xác định Liệu pháp Điều trị

### 1. Kiến thức cốt lõi
- **12.5.1. Học máy cho Phác đồ Điều trị Cá thể hóa:** Chuyển từ "một phác đồ trung bình cho tất cả" sang **khớp phác đồ chính xác**: tích hợp NGS mô u soma, đột biến dòng mầm (*BRCA1/2*, *MMR*, *RET*, *VHL*), phiên mã và giải phẫu bệnh số thành mô hình đa omics dự báo đáp ứng điều trị (ví dụ dự báo **đáp ứng hoàn toàn mô bệnh học [pCR]** sau hóa trị tân bổ trợ ung thư vú, **đáp ứng miễn dịch PD-1** vượt xa chỉ số TMB/PD-L1 đơn lẻ, hay **chọn thuốc chống động kinh tối ưu** cho động kinh di truyền!).
- **12.5.2. Thuật toán Dự báo Lựa chọn Liệu pháp Hiệu quả:** Ứng dụng **Suy luận Nhân quả & Học máy Phản thực (Causal & Counterfactual ML)** (ghép điểm xu hướng, trọng số xác suất nghịch đảo, bộ ước lượng bền vững kép, **Rừng Sống còn Nhân quả**) nhằm đánh giá hiệu quả so sánh từ dữ liệu thực tế mà không bị nhiễu chỉ định (confounding by indication) — ước tính mức giảm nguy cơ cá thể cho từng lựa chọn cạnh tranh (ức chế PARP vs. platinum vs. miễn dịch vs. thử nghiệm lâm sàng)!
- **12.5.3. Hệ thống Thích ứng Điều trị Thời gian thực:** **Học Tăng cường Ngoại tuyến (Offline Reinforcement Learning — RL)** (như công trình *AI Clinician*, *Nat Med* 2018 tối ưu bù dịch và vận mạch sốc nhiễm khuẩn ICU; RL xạ trị và định liều ung thư thích ứng) mô hình hóa điều trị tuần tự thành **Quy trình Quyết định Markov (MDP)** nhằm tối đa hóa sống còn dài hạn. **QUY TẮC AN TOÀN SỐNG CÒN (Gottesman và cs., *Nat Med* 2019):** **TUYỆT ĐỐI KHÔNG triển khai Offline RL tự chủ chỉ từ nhật ký hồ sơ quan sát!** Ngoại suy sang liều/trạng thái ít gặp có thể sinh khuyến nghị nguy hiểm — bắt buộc có **Đánh giá Ngoài Chính sách (OPE)**, rào chắn bảo thủ và thử nghiệm chạy ẩn có bác sĩ kiểm duyệt!
- **12.5.4. Phân tích Hiệu quả các Lựa chọn Điều trị Khác nhau:** **Thử nghiệm Nền tảng Thích ứng Đa nhánh Bayes** (như **I-SPY 2** trong ung thư vú, **GBM AGILE** trong u nguyên bào thần kinh đệm) kết hợp dự báo đáp ứng dấu ấn sinh học ML với **Phân nhóm Ngẫu nhiên Thích ứng theo Đáp ứng (RAR)** — giúp thuốc khớp dấu ấn sinh học tốt nghiệp nhanh hơn hàng năm và loại bỏ sớm nhánh vô ích!

## 12.6. Khả năng Thích ứng và Cập nhật Liên tục Phác đồ Điều trị bằng AI

### 1. Kiến thức cốt lõi
- **12.6.1. Rà soát và Cập nhật Động Phác đồ Điều trị:** Hướng dẫn lâm sàng dạng PDF tĩnh truyền thống thường chậm hơn bằng chứng mới từ 3–7 năm. **Hướng dẫn Lâm sàng Sống (Living Clinical Guidelines)** hỗ trợ bởi **đường ống giám sát y văn AI** (sàng lọc tự động PubMed/tiền bản in, trích xuất PICO và tổng hợp phân tích gộp nhanh) liên tục gắn cờ các thử nghiệm Pha 3 làm thay đổi thực hành (*BRCA* OlympiA, *VHL* belzutifan, *SOD1* tofersen) để hội đồng chuyên gia cập nhật chỉ trong vài tuần!
- **12.6.2. Thích ứng Phác đồ với Phát hiện và Dữ liệu Mới:** Trong **Hệ thống Y tế Tự học (Learning Health Systems — LHS)**, kết cục thực tế ẩn danh của mỗi bệnh nhân được phản hồi ngược vào vòng lặp bằng chứng kiểm toán — cho phép tinh chỉnh phác đồ ngay khi phát hiện **độc tính phân nhóm mới, đột biến kháng thuốc mới** (như đột biến *ESR1* hoặc đột biến đảo ngược *BRCA* phát hiện trên ctDNA dọc!), hoặc cập nhật phân loại biến thể ClinVar!
- **12.6.3. Cá thể hóa Liên tục Quá trình Điều trị:** **Bản sao Số Bệnh nhân (Patient Digital Twins)** — mô hình tính toán kết hợp cơ chế sinh lý + ML cập nhật liên tục từ xét nghiệm, hình ảnh, hệ gen và thiết bị đeo — cho phép mô phỏng kịch bản *"giả sử nếu..."* (ví dụ mô phỏng *in silico* giảm liều, đổi thuốc, hay xác định vị trí đốt điện tối ưu cho nhanh thất trên **Bản sao Số Tim mạch từ CMR** ở bệnh cơ tim di truyền!) trước khi can thiệp trên người bệnh thật!
- **12.6.4. Đáp ứng Thích ứng trước Biến đổi Tình trạng Bệnh nhân:** Động cơ phác đồ động điều chỉnh điều trị dọc theo diễn tiến bệnh: **ung thư học thích ứng dẫn đường bằng ctDNA** (nâng bậc điều trị ngay khi tái phát phân tử MRD nhiều tháng trước khi u hiện trên CT, hoặc giảm thang hóa trị bổ trợ an toàn khi ctDNA âm tính bền vững!), hiệu chỉnh động điều trị suy tim/insulin và tự động kích hoạt **tái phân tích WES/WGS** bất cứ khi nào xuất hiện kiểu hình HPO mới ở bệnh nhân bệnh hiếm chưa có chẩn đoán!

| Trụ cột AI Thủ thuật / Thích ứng | Phương pháp Thuật toán Cốt lõi | Ví dụ Lâm sàng / Phẫu thuật Cụ thể | Rào chắn An toàn Lâm sàng Bắt buộc |
| :--- | :--- | :--- | :--- |
| **Tối ưu Phòng mổ & Nguồn lực** | Dự báo thời lượng XGBoost + Lập lịch MILP | LeanTaaS lập lịch OR + dự báo giường ICU/ngân hàng máu | Dự phòng công suất cho cấp cứu chấn thương/sản khoa |
| **Thị giác Trong mổ & Bản sao Số** | Phân đoạn 3D U-Net, AR phủ lớp, CNN thời gian thực | **Critical View of Safety** (cắt túi mật), **GI Genius**, **Bản sao Số Tim mạch VT** | Độ trễ thực cực thấp (<50 ms) & quyền quyết định tối hậu của phẫu thuật viên |
| **Học máy Nhân quả & Offline RL** | Causal Forests, Doubly Robust, Offline RL có Ràng buộc | Hiệu quả Điều trị Cá thể hóa (ITE); dịch/vận mạch sốc nhiễm khuẩn ICU | **Không tin Offline RL chưa thẩm định** $\rightarrow$ OPE chặt + bác sĩ ký duyệt! |
| **Phác đồ Sống & Thích ứng** | AI Trích xuất PICO + ctDNA MRD + Thử nghiệm Bayes | **I-SPY 2**, **ung thư dẫn đường ctDNA**, **Hướng dẫn Sống**, **LHS** | Quản trị hội đồng chuyên môn + giám sát trôi dịch FDA PCCP |

```mermaid
flowchart TD
    A["Hồ sơ Bệnh nhân Đa phương thức Nền (Hệ gen, Hình ảnh, Xét nghiệm, Bệnh nền)"] --> B["Lập Kế hoạch & Chọn Liệu pháp (Bản sao Số 3D, Học máy Nhân quả ITE, Hướng dẫn Sống)"]
    B --> C["Thực hiện Thủ thuật & Phác đồ Khởi đầu (Dẫn đường AR / Định liều Chính xác)"]
    C --> D["Tín hiệu Phản hồi Dọc (ctDNA MRD Chuỗi, Thiết bị Đeo, Xét nghiệm, ePRO, HPO Mới)"]
    D --> E["Động cơ AI Thích ứng (Cập nhật Bayes / Mô phỏng Bản sao Số / Hệ thống Y tế Tự học)"]
    E --> F{"Phát hiện Thay đổi Đáp ứng / Kháng thuốc / Độc tính?"}
    F -- "Có" --> G["Điều chỉnh Phác đồ Động (Đổi Thuốc, Nâng/Hạ Thang, Tái phân tích Hệ gen)"]
    G --> C
    F -- "Không (Đáp ứng Tối ưu)" --> H["Tiếp tục Theo dõi & Phản hồi Kết cục Ẩn danh vào Vòng Bằng chứng Sống"]
```

!!! tip "Điểm lâm sàng cốt yếu — Học Tăng cường Ngoại tuyến (Offline RL) Có thể Gợi ý Liều Nguy hiểm Nếu Thiếu Ràng buộc Bảo thủ!"
    Như cảnh báo trên *Nature Medicine* (Gottesman và cs., 2019), Offline RL huấn luyện trên hồ sơ ICU hồi cứu rất dễ mắc **lệch phân bố** — nếu bác sĩ hiếm khi truyền 0 mL dịch cho bệnh nhân tụt huyết áp, thuật toán có thể suy diễn sai rằng "không truyền dịch" có điểm thưởng cao chỉ vì dữ liệu thưa nhiễu! Luôn bắt buộc có **giới hạn an toàn bảo thủ, Đánh giá Ngoài Chính sách (OPE) và giám sát lâm sàng tiến cứu**.

### 3. Ca lâm sàng & Phân tích thực hành
> **Tình huống lâm sàng:** Một phụ nữ 51 tuổi mắc **ung thư vú ER+/HER2- giai đoạn III có đột biến dòng mầm *BRCA2*** hoàn tất hóa trị tân bổ trợ và phẫu thuật, sau đó bước vào **phác đồ theo dõi ung thư thích ứng hỗ trợ AI** kết hợp **Bản sao Số dọc**, **theo dõi ctDNA MRD đặc hiệu khối u** và **hướng dẫn sống NCCN/hệ gen**. Chín tháng sau mổ, khi phim CT định kỳ và CA 15-3 vẫn hoàn toàn bình thường, xét nghiệm sinh thiết lỏng ctDNA chuyển dương tính và phát hiện đột biến soma kháng thuốc mới trên miền gắn phối tử ***ESR1*** (`p.Tyr537Ser`, gây kháng thuốc ức chế aromatase!).
>
> **Biện luận chẩn đoán & xử trí:** Thay vì chờ thêm 6–12 tháng tới khi di căn hiện rõ trên CT trong lúc vẫn dùng thuốc ức chế aromatase đã mất tác dụng, **động cơ phác đồ thích ứng** tổng hợp trạng thái *BRCA2* dòng mầm, động học ctDNA tăng và đột biến soma *ESR1* mới — cảnh báo Hội đồng U Phân tử thảo luận chuyển đổi sớm sang **thuốc SERD đường uống (elacestrant)** hoặc **ức chế PARP / thử nghiệm lâm sàng** theo dữ liệu sống (mô hình PADA-1/SERENA-6!). Đây chính là bước chuyển từ phác đồ tĩnh cứng nhắc sang **y học chính xác thích ứng liên tục theo dấu ấn sinh học**!
>
> **Nguồn trích dẫn & Bằng chứng Ca lâm sàng:** *Tình huống ung thư học thích ứng minh họa xây dựng theo thử nghiệm Pha 3 ngẫu nhiên PADA-1 chứng minh lợi ích lâm sàng của việc chuyển đổi liệu pháp nội tiết sớm khi phát hiện đột biến ESR1 tăng trên sinh thiết lỏng ctDNA trước khi tiến triển hình ảnh, kết hợp khung Bản sao Số và Hướng dẫn Lâm sàng Sống.* Bằng chứng nền tảng: Bidard FC và cs., Thử nghiệm Pha 3 ngẫu nhiên PADA-1 (*Lancet Oncol* 2022; [PMID: 36183733](https://pubmed.ncbi.nlm.nih.gov/36183733/)); Katsoulakis E và cs., Tổng quan Bản sao Số trong Y tế (*NPJ Digit Med* 2024; [PMID: 38519626](https://pubmed.ncbi.nlm.nih.gov/38519626/)); Gottesman O và cs., Hướng dẫn Học Tăng cường trong Y tế (*Nat Med* 2019; [PMID: 30617332](https://pubmed.ncbi.nlm.nih.gov/30617332/)).

---

## Tự lượng giá & Ôn tập nhanh

??? question "Câu hỏi 1: Vì sao 'Học máy Nhân quả' (ước tính Hiệu quả Điều trị Cá thể hóa / CATE) vượt trội hơn mô hình dự báo nguy cơ thông thường khi lựa chọn giữa hai phác đồ cạnh tranh từ dữ liệu bệnh án quan sát?"
    **Đáp án:** Học máy có giám sát thông thường chỉ dự báo **nguy cơ tiên lượng** (*"ai dễ tái phát?"*), KHÔNG cho biết **ai hưởng lợi hơn từ Thuốc A so với Thuốc B** — hơn nữa dữ liệu EHR quan sát bị **nhiễu theo chỉ định (confounding by indication)** rất nặng (bệnh nhân nặng hơn được kê thuốc mạnh hơn, khiến thuốc hiệu quả trông giả tạo như có hại!). **Học máy Nhân quả** (Causal Forests, bộ ước lượng bền vững kép) hiệu chỉnh nhiễu chọn lựa điều trị để ước tính **lợi ích phản thực cá thể hóa**, dẫn đường lựa chọn thuốc chính xác!

??? question "Câu hỏi 2: 'Bản sao Số Tim mạch (Cardiac Digital Twin)' dựng từ cộng hưởng từ tim (CMR) và dữ liệu bệnh cơ tim di truyền giúp cải thiện thủ thuật triệt đốt nhịp nhanh thất (VT) như thế nào?"
    **Đáp án:** Kết hợp phân đoạn học sâu 3D vùng sẹo và vùng ranh giới xơ hóa **LGE trên CMR** với phương trình điện sinh lý cá thể hóa, **Bản sao Số Tim mạch** mô phỏng tạo nhịp ảo *in silico* TRƯỚC KHI làm thủ thuật — xác định chính xác các vòng vào lại VT và vị trí đốt tối thiểu cần thiết, rút ngắn thời gian thủ thuật, giảm tia X và hạ tỷ lệ tái phát loạn nhịp!


---

## Tài liệu Tham khảo & Nguồn Trích dẫn

1. Maier-Hein L, Eisenmann M, Sarikaya D, et al. Surgical data science – from concepts toward clinical translation. *Med Image Anal*. 2022;76:102306. [PMID: 34879287](https://pubmed.ncbi.nlm.nih.gov/34879287/)
2. Hashimoto DA, Rosman G, Rus D, Meireles OR. Artificial Intelligence in Surgery: Promises and Perils. *Ann Surg*. 2018;268(1):70–76. [PMID: 29389679](https://pubmed.ncbi.nlm.nih.gov/29389679/)
3. Gottesman O, Johansson F, Komorowski M, et al. Guidelines for reinforcement learning in healthcare. *Nat Med*. 2019;25(1):16–18. [PMID: 30617332](https://pubmed.ncbi.nlm.nih.gov/30617332/)
4. Katsoulakis E, Wang Q, Wu H, et al. Digital twins for health: a scoping review. *NPJ Digit Med*. 2024;7(1):77. [PMID: 38519626](https://pubmed.ncbi.nlm.nih.gov/38519626/)
5. Prakosa A, Arevalo HJ, Deng D, et al. Personalized virtual-heart technology for guiding the ablation of infarct-related ventricular tachycardia. *Nat Biomed Eng*. 2018;2(10):732–740. [PMID: 30847259](https://pubmed.ncbi.nlm.nih.gov/30847259/)
6. Bidard FC, Hardy-Bessard AC, Dalenc F, et al. Switch to fulvestrant and palbociclib versus no switch in advanced breast cancer with rising ESR1 mutation during aromatase inhibitor and palbociclib therapy (PADA-1): a randomised, open-label, multicentre, phase 3 trial. *Lancet Oncol*. 2022;23(11):1367–1377. [PMID: 36183733](https://pubmed.ncbi.nlm.nih.gov/36183733/)
