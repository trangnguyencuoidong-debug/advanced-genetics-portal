# 1.5.1–1.8 Di truyền Mendel

!!! abstract "Tình trạng học tập"
    - **Trạng thái:** [ ] Chưa học | [ ] Đang học | [ ] Đã hoàn thành
    - **Tài liệu tham khảo chính:** Bennett RL và cs. Cập nhật chuẩn hóa danh pháp phả hệ người của NSGC (*J Genet Couns* 2022); Nussbaum RL và cs. *Thompson & Thompson Genetics in Medicine* (Ấn bản thứ 9, 2023); Cơ sở dữ liệu OMIM; Đánh giá hiệu lực gen-bệnh & quy luật di truyền của ClinGen.

## 1.5.1. Các pha và Định luật Di truyền Mendel

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** Di truyền Mendel cổ điển dựa trên định luật **Phân ly** (hai alen tại một locus tách đều nhau trong giảm phân sao cho mỗi giao tử chỉ nhận một alen) và định luật **Phân ly độc lập** (các alen nằm trên nhiễm sắc thể không tương đồng phân ly độc lập, chịu ảnh hưởng bởi liên kết gen và tái tổ hợp khi nằm gần nhau trên cùng nhiễm sắc thể). Trong di truyền lâm sàng hiện đại, việc xác định **pha alen (allelic phase)** — tức hai biến thể dị hợp tử trên cùng một gen nằm trên cùng một nhiễm sắc thể (*dạng cis*) hay trên hai nhiễm sắc thể tương đồng đối diện (*dạng trans*) — là bước bắt buộc để khẳng định trạng thái bệnh lý hai alen.
- **Gen / Dấu ấn / Thuật toán liên quan:** Phân tích liên kết (điểm LOD $\ge 3,0$ xác nhận liên kết), phân pha haplotype qua phân ly bộ ba bố-mẹ-con, giải trình tự đọc dài (PacBio HiFi / Oxford Nanopore), hoặc phân pha trực tiếp dựa trên cùng một đoạn đọc khi hai biến thể nằm gần nhau.
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Phát hiện hai biến thể gây bệnh trên một gen lặn nhiễm sắc thể thường (như *CFTR* hoặc *ABCA4*) ở một mẫu bệnh nhân đơn lẻ **chưa đủ khẳng định bệnh** cho đến khi chứng minh được cấu hình *dạng trans*; nếu cả hai biến thể nằm cùng *dạng cis* (alen phức hợp), bệnh nhân thực chất chỉ là người lành mang gen!

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Bắt buộc bất cứ khi nào phát hiện hai biến thể dị hợp tử trên một gen bệnh di truyền lặn, khi đánh giá tiêu chuẩn **PM3** của ACMG/AMP (phát hiện *dạng trans* với biến thể gây bệnh), hoặc khi phân biệt biến thể phát sinh mới (*de novo*) với biến thể di truyền từ bố/mẹ.
- **Quy trình / Diễn giải kết quả:** Thực hiện xét nghiệm đích cho bố và mẹ (Sanger hoặc trio-WES) nhằm xác nhận một biến thể từ mẹ và một biến thể từ bố; trường hợp không có mẫu bố mẹ, sử dụng giải trình tự đọc dài hoặc phân pha trên cDNA/RNA.

