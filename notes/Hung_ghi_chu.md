# Ghi chú làm việc — Hưng (Annotator 1)

Phạm vi theo [PHAN_CONG_NHOM4HI.md](../PHAN_CONG_NHOM4HI.md):

- Lần 1: OMS `d22_wb01`–`d22_wb05` (ảnh trống), Pose `wb01`, `wb03`, `wb04`, `wb05`.
- Gán độc lập lần 2 (task riêng, **không mở `work_noisy.xml` hay XML của Bình/Ngọc** trước khi export): OMS `wb11`, `wb13`, `wb15`; Pose `wb13`.

Ảnh 960×640. Tọa độ dưới đây là **ước lượng bằng mắt (±15 px)** từ bản tăng sáng, chỉ để định hướng và để reviewer đối chiếu nhanh. Box thật phải vẽ trong CVAT, ôm sát phần nhìn thấy.

Quy ước dùng chung: trái ảnh = S3, giữa = S4, phải ảnh = S5, theo vị trí **hông**. Không dùng S1/S2. Bị cắt ở mép ảnh (truncation) không phải `occluded`; chỉ bật `occluded` khi bị vật khác che.

---

## 1. Calibration `d22_c01`–`d22_c04` (không nộp)

| Ảnh | Quan sát | Nhãn dự kiến |
|---|---|---|
| c01 | Trẻ sơ sinh nằm trong ghế sơ sinh, trái ảnh. S4, S5 trống. Hai khóa cài trên bệ ghế là bộ phận xe. | `person` S3 `child` `can_review=true`; `child_seat` S3. Belt: thân trẻ thấy rõ, không có dây → `not_fastened`. Không vẽ `item` cho khóa cài. |
| c02 | Người lớn nữ ngồi trái ảnh, ảnh rất tối. Vật sọc đỏ ở đáy phải là ghế trước (bộ phận xe). | `person` S3 `adult` `can_review=false`. Belt: vùng ngực quá tối → `unknown`. Không vẽ `item`. |
| c03 | Ghế sơ sinh **trống** (có quai xách) ở trái ảnh, không có người. | Chỉ `child_seat` S3, box gồm cả quai xách. |
| c04 | Rất tối. Trẻ đeo băng đô ngồi trên ghế trẻ em ở phải ảnh. | `person` S5 `child` `can_review=true`; `child_seat` S5. Belt `unknown` (quá tối). |

Bài học áp vào bài làm: ghế trẻ trống vẫn vẽ; trẻ trên ghế trẻ / ghế sơ sinh → `child` + `can_review=true`; ảnh tối thì `unknown` chứ không đoán `fastened`; ghế trước, khóa cài, dây treo ở cột xe không phải `item`.

---

## 2. Lần 1 — OMS Job 1 (`wb01`–`wb05`)

| Ảnh | Đối tượng | Box ước lượng (xtl, ytl, xbr, ybr) | Thuộc tính |
|---|---|---|---|
| wb01 | `person` người lớn trái ảnh, áo sọc, ảnh rất tối | ~(155, 110, 420, 640) | S3, `adult`, belt `unknown`, `can_review=false` |
| wb02 | `person` người lớn nữ phải ảnh, áo sọc | ~(540, 100, 800, 640) | S5, `adult`, belt `not_fastened`, `can_review=false` |
| wb03 | `person` cậu bé đội mũ, quần yếm, trái ảnh | ~(140, 60, 500, 640) | S3, `adult` (xem ca khó), belt `not_fastened`, `can_review=false` |
| wb03 | `person` người lớn nữ váy kẻ, phải ảnh | ~(440, 65, 810, 640) | S5, `adult`, belt `not_fastened`, `can_review=false` |
| wb04 | `child_seat` ghế trẻ quay về trước, trái ảnh | ~(30, 170, 395, 640) | S3 |
| wb04 | `person` trẻ áo trắng quần jean trong ghế | ~(75, 290, 330, 600) | S3, `child`, belt `not_fastened`, **`can_review=true`**, `occluded=1` (thành ghế che một phần) |
| wb05 | `child_seat` ghế sơ sinh có quai xách, trái ảnh | ~(75, 335, 380, 640) | S3 |
| wb05 | `person` trẻ sơ sinh quần yếm xanh trong ghế | ~(140, 380, 330, 640) | S3, `child`, belt `unknown`, **`can_review=true`**, `occluded=1` (quai xách che mặt/ngực) |

## 3. Lần 1 — Pose Job 1 (`wb01`, `wb03`, `wb04`, `wb05`)

Đủ 17 ID mỗi skeleton. ID chẵn = phải ảnh, lẻ = trái ảnh. Điểm ra ngoài khung → `outside=1`. `seat` trên skeleton phải trùng box.

