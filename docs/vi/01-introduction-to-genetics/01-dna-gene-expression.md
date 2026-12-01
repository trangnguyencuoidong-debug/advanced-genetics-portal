# 1.1–1.2.3 Nhập môn Di truyền học, Cấu trúc DNA, Gen & Biểu hiện Gen

!!! abstract "Tình trạng học tập"
    - **Trạng thái:** [ ] Chưa học | [ ] Đang học | [ ] Đã hoàn thành
    - **Tài liệu tham khảo chính:** Nussbaum RL, McInnes RR, Willard HF. *Thompson & Thompson Genetics in Medicine* (Ấn bản thứ 9, 2023); Strachan T, Read A. *Human Molecular Genetics* (Ấn bản thứ 5); Hướng dẫn phân loại biến thể ACMG/AMP (Richards S và cs., *Genet Med* 2015) & Cập nhật khung Bayes của ClinGen SVI (2024–2025); Dự án chuẩn hóa bản sao MANE Select (*Nature* 2022); ENCODE Project Consortium.

## 1.1. Giới thiệu chung

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** Di truyền lâm sàng là cầu nối giữa sinh học phân tử và thực hành y khoa, chuyển hóa thông tin biến thiên trên ~3,05 tỷ cặp bazơ của bộ gen đơn bội người (bản lắp ráp T2T-CHM13 / GRCh38) thành chẩn đoán xác định, tiên lượng, sàng lọc chuỗi trong gia đình và điều trị đích. Các bệnh lý di truyền được phân thành 5 nhóm lớn: bệnh bất thường nhiễm sắc thể, bệnh đơn gen (di truyền Mendel), bệnh di truyền ty thể, rối loạn ngoại di truyền/in dấu gen, và bệnh đa yếu tố (đa gen kết hợp môi trường).
- **Gen / Dấu ấn / Thuật toán liên quan:** Danh pháp quốc tế chuẩn tuân theo Ủy ban Danh pháp Gen người (**HGNC**, ký hiệu gen in nghiêng như *BRCA1*, *CFTR*, *FBN1*), mã định danh bệnh/gen **OMIM**, danh pháp biến thể trình tự **HGVS** (ví dụ: `NM_000492.4:c.1521_1523del` / `p.Phe508del`), và bản sao chuẩn tham chiếu **MANE Select** trong trả kết quả lâm sàng.
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Khoảng 20.000 gen mã hóa protein chỉ chiếm ~1,5% chiều dài bộ gen người nhưng chứa tới ~85% các biến thể gây bệnh đơn gen đã biết; tuy nhiên, các biến thể vùng không mã hóa, vùng intron sâu và biến thể cấu trúc đang giải thích ngày càng nhiều ca bệnh hiếm trước đây chưa có lời giải.

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Mọi bệnh nhân có dị tật bẩm sinh, chậm phát triển tâm thần vận động, ung thư khởi phát sớm hoặc có tính gia đình, bệnh cơ tim/loạn nhịp chưa rõ nguyên nhân, hội chứng đa cơ quan, hôn nhân cận huyết, hoặc sẩy thai liên tiếp đều có chỉ định đánh giá di truyền hệ thống.
- **Quy trình / Diễn giải kết quả:** Kết hợp lập phả hệ tối thiểu 3 thế hệ, mô tả kiểu hình chuẩn hóa theo **Bản thể học Kiểu hình Người (HPO)** và lựa chọn xét nghiệm phân tử phù hợp kiểu hình; phân loại biến thể theo thang 5 bậc **ACMG/AMP–ClinGen** (Gây bệnh, Nhiều khả năng gây bệnh, Biến thể chưa rõ ý nghĩa lâm sàng [VUS], Nhiều khả năng lành tính, Lành tính).