## 1.6. Di truyền Trội Nhiễm sắc thể Thường

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** Chỉ cần một biến thể gây bệnh trên một bản sao nhiễm sắc thể thường đã đủ biểu hiện bệnh (người dị hợp tử mắc bệnh). Cơ chế phân tử bao gồm **thiếu hụt đơn bội** (mất 50% protein chức năng, ví dụ *LDLR*, các alen mất chức năng *FBN1*), **hiệu ứng trội âm tính** (tiểu đơn vị đột biến làm hỏng cả phức hợp đa tiểu đơn vị, như đột biến thay thế glycine trên *COL1A1* trong tạo xương bất toàn), và **tăng chức năng** (hoạt hóa liên tục hoặc kết tụ độc tế bào, như *FGFR3* trong bất sản sụn, *HTT* trong bệnh Huntington).
- **Gen / Dấu ấn / Thuật toán liên quan:** Bệnh trội kinh điển: *FBN1* (hội chứng Marfan), *PKD1/PKD2* (thận đa nang trội), *BRCA1/BRCA2* (HBOC), *MYH7/MYBPC3* (bệnh cơ tim phì đại), *NF1* (u xơ thần kinh loại 1), *FGFR3* (bất sản sụn).
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:**
  - **Truyền dọc qua các thế hệ**, tỷ lệ nam nữ tương đương, **có truyền từ bố sang con trai** (loại trừ di truyền liên kết X), và **nguy cơ di truyền 50%** cho mỗi thai kỳ của người dị hợp tử mắc bệnh.
  - Các yếu tố gây nhiễu lâm sàng gồm **độ thấm không hoàn toàn / phụ thuộc tuổi** (ví dụ *BRCA1*, *MYBPC3*, *HTT*), **độ biểu hiện thay đổi** (ví dụ *NF1*, *FBN1*), tỷ lệ **đột biến phát sinh mới (*de novo*) cao** (>80% trong bất sản sụn, liên quan tuổi bố cao do chọn lọc tinh nguyên bào ích kỷ), và **khảm tế bào mầm ở bố/mẹ** (nguy cơ tái mắc 1–5% dù xét nghiệm máu bố mẹ âm tính).

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Phả hệ đa thế hệ có truyền dọc, hoặc ca bệnh nặng đơn lẻ gợi ý biến thể phát sinh mới (*de novo*).
- **Quy trình / Diễn giải kết quả:** Thăm khám kỹ bố mẹ trông có vẻ "khỏe mạnh" (lâm sàng, hình ảnh học, xét nghiệm đích) để phân biệt đột biến *de novo* thực sự với độ thấm giảm hoặc biểu hiện nhẹ; hiện tượng "nhảy cóc thế hệ" trong bệnh trội thực chất do độ thấm không hoàn toàn.

## 1.7. Di truyền Lặn Nhiễm sắc thể Thường

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** Cả hai alen của một gen trên nhiễm sắc thể thường đều phải mang biến thể gây bệnh (đồng hợp tử hoặc **dị hợp tử kép** ***dạng trans***) mới biểu hiện bệnh, điển hình theo cơ chế **mất chức năng** enzym, protein vận chuyển hoặc protein cấu trúc (trong đó một alen bình thường cung cấp ~50% hoạt tính là đủ duy trì sinh lý bình thường ở người lành mang gen).
- **Gen / Dấu ấn / Thuật toán liên quan:** Bệnh lặn kinh điển: *CFTR* (xơ nang), *SMN1* (teo cơ tủy), *PAH* (phenylketon niệu), *HBB* (thalassemia beta / hồng cầu hình liềm), *GJB2* (điếc bẩm sinh không hội chứng DFNB1), *CYP21A2* (tăng sản thượng thận bẩm sinh thiếu 21-hydroxylase). Định luật cân bằng Hardy-Weinberg ($p^2 + 2pq + q^2 = 1$) giúp ước tính tần suất người lành mang gen ($2pq \approx 2q$) từ tỷ lệ mắc bệnh ($q^2$).
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:**
  - **Mô hình phả hệ nằm ngang** (anh chị em cùng một thế hệ mắc bệnh với bố mẹ mang gen khỏe mạnh); mỗi thai kỳ có **25% mắc bệnh**, **50% người lành mang gen**, và **25% hoàn toàn bình thường**.
  - **Hôn nhân cận huyết** làm tăng xác suất đồng hợp tử cùng nguồn gốc (**tự đồng hợp — autozygosity**) cho các alen lặn hiếm; trong khi đó hiện tượng **giả trội (pseudodominance)** xảy ra khi người bệnh đồng hợp tử kết hôn với người lành mang gen (50% con mắc bệnh, dễ nhầm với di truyền trội!).
  - **Lưỡng bội đơn nguồn đồng nhất (uniparental isodisomy — UPD)** có thể gây bệnh lặn ngay cả khi chỉ *một* trong hai bố mẹ mang gen (ví dụ đồng lưỡng bội mẹ NST 7 gây đồng hợp tử *CFTR*).

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Nhiều anh chị em mắc bệnh có bố mẹ khỏe mạnh, gia đình cận huyết, nhóm dân số có hiệu ứng sáng lập (ví dụ vành đai thalassemia Đông Nam Á, Địa Trung Hải, Do Thái Ashkenazi), và sàng lọc người lành mang gen tiền hôn nhân/tiền mang thai mở rộng.
- **Quy trình / Diễn giải kết quả:** Luôn xác nhận pha *trans* qua xét nghiệm bố mẹ, khai thác các **vùng đồng hợp tử kéo dài (ROH)** trên vi mảng SNP hoặc WES để ưu tiên tìm gen lặn ở gia đình cận huyết, và ghi nhớ rằng anh chị em khỏe mạnh của bệnh nhân bệnh lặn có **xác suất 2/3 là người lành mang gen** (xác suất có điều kiện Bayes loại trừ nhóm 1/4 mắc bệnh).

