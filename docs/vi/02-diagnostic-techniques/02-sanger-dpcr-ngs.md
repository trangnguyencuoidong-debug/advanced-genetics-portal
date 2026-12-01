# 2.4–2.5 Giải trình tự Sanger, Digital PCR & Giải trình tự Thế hệ mới (NGS)

!!! abstract "Tình trạng học tập"
    - **Trạng thái:** [ ] Chưa học | [ ] Đang học | [ ] Đã hoàn thành
    - **Tài liệu tham khảo chính:** Rehm HL và cs. Tiêu chuẩn Phòng xét nghiệm Lâm sàng ACMG cho NGS (*Genet Med* 2013/2020); Richards S và cs. Tiêu chuẩn Phân loại Biến thể ACMG/AMP (*Genet Med* 2015) & Hệ thống Chấm điểm Bayes của ClinGen SVI (Tavtigian và cs., 2020; Cập nhật ClinGen SVI 2024–2025); Manickam K và cs. Hướng dẫn ACMG chỉ định WES/WGS đầu tay ở Nhi khoa (*Genet Med* 2021); Hướng dẫn Digital MIQE (*Clin Chem* 2020).

## 2.4. Giải trình tự Sanger

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** **Giải trình tự Sanger (phương pháp kết thúc chuỗi bằng dideoxynucleotide)** sử dụng DNA polymerase, các deoxynucleotide chuẩn (dNTP) và một tỷ lệ nhỏ **2',3'-dideoxynucleotide (ddNTP)** gắn chất huỳnh quang bị thiếu nhóm 3'-OH. Mỗi khi ddNTP gắn vào, quá trình kéo dài mạch dừng lại tại đúng vị trí bazơ đó, tạo tập hợp các đoạn có chiều dài chênh nhau từng 1 nucleotide được phân tách qua **điện di mao quản** và đọc thành sắc ký đồ bốn màu (độ dài đọc ~600–900 bp).
- **Gen / Dấu ấn / Thuật toán liên quan:** Tiêu chuẩn vàng xác nhận trực giao cho các biến thể NGS chất lượng thấp/thêm-mất đoạn, **tầm soát chuỗi đơn điểm** trong gia đình, lấp khoảng trống các exon giàu GC hoặc có gen giả tương đồng (*PKD1*, *PMS2*, *STRC* dùng PCR tầm xa), và xét nghiệm điểm nóng đơn gen (*FGFR3* `p.Gly380Arg`).
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Ngưỡng phát hiện biến thể khảm hoặc soma chỉ đạt **~15–20% tần suất alen biến thể (VAF)**; do đó Sanger **bỏ sót thể khảm tỷ lệ thấp (<15% VAF)** và **không phát hiện mất/lặp toàn bộ exon** (alen lành còn lại cho sắc ký đồ trông hoàn toàn bình thường!). Luôn cảnh giác hiện tượng **mất khuếch đại alen (ADO)** khi có một SNP đa hình nằm ngay vị trí bám mồi PCR.

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Xét nghiệm tầm soát chuỗi cho thân nhân khi đã biết biến thể điểm/indel gia đình; xác nhận trực giao kết quả NGS ở vùng phức tạp, tương đồng cao hoặc điểm chất lượng biên; kiểm tra nhanh phân ly bố mẹ (khẳng định *de novo* hay *dạng trans*).
- **Quy trình / Diễn giải kết quả:** Đọc song song sắc ký đồ cả hai chiều xuôi và ngược; kiểm tra sự vắng mặt của SNP phổ biến tại vị trí bám mồi trên gnomAD trước khi kết luận đồng hợp tử hoặc âm tính gia đình.

