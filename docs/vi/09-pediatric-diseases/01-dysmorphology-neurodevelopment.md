# 9.1–9.4.3 Hình thái học, Chậm phát triển Trí tuệ, Động kinh & Phát triển Thần kinh

!!! abstract "Tình trạng học tập"
    - **Trạng thái:** [ ] Chưa học | [ ] Đang học | [ ] Đã hoàn thành
    - **Tài liệu tham khảo chính:** Manickam K và cs. **Hướng dẫn Thực hành Lâm sàng ACMG: Giải trình tự Exome và Bộ gen cho Bệnh nhi Dị tật Bẩm sinh hoặc Chậm phát triển Trí tuệ** (*Genet Med* 2021); Spector E và cs. **Tiêu chuẩn Kỹ thuật ACMG Xét nghiệm Hội chứng X Dễ gãy (*FMR1*)** (*Genet Med* 2021); Smith L và cs. **Hướng dẫn NSGC về Xét nghiệm Di truyền Động kinh** (*J Genet Couns* 2023); Hsieh TC và cs. GestaltMatcher (*Nat Genet* 2022).

## 9.1. Hình thái học và Hội chứng học (Dysmorphology & Syndromology)

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** **Hình thái học lâm sàng** phân loại dị tật cấu trúc bẩm sinh theo 4 cơ chế phát sinh: (1) **Dị dạng (Malformation)** (lỗi phát sinh hình thái nội tại, như sứt môi, thừa ngón, không phân chia não trước); (2) **Biến dạng (Deformation)** (lực cơ học bên ngoài chèn ép thai bình thường, như thiểu ối/chuỗi Potter, bàn chân khoèo); (3) **Đứt gãy/Phá hủy (Disruption)** (tắc mạch/dải sợi ối cắt mô bình thường); và (4) **Loạn sản (Dysplasia)** (bất thường tổ chức tế bào trong mô, như bất sản sụn, loạn sản ngoại bì). Các tổ hợp dấu hiệu tạo thành **Hội chứng (Syndrome)** (cùng 1 căn nguyên di truyền/quái thai), **Chuỗi (Sequence)** (1 dị tật sơ phát kéo theo hàng loạt hệ quả, như chuỗi Pierre Robin: hàm nhỏ $\rightarrow$ tụt lưỡi $\rightarrow$ khe hở vòm miệng chữ U!), hoặc **Liên kết (Association)** (VACTERL).
- **Gen / Dấu ấn / Thuật toán liên quan:** Bộ từ điển chuẩn **Elements of Morphology** & **HPO**; các nền tảng **Kiểu hình hóa Thế hệ mới (NGP)** bằng AI phân tích khuôn mặt (**Face2Gene / DeepGestalt**, **GestaltMatcher**) chuyển ảnh chân dung thành bảng xếp hạng hội chứng và tích hợp ưu tiên biến thể exome (**PEDIA / Exomiser**)!
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** Luôn quan sát **khuôn mặt và đo vòng đầu (OFC) của cả bố và mẹ** trước khi kết luận "đầu to" hay "bất thường hình thái" — và ghi nhớ sự hiện diện của $\ge 3$ dị tật nhỏ báo hiệu nguy cơ rất cao có dị tật nội tạng lớn ẩn giấu (~20–90%)!