## 1.8. Di truyền Liên kết Nhiễm sắc thể X

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** Gen trên nhiễm sắc thể X có quy luật truyền bất đối xứng vì nam giới ở trạng thái **bán hợp tử** (`XY`, chỉ 1 bản sao X) còn nữ giới có hai bản sao X (`XX`) chịu tác động của quá trình **bất hoạt nhiễm sắc thể X ngẫu nhiên (XCI / hiện tượng Lyon)** thời kỳ phôi do lncRNA *XIST* tại Xq13.2 khởi phát.
  - **Lặn liên kết X (XLR):** Chủ yếu ảnh hưởng nam giới bán hợp tử; truyền qua mẹ mang gen không triệu chứng hoặc biểu hiện nhẹ. **Tuyệt đối không truyền từ bố sang con trai**; bố mắc bệnh truyền biến thể cho **100% con gái** (người mang gen bắt buộc) và **0% con trai**.
  - **Trội liên kết X (XLD):** Ảnh hưởng cả hai giới, tỷ lệ nữ mắc thường gấp ~2 lần nam và mức độ thường nhẹ hơn; một số bệnh XLD gây **chết phôi nam** (như hội chứng Rett *MECP2*, sắc tố dầm dề *IKBKG*, hội chứng Goltz *PORCN*), tạo phả hệ chỉ có nữ mắc bệnh kèm tiền sử sẩy thai nam.
- **Gen / Dấu ấn / Thuật toán liên quan:** XLR: *DMD* (loạn dưỡng cơ Duchenne/Becker), *F8/F9* (Hemophilia A/B), *GLA* (bệnh Fabry), *OTC* (thiếu hụt ornithine transcarbamylase), *FMR1* (hội chứng X dễ gãy). XLD: *PHEX* (còi xương hạ phosphat liên kết X), *MECP2* (hội chứng Rett), *COL4A5* (hội chứng Alport).
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Di truyền lâm sàng hiện đại ngày càng hạn chế dán nhãn cứng nhắc "lặn hay trội liên kết X" cho các bệnh như **bệnh Fabry (*GLA*)**, **thiếu hụt *OTC*** hay **hội chứng Alport (*COL4A5*)**, bởi phụ nữ dị hợp tử vẫn thường xuất hiện triệu chứng thực thể rõ rệt do **bất hoạt X lệch (skewed X-inactivation)** ưu tiên bất hoạt NST X lành hoặc thể khảm tế bào. Phụ nữ mang gen *DMD* vẫn có **nguy cơ 8–18% mắc bệnh cơ tim giãn** suốt đời và cần theo dõi tim mạch định kỳ!

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Phả hệ có cậu/cháu trai phía ngoại mắc bệnh mà không thấy truyền bố-sang-con-trai, hoặc hội chứng thần kinh/da liễu chỉ gặp ở nữ biểu hiện dọc theo đường Blaschko (thể khảm chức năng do XCI).
- **Quy trình / Diễn giải kết quả:** Áp dụng **tính toán nguy cơ Bayes** (kết hợp xác suất tiên nghiệm phả hệ với dấu ấn sinh hóa có điều kiện như men CK ở mẹ trong *DMD* hoặc yếu tố VIII trong *F8* khi chưa xét nghiệm được đột biến); tuyệt đối không trấn an phụ nữ mang biến thể *DMD*, *GLA*, *COL4A5* hoặc *OTC* rằng họ hoàn toàn "vô can".