## 2.4.1. Digital PCR (dPCR)

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** **Digital PCR (dPCR)** — gồm PCR kỹ thuật số giọt (**ddPCR**, chia nhỏ mẫu phản ứng thành ~20.000 giọt vi thể dầu-trong-nước cỡ nanolít) và dPCR vi chip — phân tán mẫu DNA sao cho mỗi vi phản ứng chứa $0, 1 \text{ hoặc } \ge 2$ phân tử đích. Đếm số giọt phát huỳnh quang dương tính/âm tính ở điểm cuối và áp dụng **phân bố thống kê Poisson** ($\lambda = -\ln(1 - p)$, với $p$ là tỷ lệ giọt dương tính) giúp **định lượng tuyệt đối không cần đường chuẩn**.
- **Gen / Dấu ấn / Thuật toán liên quan:** Phát hiện đột biến siêu nhạy xuống mức **0,01–0,1% VAF** (*EGFR* T790M / L858R, *KRAS* G12C, *BRAF* V600E, khảm *PIK3CA* trong hội chứng quá phát PROS/CLOVES); định lượng chính xác số bản sao gen (*SMN1/SMN2* exon 7, *CYP2D6*, khuếch đại *HER2*); theo dõi bệnh tồn dư tối thiểu (MRD) *BCR::ABL1*; xác định kiểu gen thai nhi không xâm lấn từ cfDNA máu mẹ (*RHD*, đột biến đơn gen từ bố).
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Khác với qPCR truyền thống, dPCR chống chịu rất tốt các chất ức chế PCR và định lượng trực tiếp alen đột biến cực hiếm trong **sinh thiết lỏng (ctDNA)** hoặc **thể khảm mô tỷ lệ thấp** (ví dụ khảm soma *PIK3CA* / *AKT1* / *GNAQ* ở dị dạng mạch máu nơi cả Sanger lẫn WES thường quy đều thất bại).

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Theo dõi sinh thiết lỏng các đột biến ung thư đích đã biết (*EGFR*, *KRAS*, *ESR1*); phát hiện khảm soma hoặc khảm tế bào mầm ở bố mẹ mức cực thấp (0,1–5% VAF); xác minh độ chính xác cao số lượng bản sao gen (*SMN1/SMN2*).
- **Quy trình / Diễn giải kết quả:** Vì dPCR mang tính **đích tuyệt đối** (đòi hỏi thiết kế sẵn đầu dò đặc hiệu đột biến), kỹ thuật này bổ trợ chứ không thay thế bảng gen NGS khám phá mới; luôn hiệu chuẩn ngưỡng giọt dương tính giả bằng chứng âm kiểu dại.

## 2.5. Giải trình tự Thế hệ mới Quy mô lớn (NGS)

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** **Giải trình tự thế hệ mới đọc ngắn song song ồ ạt** (chủ yếu giải trình tự theo tổng hợp [SBS], đoạn đọc cặp đôi 150 bp) giải trình tự đồng thời hàng triệu đến hàng tỷ đoạn DNA theo ba cấp độ lâm sàng:
  1. **Bảng gen đích (Targeted Panel):** Độ sâu đọc rất cao (100×–500× dòng mầm; 500×–2.000× soma), độ nhạy phân tích cao nhất cho nhóm gen đích, ít phát hiện thứ phát ngoài ý muốn.
  2. **Giải trình tự Toàn bộ Exome (WES):** Bắt giữ ~1,5% bộ gen (~20.000 gen mã hóa protein + vị trí cắt nối chuẩn, độ sâu điển hình 80×–120×); ACMG 2021 khuyến cáo **WES/WGS là xét nghiệm bậc 1 hoặc bậc 2** cho dị tật bẩm sinh và chậm phát triển trí tuệ ở trẻ em (hiệu suất chẩn đoán ~30–40%, cao nhất khi làm **trio-WES**).
  3. **Giải trình tự Toàn bộ Bộ gen (WGS):** Độ phủ đồng đều (~30×–40×) khắp vùng mã hóa **và** không mã hóa mà không bị lệch khuếch đại bắt giữ, phát hiện đồng thời SNV, indel, **CNV, biến thể cấu trúc cân bằng, biến thể intron sâu, bộ gen ty thể và một số lặp đoạn ngắn** trong duy nhất một xét nghiệm!
  Công nghệ mới **Giải trình tự Đọc dài (PacBio HiFi, Oxford Nanopore; đoạn đọc 10–100+ kb)** giải mã thành công các vùng "gen tối" có gen giả (*PKD1*, *CYP21A2*, *SMN1/2*, *PMS2*), phân pha trực tiếp *cis/trans*, đo chiều dài đoạn lặp khổng lồ (*FMR1*, *RFC1*, *C9orf72*) và đọc **trực tiếp dấu methyl hóa 5mC tự nhiên**.