## 9.2. Chậm phát triển Trí tuệ & 9.2.1. Hội chứng X Dễ gãy

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** **Chậm phát triển trí tuệ (ID)** (IQ <70 + suy giảm chức năng thích ứng khởi phát <18 tuổi, tần suất ~1–3%) có tính không đồng nhất locus khổng lồ (>1.500 gen — tập trung ở **tái cấu trúc chất nhiễm sắc, khớp nối synap và kênh ion**, chủ yếu do **đột biến dị hợp tử *de novo*** hoặc lặn NST thường ở gia đình cận huyết!).
- **9.2.1. Hội chứng X Dễ gãy (FXS, OMIM #300624 — ***FMR1***, Xq27.3 — Nguyên nhân DI TRUYỀN SỐ 1 của ID & tự kỷ đơn gen!):**
  - **Cơ chế phân tử:** Mở rộng không ổn định **đoạn lặp `CGG`** ở vùng **5' UTR của gen *FMR1*** vượt **>200 lần lặp (Đột biến Đầy đủ)** gây **tăng methyl hóa đảo CpG vùng khởi động** và bất hoạt hoàn toàn phiên mã **FMRP** (protein gắn RNA điều hòa dịch mã tại synap!).
  - **4 Ngưỡng Đoạn lặp *FMR1* (ACMG 2021):** **Bình thường (5–44)**; **Trung gian / Vùng xám (45–54)** (hiếm khi mở rộng thành tiền đột biến, KHÔNG thành đột biến đầy đủ trong 1 thế hệ); **Tiền đột biến (55–200, không methyl hóa — tăng quá mức mRNA *FMR1* gây độc tính RNA!)**; **Đột biến Đầy đủ (>200, methyl hóa $\rightarrow$ FXS)**.
  - **BA Kiểu hình Hoàn toàn Khác biệt Liên quan *FMR1*:**
    1. **Hội chứng X Dễ gãy (>200 CGG):** ID trung bình–nặng + tự kỷ/ADHD ở nam (nhẹ và thay đổi ở ~30–50% nữ mang đột biến đầy đủ!), **mặt dài hẹp, tai lớn vểnh, tinh hoàn to sau dậy thì**, lỏng khớp, sa van hai lá.
    2. **FXPOI (Suy Buồng trứng Sớm liên quan X Dễ gãy):** Gặp ở **~20% phụ nữ mang *tiền đột biến* (55–200 CGG)**!
    3. **FXTAS (Hội chứng Run / Thất điều liên quan X Dễ gãy):** Khởi phát muộn (>50 tuổi) với **run chủ ý, thất điều tiểu não, hội chứng parkinson và dấu hiệu "MCP" đặc trưng (tăng tín hiệu T2 cuống tiểu não giữa trên MRI)** ở **~40% nam (và ~8–16% nữ) mang *tiền đột biến***!
- **Điểm lâm sàng hoặc kỹ thuật cốt yếu:** **Mở rộng từ tiền đột biến lên đột biến đầy đủ CHỈ XẢY RA QUA DI TRUYỀN DÒNG MẸ** (nam mang tiền đột biến truyền tiền đột biến ổn định cho 100% con gái và 0% con trai — **"Nghịch lý Sherman"**)! Nhớ rằng **WES BỎ SÓT lặp đoạn CGG *FMR1*** $\rightarrow$ luôn chỉ định **TP-PCR + đo methyl hóa** song song với Trio-WES/CMA!

## 9.3. Động kinh và Bệnh Não Động kinh (DEE)

### 1. Kiến thức cốt lõi
- **Cơ chế / Nguyên lý:** **Bệnh não Phát triển và Động kinh (DEE)** biểu hiện co giật khởi phát sớm kháng thuốc làm tổn hại nặng nề phát triển thần kinh. Trên **30–50% DEE nhũ nhi** có nguyên nhân đơn gen — nơi **KIỂU GEN QUYẾT ĐỊNH TRỰC TIẾP THUỐC CHỐNG ĐỘNG KINH CỨU MẠNG (VÀ THUỐC NÀO GÂY ĐỘC!!)**:
- **Gen / Dấu ấn / Thuật toán liên quan (ĐIỀU TRỊ ĐỘNG KINH CHÍNH XÁC!):**
  - ***SCN1A* (Hội chứng Dravet, trội, ~85% *de novo* mất chức năng Nav1.1 trên nơ-ron trung gian ức chế!):** Cơn **co giật nửa người kéo dài / trạng thái động kinh khi sốt** khởi phát lúc ~4–8 tháng tuổi $\rightarrow$ động kinh giật cơ/co cứng-co giật kháng thuốc + chững phát triển! **CHỐNG CHỈ ĐỊNH SỐNG CÒN:** **TRÁNH TUYỆT ĐỐI THUỐC CHẸN KÊNH NATRI (carbamazepine, oxcarbazepine, lamotrigine, phenytoin)** — chúng **LÀM BÙNG PHÁT DỮ DỘI CO GIẬT VÀ TRẠNG THÁI ĐỘNG KINH** ở *SCN1A* mất chức năng!! Thuốc đầu tay: **valproate, clobazam, stiripentol, fenfluramine, cannabidiol**!
  - ***SCN2A*, *SCN8A* & *KCNQ2* (DEE Tăng chức năng Khởi phát Sơ sinh):** Ngược hẳn *SCN1A*, thể tăng chức năng sơ sinh (<3 tháng) của *SCN2A*/*SCN8A* và *KCNQ2* lại **ĐÁP ỨNG NGOẠN MỤC VỚI THUỐC CHẸN KÊNH NATRI** (carbamazepine, oxcarbazepine, phenytoin)!
  - ***SLC2A1* (Hội chứng Thiếu hụt GLUT1, trội):** Glucose dịch não tủy thấp (**tỷ số glucose DNT/máu <0,45!**), động kinh nhũ nhi, loạn vận động kịch phát khi gắng sức, đầu nhỏ. **ĐIỀU TRỊ ĐÍCH:** **Chế độ ăn Sinh Ketone (Ketogenic Diet)** (cung cấp thể ceton đi vòng qua kênh vận chuyển glucose lỗi — cắt cơn >80%!)!
  - **DEE Sơ sinh Đáp ứng Vitamin (KHÔNG ĐƯỢC BỎ SÓT!):** ***ALDH7A1*** (**Động kinh Phụ thuộc Pyridoxine** $\rightarrow$ **Vitamin B6 liều cao!**), ***PNPO*** (**Pyridoxal-5'-phosphate [PLP]!**), ***BTD*** (**Biotin!**).
  - ***TSC1/TSC2* (Xơ cứng củ):** **Vigabatrin** (đầu tay co thắt sơ sinh!) + **everolimus**!
  - ***PCDH19* (Động kinh Liên kết X kiểu "Nhiễu Tế bào"):** Độc đáo là **CHỈ GÂY BỆNH Ở NỮ DỊ HỢP TỬ** (nam bán hợp tử mang gen lại hoàn toàn khỏe mạnh!!) — cụm co giật khi sốt!

## 9.4. Di truyền Phát triển Thần kinh (9.4.1–9.4.3)

### 1. Kiến thức cốt lõi
- **9.4.1. Chậm Trưởng thành (Maturational Delays):** Chậm vận động, ngôn ngữ hoặc phối hợp đơn độc mức nhẹ thường phản ánh **biến thiên đa gen**, đặc điểm gia đình hoặc các **CNV nhạy cảm độ thấm không hoàn toàn** (`15q11.2 BP1–BP2`, `16p11.2`, `1q21.1`, lặp đoạn `22q11.2`), cần theo dõi dọc và can thiệp sớm thay vì tiên lượng bi quan quá mức.
- **9.4.2. Rối loạn Phổ Tự kỷ (ASD):** Tính di truyền rất cao (~80%), kết hợp nguy cơ đa gen với nguyên nhân đơn gen/CNV xác định được ở **~15–30%** bệnh nhân (đặc biệt khi kèm ID, đầu to, bất thường hình thái hoặc động kinh!). Các gen/CNV ASD hàng đầu: ***FMR1***, ***PTEN*** (**LUÔN giải trình tự *PTEN* khi ASD + đầu to OFC $\ge +2,5\text{ đến }+3$ SD — tầm soát ung thư!**), ***MECP2*** (Hội chứng Rett — thoái triển ở bé gái + động tác xoắn tay đặc trưng!), ***SHANK3*** (mất đoạn 22q13.3 Phelan-McDermid), ***CHD8*** (đầu to + táo bón), ***SYNGAP1***, ***ADNP***, ***SCN2A***, ***ARID1B*** và các CNV **16p11.2 / lặp đoạn 15q11–q13 / 22q11.2**!
- **9.4.3. Chậm Phát triển Toàn diện (GDD):** Chậm đáng kể ($\ge 2$ SD) ở $\ge 2$ lĩnh vực phát triển (vận động thô/tinh, ngôn ngữ, nhận thức, tương tác xã hội) ở trẻ **<5 tuổi**. Theo **Hướng dẫn Thực hành Lâm sàng ACMG 2021**, **Trio-WES hoặc Trio-WGS** hiện được khuyến cáo làm **xét nghiệm BẬC 1 HOẶC BẬC 2** cho mọi trẻ GDD/ID hoặc dị tật bẩm sinh (đạt **hiệu suất chẩn đoán ~30–40%** — gấp đôi CMA đơn thuần — trong khi **CMA + TP-PCR *FMR1*** vẫn là bộ đôi bổ trợ thiết yếu!).

| Đích Phát triển Thần kinh / Động kinh | Gen / Locus Chủ chốt | Dấu ấn Lâm sàng / Xét nghiệm Đặc trưng | Xử trí Chính xác Tức thì |
| :--- | :--- | :--- | :--- |
| **Phổ X Dễ gãy** | ***FMR1*** (CGG >200 FXS; 55–200 FXPOI/FXTAS) | ID/tự kỷ nam, tai to/tinh hoàn to; **dấu MCP** ở ông ngoại (FXTAS) | **TP-PCR + methyl hóa** (WES bỏ sót!); tầm soát mẹ (**FXPOI**) & ông ngoại (**FXTAS**) |
| **Hội chứng Dravet** | ***SCN1A*** (AD, ~85% *de novo* mất chức năng) | **Co giật nửa người kéo dài khi sốt** (4–8 tháng tuổi) | **CẤM TUYỆT ĐỐI chẹn kênh Na⁺ (CBZ/LTG/PHT)!** Dùng **valproate, clobazam, stiripentol, fenfluramine** |
| **GLUT1 & DEE Vitamin** | ***SLC2A1***, ***ALDH7A1***, ***PNPO***, ***BTD*** | Glucose DNT/máu thấp (<0,45); động kinh sơ sinh kháng trị | **Ăn sinh Ketone (*SLC2A1*)**, **Pyridoxine (*ALDH7A1*)**, **PLP (*PNPO*)**, **Biotin (*BTD*)**! |
| **ASD / GDD Hội chứng** | ***PTEN***, ***MECP2***, ***SHANK3***, ***CHD8***, ***ARID1B***, **16p11.2** | ASD + **đầu to (*PTEN*, *CHD8*)**; thoái triển bé gái (*MECP2*) | **Trio-WES/WGS đầu tay ACMG** (+ CMA & *FMR1*); **siêu âm giáp từ 7 tuổi nếu *PTEN*!** |

```mermaid
flowchart TD
    A["Trẻ GDD / ID / ASD / Dị tật Bẩm sinh hoặc Động kinh Khởi phát Sớm"] --> B["Khám Hình thái + Đo Vòng đầu Bố mẹ + HPO / Face2Gene + Tầm soát Chuyển hóa"]
    B --> C{"Kiểu hình Chính?"}
    C -- "GDD / ID / ASD / Đa Dị tật" --> D["Đầu tay ACMG: Trio-WES/WGS + CMA + TP-PCR CGG FMR1"]
    D --> E["Hành động Đích: Tầm soát Ung thư PTEN, Nguy cơ FXPOI/FXTAS Gia đình, Tư vấn Tái mắc"]
    C -- "Động kinh Nhũ nhi / Kháng thuốc (DEE)" --> F["Bảng Gen Động kinh / Rapid Trio-WES Khẩn + Thử Vitamin (B6/PLP/Biotin) & Glucose DNT"]
    F --> G{"Kiểu gen Động kinh Chính xác?"}
    G -- "SCN1A Mất chức năng (Dravet)" --> H["NGƯNG Chẹn Na+ (CBZ/LTG/PHT)! Dùng Clobazam / Valproate / Fenfluramine / Stiripentol"]
    G -- "SCN2A / SCN8A Tăng chức năng / KCNQ2" --> I["Dùng Thuốc Chẹn Kênh Na+ (Oxcarbazepine / Phenytoin / Carbamazepine)"]
    G -- "SLC2A1 (GLUT1) / ALDH7A1 / TSC" --> J["Chế độ Ăn Ketone (SLC2A1) | Pyridoxine (ALDH7A1) | Vigabatrin + Everolimus (TSC)"]
```

!!! tip "Điểm lâm sàng cốt yếu — Luôn Đo Chu vi Vòng đầu (OFC) ở Mọi Trẻ Rối loạn Phổ Tự kỷ!"
    Khoảng **~10–20% trẻ tự kỷ kèm đầu to rõ rệt (OFC $\ge +2,5\text{ đến }+3$ SD)** mang biến thể dòng mầm gây bệnh trên gen ***PTEN***! Phát hiện *PTEN* ở trẻ tự kỷ lập tức khởi động **tầm soát siêu âm tuyến giáp cứu mạng từ 7 tuổi và tầm soát ung thư vú/thận/nội mạc tử cung tuổi trưởng thành**!

### 3. Ca lâm sàng & Phân tích thực hành
> **Tình huống lâm sàng:** Một bé gái 7 tháng tuổi phát triển bình thường nhập cấp cứu vì cơn co giật nửa người trái kéo dài 35 phút khi sốt nhẹ 38,3°C sau tiêm chủng. Trong 3 tháng tiếp theo, bé có thêm 3 cơn co giật kéo dài khi tắm nước ấm và sốt virus nhẹ. MRI não bình thường; ban đầu bé được kê **carbamazepine**, sau đó cơn co giật **bùng phát nghịch lý dữ dội thành giật cơ hằng ngày và trạng thái động kinh tái diễn**! Giải trình tự bảng gen động kinh khẩn cấp phát hiện biến thể vô nghĩa *de novo* trên ***SCN1A*** (`c.664C>T`, `p.Arg222*`).
>
> **Biện luận chẩn đoán & xử trí:** Trạng thái động kinh nửa người kéo dài kích phát bởi sốt/nhiệt độ ở tuổi nhũ nhi và nặng vọt khi dùng chẹn kênh natri là bệnh cảnh sách giáo khoa của **Hội chứng Dravet (thiếu hụt đơn bội *SCN1A*)**. Vì *SCN1A* mã hóa kênh Nav1.1 tập trung chủ yếu ở **nơ-ron trung gian ức chế GABA**, carbamazepine càng dập tắt hệ ức chế khiến cơn giật bùng nổ! **Cứu nguy lâm sàng lập tức:** (1) **NGƯNG NGAY carbamazepine** (và cấm lamotrigine/oxcarbazepine/phenytoin); (2) chuyển sang **clobazam + valproate** (bổ sung **fenfluramine** hoặc **stiripentol** nếu cần); (3) lập kế hoạch cấp cứu hạ sốt/cắt cơn (tránh tắm nước nóng); và (4) tư vấn nguy cơ tái mắc ~1–5% do khảm tế bào mầm ở bố/mẹ!
>
> **Nguồn trích dẫn & Bằng chứng Ca lâm sàng:** *Ca di truyền động kinh nhi minh họa xây dựng theo đồng thuận quốc tế Hội chứng Dravet liên quan *SCN1A* ([OMIM #607208](https://omim.org/entry/607208)), nhấn mạnh phản ứng làm nặng co giật nghịch lý do thuốc chẹn kênh natri.* Bằng chứng nền tảng: Wirrell EC và cs., Đồng thuận quốc tế chẩn đoán và quản lý Hội chứng Dravet (*Epilepsia* 2022; [PMID: 35490361](https://pubmed.ncbi.nlm.nih.gov/35490361/)); Smith L và cs., Hướng dẫn NSGC về Xét nghiệm Di truyền Động kinh (*J Genet Couns* 2023; [PMID: 36458544](https://pubmed.ncbi.nlm.nih.gov/36458544/)).

---

## Tự lượng giá & Ôn tập nhanh

??? question "Câu hỏi 1: Một bé trai 4 tuổi được chẩn đoán hội chứng X dễ gãy (đột biến đầy đủ >200 lần lặp CGG trên *FMR1*). Mẹ bé (32 tuổi) và ông ngoại (64 tuổi) đều được xác định mang tiền đột biến *FMR1* (`85 lần lặp CGG`). Nguy cơ sức khỏe tuổi trưởng thành riêng biệt cần tư vấn cho TỪNG NGƯỜI là gì?"
    **Đáp án:** (1) **Người mẹ** có **nguy cơ ~20% Suy Buồng trứng Sớm liên quan X Dễ gãy (FXPOI)** (mãn kinh sớm trước tuổi 40, giảm sinh sản, loãng xương) và nguy cơ truyền 50% mỗi thai kỳ (với xác suất mở rộng thành đột biến đầy đủ rất cao). (2) **Ông ngoại** có **nguy cơ ~40% Hội chứng Run/Thất điều liên quan X Dễ gãy (FXTAS)** (run chủ ý, thất điều tiểu não, suy giảm điều hành và dấu hiệu tăng tín hiệu T2 cuống tiểu não giữa MCP trên MRI), gây ra bởi **độc tính tăng quá mức mRNA *FMR1*** chứ không phải mất FMRP!

??? question "Câu hỏi 2: Một trẻ 9 tháng tuổi bị động kinh giật cơ–mất trương lực kháng trị, đầu nhỏ mắc phải và MRI não bình thường. Chọc dò tủy sống cho thấy glucose dịch não tủy 34 mg/dL trong khi đường máu song song 96 mg/dL (`tỷ số = 0,35`). Gen nào nhiều khả năng đột biến nhất và liệu pháp đặc hiệu đầu tay là gì?"
    **Đáp án:** Gen ***SLC2A1*** (**Hội chứng Thiếu hụt GLUT1, OMIM #606777**, trội *de novo*). **Tỷ số glucose DNT/máu <0,45** kèm lactate DNT bình thường là dấu ấn chẩn đoán. Liệu pháp chuẩn vàng mang tính cứu sống là **Chế độ ăn Sinh Ketone (Ketogenic Diet)** (cung cấp thể ceton đi vào não qua kênh monocarboxylate độc lập với GLUT1), giúp cắt cơn động kinh và bảo vệ phát triển não bộ!


---

## Tài liệu Tham khảo & Nguồn Trích dẫn

1. Manickam K, McClain MR, Demmer LA, et al. Exome and genome sequencing for pediatric patients with congenital anomalies or intellectual disability: an evidence-based clinical guideline of the ACMG. *Genet Med*. 2021;23(11):2029–2037. [PMID: 34211152](https://pubmed.ncbi.nlm.nih.gov/34211152/)
2. Spector E, Behlmann A, Kronquist K, et al. Laboratory testing for fragile X, 2021 revision: a technical standard of the ACMG. *Genet Med*. 2021;23(5):799–812. [PMID: 33795824](https://pubmed.ncbi.nlm.nih.gov/33795824/)
3. Wirrell EC, Hood V, Knupp KG, et al. International consensus on diagnosis and management of Dravet syndrome. *Epilepsia*. 2022;63(7):1761–1777. [PMID: 35490361](https://pubmed.ncbi.nlm.nih.gov/35490361/)
4. Smith L, Malinowski J, Ceulemans S, et al. Genetic testing and counseling for the unexplained epilepsies: An evidence-based practice guideline of the NSGC. *J Genet Couns*. 2023;32(2):266–280. [PMID: 36458544](https://pubmed.ncbi.nlm.nih.gov/36458544/)
5. Hsieh TC, Bar-Haim A, Moosa S, et al. GestaltMatcher facilitates rare disease matching using facial phenotype descriptors. *Nat Genet*. 2022;54(3):349–357. [PMID: 35165451](https://pubmed.ncbi.nlm.nih.gov/35165451/)
6. Hunter JE et al. *FMR1* Disorders. *GeneReviews*. [NBK1384](https://www.ncbi.nlm.nih.gov/books/NBK1384/) | OMIM #607208 (Dravet *SCN1A*): [omim.org/entry/607208](https://omim.org/entry/607208)