| Ảnh | Skeleton | Ghi chú điểm |
|---|---|---|
| wb01 | 1 skeleton, `seat=S3` | Ảnh tối: đầu, vai, khuỷu, cổ tay phải ảnh (bàn tay ~(380, 520)) nhìn được. Hông/gối/cổ chân chìm tối hoặc ra đáy ảnh → `occluded` nếu còn căn cứ, `outside` nếu không suy được. Nếu < 6 điểm `visible` thì là `UNCERTAIN_SCOPE`: ghi ca khó, không xóa box OMS. |
| wb03 | 2 skeleton: `S3`, `S5` | Cả hai rõ mặt, vai, khuỷu, cổ tay. Cổ chân (16, 17) ra ngoài đáy ảnh → `outside`. Gối có thể sát mép dưới. |
| wb04 | 1 skeleton `S3` (trẻ) | Mặt nghiêng xuống, thấy mắt/tai một bên; vai, khuỷu, cổ tay, gối, cổ chân (giày ~(105, 560) và ~(295, 555)) rõ. Hông bị thành ghế che → `occluded`. |
| wb05 | 1 skeleton `S3` (sơ sinh) | Quai xách che ngang mặt. Đầu ~(285, 400) còn căn cứ → mốc đầu `occluded`. Tay, chân trần (~(150, 610), ~(240, 620)) nhìn được. Bản nháp có 8 điểm `visible` (vai, khuỷu/cổ tay phải ảnh, gối, cổ chân) + mốc đầu `occluded` → `IN_SCOPE`. |

---

## 4. Gán độc lập lần 2 (task riêng)

| Ảnh | Đối tượng | Box ước lượng | Thuộc tính |
|---|---|---|---|
| wb11 | `person` nữ áo xanh, trái ảnh | ~(55, 35, 425, 640) | S3, `adult`, belt `not_fastened`, `can_review=false` |
| wb11 | `person` nữ áo sọc, phải ảnh | ~(440, 75, 815, 640) | S5, `adult`, belt `not_fastened`, `can_review=false` |
| wb13 | `child_seat` ghế sơ sinh, trái ảnh | ~(0, 360, 385, 640) | S3 |
| wb13 | `person` trẻ sơ sinh, chỉ thấy hai chân mang tất | ~(225, 375, 345, 520) | S3, `child`, belt `unknown`, **`can_review=true`**, `occluded=1` |
| wb13 | `item` thùng carton trên băng ghế | ~(553, 355, 800, 595) | `S5` (hông vật nằm phần phải; ghi review nếu Bình gán S4) |
| wb15 | `person` người lớn cúi người, trái ảnh (đầu cắt ở mép trái) | ~(0, 210, 440, 640) | S3, `adult`, belt `unknown` (cúi, che ngực), `can_review=false` |
| wb15 | `child_seat` ghế trẻ hoa văn xanh, phải ảnh | ~(550, 210, 825, 640) | S5 |
| wb15 | `person` trẻ áo xanh trong ghế | ~(600, 215, 790, 585) | S5, `child`, belt `not_fastened`, **`can_review=true`** |

Pose `wb13` (đã chốt): 1 skeleton cho trẻ sơ sinh S3. Trẻ nằm ngửa, chân hướng lưng ghế, đầu nằm trong vùng tối dưới chăn nên mốc đầu (ID 1–5) để `occluded`. Có 11 điểm `visible`, đạt `IN_SCOPE`. Đã sửa lỗi đảo ID trái/phải (lần đầu đánh theo giải phẫu). Đây là ca khó: đầu không nhìn thấy trực tiếp, Long cần đối chiếu với bản của Ngọc.

---

## 5. Ca khó `wb01`–`wb05` (gửi Long cho `group_report.md`)

1. **wb01, ảnh rất tối.** Người S3 khó thấy dây an toàn → `belt=unknown`, không suy `fastened`. Pose có thể thiếu điểm `visible` → kiểm `R_SCOPE`.
2. **wb02, ghế trước ở đáy ảnh.** Mảng sáng có họa tiết ở đáy (~x 270–470, y 500–640) là lưng/tựa đầu ghế trước, bộ phận cố định của xe → **không** vẽ `item`. Dây an toàn treo dọc cột phải, không chéo qua ngực → `not_fastened`.
3. **wb03, tuổi cậu bé đội mũ ở S3.** Trông trẻ hơn người S5 nhưng ngồi thẳng trên băng ghế, không có ghế trẻ. Guideline không cho đoán tuổi bằng kích thước → `adult`. Đưa vào review; nếu reviewer chọn `child` thì phải bật `can_review=true`. Tay hai người chồng nhau ở giữa ghế (x ~440–600): hông mỗi người vẫn ở S3/S5, **không** dùng S4.
4. **wb04, trẻ trên ghế trẻ.** `child` + `can_review=true`; `person` và `child_seat` cùng S3 là bình thường (không phải `R_DUP_SEAT`). Không có dây chéo qua ngực trẻ → `not_fastened`.
5. **wb05, trẻ sơ sinh bị quai xách che mặt.** Là người render (bàn chân trần, tay), không phải búp bê → vẫn là `person child`. Mốc đầu chỉ `occluded` → có thể `UNCERTAIN_SCOPE`. Belt `unknown` vì quai che vùng ngực.

## 6. Việc còn phải làm trong CVAT (người làm: Hưng)

- [ ] Vẽ OMS Job 1 và Pose Job 1, bấm **Save**, báo Long để export `exports/before/`.
- [ ] Gán độc lập `wb11`, `wb13`, `wb15` (OMS) + `wb13` (Pose) trên task riêng. Không mở XML của Bình/Ngọc tới khi cả hai đã export.
- [ ] Sau export: điền annotation id thật vào báo cáo cá nhân và mục ca khó.