- **Gen / Dấu ấn / Thuật toán liên quan:** Đường ống tin sinh học chuẩn: `FASTQ` (kiểm soát chất lượng) $\rightarrow$ Ánh xạ (`BWA-MEM2` lên GRCh38) $\rightarrow$ `BAM/CRAM` (đánh dấu lặp, hiệu chuẩn chất lượng) $\rightarrow$ Gọi biến thể (`GATK HaplotypeCaller`, `DeepVariant`, `Manta`/`DRAGEN` cho SV, `ExpansionHunter` cho STR) $\rightarrow$ `VCF` $\rightarrow$ Chú giải & Ưu tiên hóa (gnomAD, ClinVar, SpliceAI, REVEL, AlphaMissense, Exomiser/HPO) $\rightarrow$ **Phân loại theo hệ thống Bayes ACMG/AMP–ClinGen SVI**.
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Theo **Hệ thống chấm điểm Bayes ClinGen SVI** (Tavtigian và cs. / cập nhật VCEP 2024–2025), trọng số bằng chứng quy đổi thành điểm: **Hỗ trợ (Supporting) = +1**, **Trung bình (Moderate) = +2**, **Mạnh (Strong) = +4**, **Rất mạnh (Very Strong) = +8** (bằng chứng lành tính mang điểm âm: $-1, -4$). Ngưỡng phân loại: **Gây bệnh $\ge 10$ điểm**, **Nhiều khả năng gây bệnh $6\text{–}9$ điểm**, **VUS $0\text{–}5$ điểm**, **Nhiều khả năng lành tính $-1\text{ đến }-6$ điểm**, **Lành tính $\le -7$ điểm**. Đặc biệt, ClinGen SVI đã hạ bậc **PM2** (vắng mặt trên gnomAD) từ Trung bình (+2) xuống **Hỗ trợ (+1)** và hiệu chuẩn các công cụ dự đoán **PP3/BP4** (REVEL, BayesDel) lên tới mức Mạnh!

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** **Bảng gen đích** cho nhóm bệnh không đồng nhất locus đã rõ lâm sàng (ung thư di truyền, bệnh cơ tim, bệnh kênh ion); **Trio-WES / Trio-WGS khẩn cấp (rWGS)** cho trẻ sơ sinh nặng tại NICU/PICU (thời gian trả kết quả rWGS 3–7 ngày, làm thay đổi trực tiếp hướng điều trị cấp cứu ở ~30–50% trẻ có chẩn đoán!) và rối loạn phát triển thần kinh/hội chứng chưa rõ nguyên nhân.
- **Quy trình / Diễn giải kết quả:** Luôn đánh giá chỉ số độ phủ (% bazơ đạt $\ge 20\times$), kiểm tra các điểm mù kỹ thuật đặc thù gen (gen giả, exon giàu GC, lặp đoạn), áp dụng quy tắc VCEP đặc hiệu từng bệnh của ClinGen và lập lịch tái phân tích định kỳ cho mẫu WES/WGS âm tính.