| Quy luật Di truyền | Dấu ấn Phả hệ Đặc trưng | Nguy cơ Con (Cặp phối ngẫu kinh điển) | Bẫy lâm sàng & Yếu tố điều biến | Ví dụ Gen Kinh điển |
| :--- | :--- | :--- | :--- | :--- |
| **Trội NST thường (AD)** | Truyền dọc liên tục; có truyền bố–con trai; Nam ≈ Nữ | 50% mắc bệnh (Aa × aa) | Độ thấm không hoàn toàn, biểu hiện thay đổi, đột biến *de novo*, khảm tế bào mầm | *FBN1*, *BRCA1*, *MYBPC3*, *PKD1*, *FGFR3* |
| **Lặn NST thường (AR)** | Nằm ngang (anh chị em); bố mẹ khỏe mạnh; tăng cao khi cận huyết | 25% mắc bệnh, 50% mang gen, 25% bình thường (Aa × Aa) | Giả trội, alen phức hợp *cis* (phải phân pha!), đồng lưỡng bội đơn nguồn (UPD) | *CFTR*, *SMN1*, *HBB*, *GJB2*, *CYP21A2* |
| **Lặn liên kết X (XLR)** | Nam mắc qua dòng mẹ; **không truyền bố–con trai** | Mẹ mang gen: 50% con trai bệnh, 50% con gái mang gen. Bố bệnh: 100% con gái mang gen, 0% con trai | Nữ dị hợp tử có triệu chứng (bất hoạt X lệch, Turner `45,X`, chuyển đoạn X–NST thường) | *DMD*, *F8*, *F9*, *OTC*, *ABCD1* |
| **Trội liên kết X (XLD)** | Bố bệnh truyền cho **100% con gái, 0% con trai**; nữ thường mắc gấp ~2 lần | Mẹ bệnh: 50% mọi con. Bố bệnh: 100% con gái, 0% con trai | Chết phôi nam (*MECP2*, *IKBKG*); nữ thường biểu hiện nhẹ/thay đổi do XCI | *PHEX*, *MECP2*, *IKBKG*, *COL4A5* |

```mermaid
flowchart TD
    A["Phân tích Phả hệ 3 thế hệ"] --> B{"Có truyền từ Bố sang Con trai không?"}
    B -- "Có" --> C["Loại trừ Di truyền liên kết X & Ty thể"]
    C --> D{"Truyền dọc qua nhiều thế hệ?"}
    D -- "Có" --> E["Trội NST thường (Đánh giá độ thấm & biểu hiện)"]
    D -- "Không (Cùng 1 thế hệ / Cận huyết)" --> F["Lặn NST thường (Xác nhận pha dạng Trans)"]
    B -- "Không" --> G{"Bố bệnh truyền cho 100% Con gái & 0% Con trai?"}
    G -- "Có" --> H["Trội liên kết X (Đánh giá chết phôi nam / XCI)"]
    G -- "Không" --> I{"Chủ yếu Nam mắc qua dòng mẹ?"}
    I -- "Có" --> J["Lặn liên kết X (Tầm soát nữ mang gen có triệu chứng)"]
    I -- "Không" --> K["Đánh giá AD giảm độ thấm, AR hoặc Di truyền ty thể"]
```

!!! tip "Điểm lâm sàng cốt yếu — Luôn xác nhận pha *dạng trans* trước khi kết luận bệnh lặn hai alen"
    Hai biến thể gây bệnh trên một gen lặn NST thường ở kết quả chỉ xét nghiệm bệnh nhân **chưa xác nhận chẩn đoán** cho đến khi xét nghiệm bố mẹ hoặc phân pha đọc dài chứng minh chúng nằm trên hai nhiễm sắc thể đối diện (*dạng trans*).