## 1.2. Cấu trúc cơ bản của DNA

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** Axit deoxyribonucleic (DNA) có cấu trúc chuỗi xoắn kép phải (dạng B-DNA) gồm hai mạch chạy đối song nhờ liên kết phosphodiester 3'→5' trên khung đường deoxyribose-phosphat và cặp bazơ nitơ bổ sung ổn định bởi liên kết hydro (**A=T** có 2 liên kết hydro; **G≡C** có 3 liên kết hydro) cùng tương tác xếp chồng bazơ. DNA bộ gen được đóng gói đa tầng thành chất nhiễm sắc: ~147 bp quấn quanh lõi 8 phân tử histon (H2A, H2B, H3, H4) tạo thành nucleosome, tiếp tục nén qua histon liên kết H1 thành chất nguyên nhiễm sắc (hoạt động phiên mã mạnh, giàu gen, nhân đôi sớm) và chất dị nhiễm sắc (cô đặc, giàu trình tự lặp, nhân đôi muộn).
- **Gen / Dấu ấn / Thuật toán liên quan:** Nhân đôi DNA diễn ra theo cơ chế bán bảo toàn nhờ các DNA polymerase ($\alpha$, $\delta$, $\varepsilon$) có hoạt tính sửa sai exonuclease 3'→5' (*POLE*, *POLD1*) và hệ thống sửa chữa bắt cặp sai sau nhân đôi (*MLH1*, *MSH2*, *MSH6*, *PMS2*). Bảo vệ đầu mút telomere phụ thuộc enzym telomerase (*TERT*, *TERC*) và phức hợp shelterin (*TINF2*, *DKC1*).
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Vùng giàu GC (như đảo CpG ở vùng khởi động 5' hoặc đoạn lặp CGG của *FMR1*) có nhiệt độ nóng chảy ($T_m$) cao, dễ gây mất khuếch đại PCR và giảm độ phủ đọc trên giải trình tự thế hệ mới (NGS) đọc ngắn; các cặp dinucleotide CpG cũng là điểm nóng đột biến do khử amin tự phát 5-methylcytosine thành thymine (biến đổi C>T).

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Hiểu rõ tính chất hóa lý của DNA và cấu trúc chất nhiễm sắc giúp chọn đúng kỹ thuật cho các exon giàu GC (ví dụ exon 1 gen *PKD1*, vùng ORF15 gen *RPGR*, vùng lặp *FMR1*), nhận diện nhiễu từ gen giả (pseudogene), và chẩn đoán nhóm bệnh sinh học telomere (loạn sừng bẩm sinh, xơ phổi vô căn).
- **Quy trình / Diễn giải kết quả:** Luôn kiểm tra độ sâu đọc từng bazơ và chất lượng ánh xạ (MAPQ) tại các vùng giàu GC hoặc có gen giả tương đồng cao; bổ sung giải trình tự đọc dài (long-read), giải trình tự Sanger lấp khoảng trống hoặc TP-PCR khi giải trình tự exome có vùng mù kỹ thuật.

## 1.2.1. Cấu trúc Gen

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** Một gen mã hóa protein ở người là đơn vị chức năng gồm các yếu tố điều hòa (vùng khởi động lõi chứa hộp TATA/Inr, vùng khởi động gần, vùng tăng cường/ức chế xa, ranh giới miền liên kết cấu trúc TAD), vùng không dịch mã đầu 5' (5' UTR), các **exon** mã hóa xen kẽ với **intron** không mã hóa, và vùng 3' UTR mang tín hiệu gắn đuôi poly-A (`AAUAAA`). Intron chuẩn được giới hạn bởi cặp nucleotide ghép nối bất biến: **vị trí cho 5' `GT`** (trên RNA là `GU`) và **vị trí nhận 3' `AG`**, kèm đoạn giàu pyrimidine và điểm nhánh adenosine.
- **Gen / Dấu ấn / Thuật toán liên quan:** *DMD* (OMIM #300377, dài ~2,2 Mb, 79 exon) và *TTN* (363 exon) là ví dụ kinh điển của gen khổng lồ dễ xảy ra mất đoạn/cắt cụt nội gen, trong khi *SRY* và *MC1R* là gen không có intron. Chuẩn **MANE Select** và **MANE Plus Clinical** (NCBI/EMBL-EBI) giúp các phòng xét nghiệm thống nhất một bản sao tham chiếu, tránh sai lệch đánh số exon.
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Hơn 90% gen đa exon ở người trải qua **cắt nối thay thế (alternative splicing)** tạo nhiều đồng phân đặc hiệu mô. Một biến thể cắt cụt nằm trên exon bị bỏ qua ở mô đích bệnh học (chỉ số pext thấp trên gnomAD) có thể hoàn toàn lành tính dù trông giống đột biến mất chức năng trên bản sao phụ.

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Nền tảng bắt buộc để chú giải biến thể chuẩn HGVS, đánh giá tác động cắt nối (SpliceAI, Pangolin, RNA-seq), và phân biệt cơ chế bệnh sinh **đơn bội thiếu hụt (haploinsufficiency)** (chỉ số pLI $\ge 0,9$, LOEUF $< 0,35$) với cơ chế trội âm tính hoặc tăng chức năng.
- **Quy trình / Diễn giải kết quả:** Luôn neo chú giải biến thể vào bản sao MANE Select; đối chiếu mức độ nhạy cảm liều lượng gen trên ClinGen Dosage Sensitivity và hướng dẫn của Tiểu ban Cắt nối ClinGen SVI (2023–2025) khi đánh giá biến thể vị trí cắt nối chuẩn hoặc vị trí ẩn.

## 1.2.2. Phiên mã và Dịch mã

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** **Phiên mã** do RNA polymerase II thực hiện theo chiều 5'→3' dựa trên mạch khuôn DNA. Quá trình hoàn thiện tiền mRNA diễn ra đồng thời gồm gắn mũ 7-methylguanosine đầu 5', cắt bỏ intron bởi phức hợp spliceosome (các snRNP U1, U2, U4/U6, U5) và cắt gắn đuôi poly-A đầu 3'. mRNA trưởng thành ra bào tương để **dịch mã** trên ribosome 80S: khởi đầu tại bộ ba AUG (chuỗi đồng thuận Kozak), kéo dài chuỗi polypeptide theo mã di truyền suy biến (64 bộ ba: 61 mã hóa axit amin và 3 bộ ba kết thúc `UAA`, `UAG`, `UGA`) và giải phóng chuỗi khi gặp mã kết thúc.
- **Gen / Dấu ấn / Thuật toán liên quan:** Cơ chế kiểm soát chất lượng chủ chốt là **phân hủy mRNA qua trung gian bộ ba kết thúc sớm (NMD)**, tiêu hủy bản sao mang mã dừng sớm (PTC) nằm cách mối nối exon-exon cuối cùng $>50\text{–}55$ nucleotide về phía đầu 5'. Đột biến gen spliceosome gây nhóm bệnh lý spliceosome (ví dụ *PRPF31* trong viêm võng mạc sắc tố; *SF3B1* trong hội chứng loạn sinh tủy).
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Biến thể cắt cụt ở **exon cuối cùng** hoặc 50 bp cuối của exon áp chót thường **thoát khỏi NMD**, tạo ra protein cắt cụt bền vững có thể gây hiệu ứng trội âm tính hoặc tăng chức năng nặng nề (ví dụ kinh điển: *NOTCH2* trong hội chứng Hajdu-Cheney hoặc *SOX10* trong hội chứng PCWH) thay vì chỉ gây thiếu hụt liều lượng đơn thuần.

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Trực tiếp chi phối việc áp dụng tiêu chuẩn **PVS1** của ACMG/AMP (biến thể mất chức năng hoàn toàn ở gen có cơ chế bệnh sinh mất chức năng) và định hướng chọn liệu pháp đặc hiệu đột biến (ví dụ oligonucleotide đối nghĩa bỏ qua exon như eteplirsen trong loạn dưỡng cơ Duchenne *DMD*, hay phân tử nhỏ điều biến cắt nối risdiplam trên *SMN2*).
- **Quy trình / Diễn giải kết quả:** Luôn kiểm tra khả năng thoát NMD, quy luật bảo tồn khung đọc (mất đoạn đồng khung so với lệch khung theo quy tắc khung đọc Monaco trong *DMD*), và khả năng tồn tại mã khởi đầu thay thế trước khi gán trọng số PVS1 Rất mạnh.

| Loại biến thể trình tự | Hệ quả phân tử trên mRNA / Protein | Kích hoạt NMD điển hình | Ý nghĩa theo ACMG/AMP & Thực hành lâm sàng |
| :--- | :--- | :--- | :--- |
| **Đồng nghĩa (Synonymous)** | Không đổi axit amin; có thể phá vỡ vùng tăng cường cắt nối exon (ESE) hoặc tạo vị trí cắt nối ẩn | Thường Không (trừ khi sai lệch cắt nối tạo mã dừng sớm) | Phải đánh giá bằng SpliceAI trước khi áp dụng **BP7**; không ảnh hưởng cắt nối ủng hộ lành tính |
| **Sai nghĩa (Missense)** | Thay thế 1 axit amin (bảo toàn hoặc không bảo toàn) | Không | Cần công cụ dự đoán đã hiệu chuẩn (REVEL, AlphaMissense) cho **PP3/BP4**, dữ liệu chức năng (**PS3**) và điểm nóng (**PM1**) |
| **Vô nghĩa / Lệch khung** | Tạo mã kết thúc sớm (PTC) do tạo codon dừng hoặc thêm/mất đoạn không chia hết cho 3 | Có (nếu cách mối nối exon cuối $>50\text{–}55$ nt) | Xem xét áp dụng **PVS1** (điều chỉnh bậc theo cây quyết định PVS1 của ClinGen SVI dựa trên NMD và miền chức năng) |
| **Vị trí cắt nối chuẩn ($\pm 1,2$)** | Bỏ qua exon, giữ lại intron hoặc hoạt hóa vị trí cắt nối ẩn | Tùy thuộc bản sao bất thường có lệch khung hay không | Áp dụng cây quyết định PVS1 của Tiểu ban Cắt nối ClinGen SVI; xác nhận bằng RT-PCR hoặc RNA-seq từ máu/nguyên bào sợi |
| **Thêm/mất đoạn đồng khung** | Mất hoặc thêm $\ge 1$ axit amin nhưng không làm lệch khung đọc | Không | Thường đánh giá theo **PM4** (thay đổi chiều dài protein ngoài vùng lặp); gây bệnh mạnh ở miền thiết yếu (như *CFTR* `p.Phe508del`) |

```mermaid
flowchart TD
    A["Biến thể DNA bộ gen (Danh pháp HGVS trên MANE Select)"] --> B["Phiên mã & Cắt nối tiền mRNA (RNA Pol II / Spliceosome)"]
    B --> C{"Ảnh hưởng cắt nối (Vị trí +/-1,2 hoặc SpliceAI >= 0,2)?"}
    C -- "Có" --> D["Bản sao mRNA bất thường (Bỏ exon / Vị trí ẩn)"]
    C -- "Không" --> E["Xuất mRNA trưởng thành ra bào tương"]
    D --> F{"Mã dừng sớm cách mối nối exon cuối >55 nt?"}
    E --> F
    F -- "Có" --> G["Phân hủy NMD -> Cơ chế thiếu hụt đơn bội"]
    F -- "Không" --> H["Dịch mã tại Ribosome -> Protein nguyên vẹn hoặc cắt cụt"]
    H --> I["Đánh giá biến thể sai nghĩa, tăng chức năng hoặc trội âm tính"]
```

## 1.2.3. Điều hòa Biểu hiện Gen

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** Biểu hiện gen được tinh chỉnh theo mô và giai đoạn phát triển qua nhiều tầng kiểm soát: (1) **tái cấu trúc chất nhiễm sắc** (phức hợp phụ thuộc ATP như SWI/SNF gồm *ARID1B*, *SMARCB1*); (2) **dấu ấn ngoại di truyền** (acetyl hóa histon mở chất nhiễm sắc; methyl hóa DNA tại đảo CpG vùng khởi động gây bất hoạt phiên mã); (3) **kiến trúc điều hòa dạng cis** (vùng tăng cường uốn vòng tiếp xúc vùng khởi động trong các miền TAD do CTCF/cohesin ngăn cách); và (4) **điều hòa sau phiên mã** bởi microRNA (miRNA), RNA dài không mã hóa (lncRNA như *XIST*) và protein gắn RNA.
- **Gen / Dấu ấn / Thuật toán liên quan:** Nhóm bệnh lý chất nhiễm sắc (*KMT2D* / *KDM6A* trong hội chứng Kabuki; *CHD7* trong hội chứng CHARGE; *CREBBP* / *EP300* trong hội chứng Rubinstein-Taybi; *NIPBL* / *SMC1A* trong hội chứng Cornelia de Lange). Nhóm bệnh lý vùng tăng cường gồm đột biến vùng tăng cường chi **ZRS** của gen *SHH* gây tật thừa ngón trước trục và phá vỡ ranh giới TAD của *SOX9* gây hội chứng Cooks hoặc đảo ngược giới tính.
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Biến thể cấu trúc (đảo đoạn, lặp đoạn, mất đoạn) có thể gây bệnh Mendel nặng **mà không hề làm thay đổi exon mã hóa nào**, thông qua việc phá vỡ ranh giới TAD dẫn đến hiện tượng "chiếm đoạt vùng tăng cường" (enhancer hijacking), kích hoạt lạc chỗ một gen phát triển lân cận.

### 2. Ứng dụng lâm sàng & Quy trình chẩn đoán / Triển khai
- **Chỉ định / Khi nào áp dụng:** Cân nhắc nguyên nhân vùng điều hòa, vùng tăng cường, intron sâu hoặc rối loạn tái cấu trúc chất nhiễm sắc ở bệnh nhân hội chứng có kết quả giải trình tự exome âm tính, dị tật chi bẩm sinh hoặc nghi ngờ bệnh lý chất nhiễm sắc.
- **Quy trình / Diễn giải kết quả:** Phối hợp **Giải trình tự toàn bộ bộ gen (WGS)** với **RNA-seq** (phát hiện biểu hiện ngoại lai, biểu hiện đơn alen hoặc cắt nối bất thường) và **xét nghiệm chữ ký methyl hóa toàn bộ gen (EpiSign)**, giúp phân định rõ 30–50% biến thể VUS ở các gen chất nhiễm sắc nhờ so sánh hồ sơ methyl hóa DNA máu ngoại vi với cơ sở dữ liệu chữ ký bệnh đã chuẩn hóa.

!!! tip "Điểm lâm sàng cốt yếu — Khi Exome âm tính, hãy nghĩ đến Cắt nối & Điều hòa gen"
    Kết quả giải trình tự toàn bộ exome (WES) âm tính không loại trừ bệnh đơn gen. Các biến thể intron sâu tạo exon giả, biến thể vùng khởi động/tăng cường, phá vỡ ranh giới TAD và lặp đoạn ngắn cần được khảo sát bằng WGS, RNA-seq hoặc xét nghiệm chữ ký ngoại di truyền.

### 3. Ca lâm sàng & Phân tích thực hành
> **Tình huống lâm sàng:** Một bé trai 6 tuổi có chậm phát triển toàn diện, đặc điểm khuôn mặt với khe mi dài kèm lật nhẹ bờ ngoài mi dưới, cung mày cong hình vòm, đệm đầu ngón tay tồn tại dai dẳng và hẹp eo động mạch chủ mức độ nhẹ. Giải trình tự toàn bộ exome bộ ba (trio-WES) phát hiện biến thể sai nghĩa dị hợp tử phát sinh mới (*de novo*) trên gen *KMT2D* (`c.15079C>T`, `p.Arg5027Cys`), ban đầu được phân loại là biến thể chưa rõ ý nghĩa lâm sàng (VUS) do hội chứng Kabuki chủ yếu gây ra bởi biến thể mất chức năng.
>
> **Biện luận chẩn đoán & xử trí:** *KMT2D* mã hóa enzym methyltransferase histon H3 lysine 4 (H3K4) điều hòa hoạt hóa phiên mã tại các vùng tăng cường phát triển. Do hội chứng Kabuki sở hữu một chữ ký methyl hóa DNA toàn bộ gen cực kỳ đặc hiệu trên máu ngoại vi, bác sĩ chỉ định xét nghiệm **chữ ký methyl hóa EpiSign**. Mẫu bệnh nhân khớp hoàn toàn với chữ ký hội chứng Kabuki do *KMT2D* với độ đặc hiệu rất cao, cung cấp bằng chứng chức năng mạnh (**PS3**) giúp nâng bậc biến thể lên **Nhiều khả năng gây bệnh**. Chẩn đoán xác định giúp lập kế hoạch theo dõi tim mạch, thính học, miễn dịch bài bản và tư vấn nguy cơ tái mắc cho lần sinh sau (<1–2% do khả năng khảm tế bào mầm ở bố/mẹ).
>
> **Nguồn trích dẫn & Bằng chứng Ca lâm sàng:** *Ca giảng dạy minh họa xây dựng dựa trên các đoàn hệ thẩm định EpiSign lâm sàng cho Hội chứng Kabuki týp 1 ([OMIM #147920](https://omim.org/entry/147920)).* Bằng chứng nền tảng: Aref-Eshghi E và cs., Đánh giá chữ ký methyl hóa DNA cho các rối loạn phát triển thần kinh Mendel bao gồm phân loại lại biến thể VUS trên *KMT2D* (*Am J Hum Genet* 2020; [PMID: 32066535](https://pubmed.ncbi.nlm.nih.gov/32066535/)); Richards S và cs., Hướng dẫn phân loại biến thể ACMG/AMP (*Genet Med* 2015; [PMID: 25741868](https://pubmed.ncbi.nlm.nih.gov/25741868/)); *GeneReviews* ([NBK1116](https://www.ncbi.nlm.nih.gov/books/NBK1116/)).

---

## Tự lượng giá & Ôn tập nhanh

??? question "Câu hỏi 1: Vì sao một biến thể lệch khung nằm ở exon cuối cùng của gen gây bệnh thường không đạt trọng số PVS1 (Rất mạnh) theo hướng dẫn ACMG/AMP–ClinGen?"
    **Đáp án:** Mã kết thúc sớm (PTC) nằm ở exon cuối cùng (hoặc trong 50–55 nucleotide cuối của exon áp chót) thường **thoát khỏi cơ chế phân hủy mRNA (NMD)**. Thay vì mRNA bị tiêu hủy gây thiếu hụt đơn bội hoàn toàn, bản sao đột biến vẫn được dịch mã thành protein cắt cụt đầu C. Trừ khi vùng đầu C bị mất đã được chứng minh thiết yếu cho chức năng protein (hoặc chiếm >10% chiều dài protein ở miền mất chức năng đã xác lập), hướng dẫn PVS1 của ClinGen SVI yêu cầu hạ bậc trọng số PVS1 (ví dụ xuống Trung bình hoặc Hỗ trợ).

??? question "Câu hỏi 2: Một bệnh nhân có kiểu hình hội chứng Marfan kinh điển nhưng kết quả WES trên gen *FBN1* âm tính; xét nghiệm RNA-seq máu ngoại vi lại phát hiện giảm 50% lượng bản sao *FBN1* kèm chèn thêm một đoạn 98 bp từ vùng intron. Cơ chế phân tử nào giải thích hiện tượng này?"
    **Đáp án:** Một **biến thể điểm nằm sâu trong intron** đã tạo ra vị trí cắt nối ẩn mới (hoặc tăng cường yếu tố cắt nối nội intron), khiến phức hợp spliceosome giữ lại đoạn 98 bp từ intron (**exon giả — pseudoexon**) vào mRNA trưởng thành. Vì 98 không chia hết cho 3, nó gây lệch khung đọc, tạo mã kết thúc sớm và kích hoạt **NMD**, dẫn đến thiếu hụt đơn bội *FBN1* mà kỹ thuật WES chỉ bắt giữ exon đã bỏ sót.


---

## Tài liệu Tham khảo & Nguồn Trích dẫn

1. Richards S, Aziz N, Bale S, et al. Standards and guidelines for the interpretation of sequence variants: a joint consensus recommendation of the ACMG and AMP. *Genet Med*. 2015;17(5):405–424. [PMID: 25741868](https://pubmed.ncbi.nlm.nih.gov/25741868/)
2. Tavtigian SV, Harrison SM, Boucher KM, Biesecker LG. Fitting a naturally scaled point system to the ACMG/AMP variant classification guidelines. *Hum Mutat*. 2020;41(10):1734–1737. [PMID: 32720330](https://pubmed.ncbi.nlm.nih.gov/32720330/)
3. Morales J, Pujar S, Loveland JE, et al. A joint NCBI and EMBL-EBI transcript set for clinical genomics and research (MANE Select). *Nature*. 2022;604(7905):310–315. [PMID: 35388217](https://pubmed.ncbi.nlm.nih.gov/35388217/)
4. Aref-Eshghi E, Kerkhof J, Pedro VP, et al. Evaluation of DNA methylation episignatures for diagnosis and phenotype correlations in 42 Mendelian neurodevelopmental disorders. *Am J Hum Genet*. 2020;106(3):356–370. [PMID: 32066535](https://pubmed.ncbi.nlm.nih.gov/32066535/)
5. Nussbaum RL, McInnes RR, Willard HF. *Thompson & Thompson Genetics in Medicine* (Ấn bản thứ 9). Elsevier; 2023. Nhóm công tác Diễn giải Biến thể ClinGen SVI: [clinicalgenome.org](https://clinicalgenome.org/)