| Kỹ thuật Giải trình tự | Phạm vi & Độ sâu Phủ | Loại Biến thể Phát hiện | Điểm mù Kỹ thuật Chính | Ứng dụng Lâm sàng Tối ưu |
| :--- | :--- | :--- | :--- | :--- |
| **Giải trình tự Sanger** | 1 đoạn khuếch đại (~600–900 bp) | SNV, indel nhỏ ($\ge 15\text{–}20\%$ VAF) | Khảm thấp (<15%), mất/lặp exon, SV lớn | Tầm soát chuỗi đơn điểm gia đình, xác nhận NGS, LR-PCR vùng gen giả |
| **Digital PCR (ddPCR)** | 1–4 vị trí đích | SNV VAF cực thấp (**0,01–0,1%**), CNV chính xác | Hoàn toàn theo giả thuyết (không phát hiện đột biến mới) | Sinh thiết lỏng ctDNA (*EGFR/KRAS*), khảm mô thấp (*PIK3CA*), đếm bản sao *SMN1/2* |
| **Bảng gen đích NGS** | 10–500 gen (100×–1.000×) | SNV, indel nhỏ, CNV mức exon (khi chuẩn hóa độ sâu) | Gen ngoài bảng, intron sâu/điều hòa, SV cân bằng | Ung thư di truyền, bệnh cơ tim, loạn nhịp, hồ sơ đột biến u soma |
| **WES đọc ngắn** | ~1,5% bộ gen (80×–120×) | SNV mã hóa, vị trí cắt nối chuẩn, CNV vừa/lớn | Intron sâu, vùng điều hòa, SV cân bằng, lặp đoạn, exon giàu GC | Đầu tay chậm phát triển nhi, đa dị tật bẩm sinh, hội chứng Mendel chưa rõ |
| **WGS đọc ngắn** | ~100% bộ gen (30×–40×) | SNV mã hóa + intron sâu, CNV, SV cân bằng, mtDNA, STR chọn lọc | Lặp đoạn quá dài, vùng gen giả tương đồng cực cao (kém nhạy khảm <10%) | Chẩn đoán khẩn cấp NICU/PICU, ca WES âm tính, xét nghiệm toàn diện 1 bước |
| **WGS đọc dài (HiFi/ONT)** | ~100% bộ gen (đoạn 10–100+ kb) | Toàn bộ WGS + **phân pha trực tiếp, gen giả, lặp đoạn khổng lồ, methyl hóa 5mC** | Chi phí cao hơn, quy trình chuẩn hóa lâm sàng đang mở rộng | Gen tối (*PKD1, CYP21A2, PMS2*), SV phức tạp, lặp đoạn lớn, in dấu gen + WGS |

```mermaid
flowchart TD
    A["DNA Bệnh nhân + Kiểu hình Chuẩn HPO"] --> B["Tạo Thư viện & Giải trình tự NGS (FASTQ)"]
    B --> C["Ánh xạ lên Hệ gen Tham chiếu GRCh38 (BWA-MEM2 -> BAM/CRAM)"]
    C --> D["Gọi Biến thể (GATK/DeepVariant SNV + Công cụ CNV/SV -> VCF)"]
    D --> E["Chú giải & Lọc (gnomAD, ClinVar, SpliceAI, REVEL, Quy luật Di truyền)"]
    E --> F["Phân loại Điểm Bayes ACMG/AMP-ClinGen SVI"]
    F --> G{"Bậc Phân loại Biến thể?"}
    G -- ">=10 điểm (Gây bệnh) hoặc 6-9 điểm (LP)" --> H["Xác nhận Trực giao nếu Chất lượng Thấp -> Trả Kết quả & Tầm soát Chuỗi"]
    G -- "0-5 điểm (VUS)" --> I["Xem xét Phân pha Bộ ba, RNA-seq hoặc EpiSign; Không Phẫu thuật theo VUS"]
    G -- "Âm tính" --> J["Kiểm tra Điểm mù Độ phủ / Gen giả -> Tái phân tích sau 2-3 năm hoặc WGS Đọc dài"]
```

!!! tip "Điểm lâm sàng cốt yếu — Vì sao ClinGen SVI hạ bậc PM2 xuống mức Hỗ trợ"
    Vì các biến thể lành tính hiếm gặp riêng lẻ rất phổ biến trong bộ gen người, việc vắng mặt trên gnomAD (**PM2**) không còn đủ trọng lượng Trung bình (+2 điểm); theo hướng dẫn ClinGen SVI, áp dụng **PM2_Supporting (+1 điểm)** giúp ngăn chặn tình trạng nâng bậc quá mức biến thể sai nghĩa lành tính lên Nhiều khả năng gây bệnh.