### 3. Ca lâm sàng & Phân tích thực hành
> **Tình huống lâm sàng:** Một bé trai 7 tuổi có yếu cơ gốc chi tiến triển, dấu hiệu Gowers dương tính, giả phì đại cơ bắp chân và nồng độ creatine kinase (CK) huyết thanh đạt 18.400 U/L. Kỹ thuật MLPA phát hiện mất đoạn lệch khung từ exon 45 đến exon 50 gen *DMD*. Mẹ bé 32 tuổi có cơ lực bình thường, CK tăng nhẹ (310 U/L) và gia đình chưa ai mắc bệnh cơ; xét nghiệm MLPA đích xác nhận người mẹ mang dị hợp tử mất đoạn exon 45–50 gen *DMD*.
>
> **Biện luận chẩn đoán & xử trí:** Vì người mẹ là người mang gen dị hợp tử liên kết X đã được xác nhận, mỗi lần mang thai con trai sau này có **50% nguy cơ mắc loạn dưỡng cơ Duchenne**, và mỗi lần mang thai con gái có **50% nguy cơ mang gen**. Quan trọng hơn, chăm sóc lâm sàng cho người mẹ **không dừng ở tư vấn sinh sản**: phụ nữ mang biến thể *DMD* đối mặt với **nguy cơ 8–18% mắc bệnh cơ tim giãn** suốt đời (thường độc lập với tình trạng yếu cơ vân) do khảm tế bào cơ tim từ bất hoạt NST X. Khuyến cáo thực hiện **siêu âm tim hoặc cộng hưởng từ tim (CMR)** nền và định kỳ mỗi 3–5 năm cho người mẹ, đồng thời tư vấn xét nghiệm chuỗi cho các chị em gái và nữ giới phía ngoại.
>
> **Nguồn trích dẫn & Bằng chứng Ca lâm sàng:** Ca giảng dạy minh họa xây dựng trên các đoàn hệ theo dõi tim mạch ở phụ nữ mang gen dị hợp tử *DMD* ([OMIM #310200](https://omim.org/entry/310200)). Bằng chứng nền tảng: Birnkrant DJ và cs., Chẩn đoán và quản lý loạn dưỡng cơ Duchenne, Phần 2 — khuyến cáo siêu âm tim/CMR cho phụ nữ mang gen *DMD* (*Lancet Neurol* 2018; [PMID: 29395990](https://pubmed.ncbi.nlm.nih.gov/29395990/)); Arbelo E và cs., Hướng dẫn ESC 2023 về Bệnh Cơ tim (*Eur Heart J* 2023; [PMID: 37622657](https://pubmed.ncbi.nlm.nih.gov/37622657/)).

---

## Tự lượng giá & Ôn tập nhanh

??? question "Câu hỏi 1: Hai vợ chồng khỏe mạnh sinh một con mắc bệnh xơ nang di truyền lặn NST thường (dị hợp tử kép *CFTR*). Xác suất để cô con gái 8 tuổi hoàn toàn khỏe mạnh của họ là người lành mang gen dị hợp tử là bao nhiêu?"
    **Đáp án:** **2/3 (66,7%)**. Trước khi biết kiểu hình cô bé, tỷ lệ phân ly Mendel là `1/4 AA : 2/4 Aa : 1/4 aa`. Vì cô bé khỏe mạnh (loại trừ kiểu gen mắc bệnh `1/4 aa`), xác suất có điều kiện để cô bé mang gen (`Aa`) là `(2/4) / (3/4) = 2/3`.

??? question "Câu hỏi 2: Một bé gái 6 tuổi biểu hiện đầy đủ bệnh cảnh loạn dưỡng cơ Duchenne kinh điển (CK 16.000 U/L) và mang mất đoạn dị hợp tử gen *DMD*. Hãy nêu ba cơ chế di truyền giải thích việc bệnh lặn liên kết X biểu hiện toàn diện ở nữ giới."
    **Đáp án:** (1) **Bất hoạt nhiễm sắc thể X lệch cực độ (skewed X-inactivation)** ưu tiên bất hoạt nhiễm sắc thể X bình thường; (2) **Hội chứng Turner (`45,X`)** khiến NST X mang đột biến ở trạng thái bán hợp tử; hoặc (3) **Chuyển đoạn cân bằng X–NST thường** cắt ngang gen *DMD* tại Xp21, trong đó tế bào chọn lọc bất hoạt NST X nguyên vẹn nhằm bảo toàn cân bằng liều lượng NST thường (ngoài ra cần loại trừ đồng hợp tử/dị hợp tử kép *DMD* hoặc hội chứng kháng androgen hoàn toàn `46,XY`).


---

## Tài liệu Tham khảo & Nguồn Trích dẫn

1. Birnkrant DJ, Bushby K, Bann CM, et al. Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone health, and orthopaedic management. *Lancet Neurol*. 2018;17(4):347–361. [PMID: 29395990](https://pubmed.ncbi.nlm.nih.gov/29395990/)
2. Arbelo E, Protonotarios A, Gimeno JR, et al. 2023 ESC Guidelines for the management of cardiomyopathies. *Eur Heart J*. 2023;44(37):3503–3626. [PMID: 37622657](https://pubmed.ncbi.nlm.nih.gov/37622657/)
3. Richards S, Aziz N, Bale S, et al. Standards and guidelines for the interpretation of sequence variants (ACMG/AMP). *Genet Med*. 2015;17(5):405–424. [PMID: 25741868](https://pubmed.ncbi.nlm.nih.gov/25741868/)
4. Bennett RL, French KS, Resta RG, Austin J. Practice resource-focused revision: Standardized pedigree nomenclature update centered on sex and gender inclusivity (NSGC). *J Genet Couns*. 2022;31(6):1238–1248.
5. Cơ sở dữ liệu OMIM (*DMD* #310200, *CFTR* #219700): [omim.org/entry/310200](https://omim.org/entry/310200)