!!! info "Bằng chứng Lâm sàng Việt Nam — Nghiên cứu của Tác giả"
    Trong thực hành ung thư học tại Việt Nam, việc thu nhận đủ mô sinh thiết cho phân tích phân tử toàn diện ở bệnh nhân ung thư phổi không tế bào nhỏ (NSCLC) giai đoạn tiến xa thường gặp trở ngại do vị trí khó sinh thiết hoặc cạn kiệt mẫu mô. Công trình lâm sàng quy mô lớn tại Việt Nam có **ThS. BS. Nguyễn Thị Thanh Thanh** đồng tác giả đã chứng minh kỹ thuật **giải trình tự thế hệ mới đích siêu sâu (ultra-deep targeted NGS) trên DNA tự do huyết tương (cfDNA/ctDNA)** — kết hợp độ phủ đọc cực sâu và xử lý giảm nhiễu — cho phép lập hồ sơ không xâm lấn đáng tin cậy các đột biến dẫn đường có thể điều trị đích (*EGFR*, *KRAS*, *ALK*...) trực tiếp từ sinh thiết lỏng.

    - **Trích dẫn:** Tran LS, Nguyen QTT, Nguyen CV, Thanh-Thanh Thi Nguyen, et al. *Ultra-deep massive parallel sequencing of plasma cell-free DNA enables large-scale profiling of driver mutations in Vietnamese patients with advanced non-small cell lung cancer.* *Front Oncol*. 2020;10. [DOI: 10.3389/fonc.2020.01351](https://doi.org/10.3389/fonc.2020.01351)

### 3. Ca lâm sàng & Phân tích thực hành
> **Tình huống lâm sàng:** Một bé gái 9 tuổi có phì đại không đối xứng chân phải, bớt biểu bì và dị dạng bạch huyết-tĩnh mạch (kiểu hình hội chứng CLOVES). Xét nghiệm WES máu ngoại vi chuẩn hoàn toàn bình thường. Mẫu sinh thiết mô phì đại bị ảnh hưởng được làm NGS đích độ sâu cực cao (2.000×) kèm xác nhận bằng **ddPCR**, phát hiện biến thể hoạt hóa thể soma kinh điển trên gen *PIK3CA* (`c.3140A>G`, `p.His1047Arg`) ở mức **4,2% VAF** tại mô bệnh (0,0% trong máu).
>
> **Biện luận chẩn đoán & xử trí:** Phổ quá phát liên quan *PIK3CA* (**PROS**) xuất phát từ khảm soma sau hợp tử — vốn gây chết nếu ở thể dòng mầm toàn thân và thường vắng mặt trong bạch cầu máu ngoại vi. Giải trình tự Sanger chuẩn (ngưỡng ~15–20% VAF) và WES máu 100× đều bỏ sót biến thể khu trú mô 4,2%. Lựa chọn đúng **mô bệnh lý** kết hợp **NGS siêu sâu hoặc ddPCR** giúp xác lập chẩn đoán phân tử tức thì, mở ra chỉ định thuốc ức chế đích PI3K$\alpha$ được FDA phê duyệt (**alpelisib**) mang lại cải thiện ngoạn mục, đồng thời trấn an gia đình nguy cơ tái mắc gần như bằng 0.
>
> **Nguồn trích dẫn & Bằng chứng Ca lâm sàng:** *Ca giảng dạy minh họa xây dựng từ các đoàn hệ phát hiện khảm mô bằng ddPCR/NGS siêu sâu và điều trị đích ức chế PI3K$\alpha$ trong Hội chứng CLOVES / Phổ Quá phát liên quan PIK3CA ([OMIM #612918](https://omim.org/entry/612918)).* Bằng chứng nền tảng: Venot Q và cs., Liệu pháp đích (alpelisib) ở bệnh nhân hội chứng quá phát liên quan *PIK3CA* (*Nature* 2018; [PMID: 29925944](https://pubmed.ncbi.nlm.nih.gov/29925944/)); Manickam K và cs., Hướng dẫn ACMG về Giải trình tự Exome/Bộ gen Nhi khoa (*Genet Med* 2021; [PMID: 34211152](https://pubmed.ncbi.nlm.nih.gov/34211152/)).

---

## Tự lượng giá & Ôn tập nhanh

??? question "Câu hỏi 1: Theo hệ thống chấm điểm Bayes ClinGen SVI (Hỗ trợ = +1, Trung bình = +2, Mạnh = +4, Rất mạnh = +8; Nhiều khả năng gây bệnh = 6–9 điểm, Gây bệnh >= 10 điểm), một biến thể vô nghĩa phát sinh mới (PS2, +4) gây phân hủy NMD ở gen thiếu hụt đơn bội (PVS1, +8) và vắng mặt trên gnomAD (PM2_Supporting, +1) được phân loại thế nào?"
    **Đáp án:** Tổng điểm = **8 (PVS1) + 4 (PS2) + 1 (PM2_Supporting) = 13 điểm ($\ge 10$ điểm) $\rightarrow$ Gây bệnh (Pathogenic).** Ngay cả khi không có PS2, `PVS1 (+8) + PM2_Supporting (+1) = 9 điểm` vẫn xếp loại **Nhiều khả năng gây bệnh** (6–9 điểm), cho thấy sự hợp lý chặt chẽ của khung định lượng Bayes sau khi hạ bậc PM2!

??? question "Câu hỏi 2: Một trẻ sơ sinh 5 ngày tuổi nguy kịch tại khoa NICU bị động kinh sơ sinh kháng trị, toan lactic nặng và giảm trương lực cơ. Vì sao Trio-WGS khẩn cấp (rWGS) ưu việt hơn lộ trình tuần tự NST đồ -> CMA -> bảng gen?"
    **Đáp án:** Trio-WGS khẩn cấp (trả kết quả trong 3–7 ngày) khảo sát **đồng thời** SNV, indel, CNV, biến thể cấu trúc và mtDNA ở cả trẻ và bố mẹ, xác nhận tức thì trạng thái *de novo* hoặc *dạng trans* hai alen mà không lãng phí nhiều tuần chờ đợi xét nghiệm nối tiếp. Tại NICU, rWGS đạt hiệu suất chẩn đoán ~30–50% và trực tiếp thay đổi điều trị cấp cứu (như động kinh đáp ứng vitamin, tránh thuốc độc tính như valproate ở *POLG*, hoặc định hướng chuyển hóa/phẫu thuật).


---

## Tài liệu Tham khảo & Nguồn Trích dẫn

1. Richards S, Aziz N, Bale S, et al. Standards and guidelines for the interpretation of sequence variants: a joint consensus recommendation of the ACMG and AMP. *Genet Med*. 2015;17(5):405–424. [PMID: 25741868](https://pubmed.ncbi.nlm.nih.gov/25741868/)
2. Tavtigian SV, Harrison SM, Boucher KM, Biesecker LG. Fitting a naturally scaled point system to the ACMG/AMP variant classification guidelines. *Hum Mutat*. 2020;41(10):1734–1737. [PMID: 32720330](https://pubmed.ncbi.nlm.nih.gov/32720330/)
3. Manickam K, McClain MR, Demmer LA, et al. Exome and genome sequencing for pediatric patients with congenital anomalies or intellectual disability: an evidence-based clinical guideline of the ACMG. *Genet Med*. 2021;23(11):2029–2037. [PMID: 34211152](https://pubmed.ncbi.nlm.nih.gov/34211152/)
4. Venot Q, Blanc T, Rabia SH, et al. Targeted therapy in patients with *PIK3CA*-related overgrowth syndrome. *Nature*. 2018;558(7711):540–546. [PMID: 29925944](https://pubmed.ncbi.nlm.nih.gov/29925944/)
5. Nhóm Công tác Diễn giải Biến thể ClinGen SVI & Hướng dẫn Chấm điểm Bayes: [clinicalgenome.org](https://clinicalgenome.org/)
6. Tran LS, Nguyen QTT, Nguyen CV, Thanh-Thanh Thi Nguyen, et al. Ultra-deep massive parallel sequencing of plasma cell-free DNA enables large-scale profiling of driver mutations in Vietnamese patients with advanced non-small cell lung cancer. *Front Oncol*. 2020;10. [DOI: 10.3389/fonc.2020.01351](https://doi.org/10.3389/fonc.2020.01351)
