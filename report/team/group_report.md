# Báo cáo nhóm Day 22 OMS — Nhóm 4HI

## Seat map và bộ dữ liệu

*Người viết mục: Nguyễn Thị Ngọc.*

**Ca và gói ảnh**

| Mục | Giá trị |
|---|---|
| Lớp / ca | K5-L2, ca chiều, `class-b` |
| Mã gói | `class-b-student` (giải nén ngoài fork, cài bằng `python -m oms_lab install-pack --pack "<thư mục class-b-student>"`) |
| Manifest gói | [qc/pack_manifest.jsonl](../../qc/pack_manifest.jsonl), 20 dòng `split=work`, giữ nguyên do lệnh cài gói tạo. SHA-256: `42f422c6d1bd913ee2a798979ed2bed819f88655a5fd428e852c706b920080b0` |
| Ảnh bài làm | `d22_wb01.jpg`–`d22_wb20.jpg`, `960×640`, RGB tổng hợp, camera `sviro_zoe_rear` |
| Ảnh vẽ mới (`prelabel=none`) | `wb01`–`wb10` |
| Ảnh sửa prelabel (`prelabel=noisy`) | `wb11`–`wb20`, khởi tạo từ `data/prelabels/work_noisy.xml` (cố ý có lỗi, không nộp lại) |
| Ảnh Pose (`pose_required=true`) | `wb01`, `wb03`, `wb04`, `wb05`, `wb08`, `wb09`, `wb13`, `wb20` |
| Gán độc lập lần 2 | OMS: `wb08`, `wb11`, `wb13`, `wb15`, `wb17`. Pose: `wb08`, `wb13`, `wb20` |
| Calibration (không nộp) | `d22_c01`–`d22_c04` trong starter |

**Seat map áp dụng: `zoe_rear_v1`** ([config/seat_maps/zoe_rear.json](../../config/seat_maps/zoe_rear.json))

| Mã ghế | Trạng thái trên camera | Cách nhóm áp dụng |
|---|---|---|
| S1 (ghế lái) | `not_present` | Không gán. Gán S1 là lỗi `E_SEAT_LAYOUT` |
| S2 (ghế phụ) | `not_present` | Không gán. Gán S2 là lỗi `E_SEAT_LAYOUT` |
| S3 | `observable`, ghế bên trái ảnh | Hông người hoặc đế ghế trẻ em đặt ở chỗ ngồi bên trái băng sau |
| S4 | `observable`, ghế giữa | Chỉ dùng khi hông nằm giữa băng sau (trong bộ ảnh thường trống nhưng vẫn là ghế thật) |
| S5 | `observable`, ghế bên phải ảnh | Hông người hoặc đế ghế trẻ em đặt ở chỗ ngồi bên phải băng sau |

**Bộ dữ liệu và giấy phép**

- **Nguồn**: SVIRO (Synthetic Vehicle Interior Rear Seat Occupancy), Renault Zoe, tập train, camera hàng ghế sau (Dias da Cruz et al., WACV 2020, DFKI, https://sviro.kl.dfki.de/).
- **Giấy phép**: **CC BY-NC-SA 4.0** (chi tiết tại [data/licenses/SVIRO.md](../../data/licenses/SVIRO.md) và [docs/DATA_USAGE.md](../../docs/DATA_USAGE.md)). Ảnh tổng hợp (`capture_kind=synthetic`, `subject_kind=synthetic_person`), recall trẻ thật là N/A nhưng bỏ sót trẻ tổng hợp vẫn tính Rework.
- **Quy định dữ liệu**: Ảnh JPEG gói lớp, tệp ZIP và `work_noisy.xml` được giữ cục bộ trên máy lab, không commit lên fork public.

## Before/after và ca khó

- **Tóm tắt biến động Before → After** (`reports/compare/compare.json`):
  - `exports/before/` (gộp bản gán lần 1 của Hưng, Ngọc, Bình): `20` ảnh OMS (`41` boxes), `8` ảnh Pose (`9` skeletons), `0` `ERROR`, `9` `REVIEW` (gồm **2 `R_CHILD_REVIEW_FLAG`**, 6 `R_PENDING`, 1 `R_SCOPE`).
  - `exports/after/` (sau review & đối chiếu bản độc lập lần 2): `20` ảnh OMS (`41` boxes), `8` ảnh Pose (**`10` skeletons** — đủ 10/10 `person` trên 8 ảnh Pose), **`0` `ERROR`**, **`0` `R_CHILD_REVIEW_FLAG`**, `8` `R_PENDING` (đủ 8/8 box trẻ em bật `can_review=true`), `1` `R_SCOPE`.
- **Xử lý prelabel `work_noisy.xml` (`d22_wb11.jpg` – `d22_wb20.jpg`)**:
  - Sửa toàn bộ 3 `ERROR` (`E_SEAT_LAYOUT` `S1→S3` tại `d22_wb11.jpg`; `E_SCHEMA` thiếu `belt` tại `d22_wb12.jpg`, `d22_wb19.jpg`) và 1 `REVIEW` (`R_DUP_SEAT` xóa box trùng tại `d22_wb14.jpg`).
  - Sửa các lỗi thị giác không hiện trên checker (tăng từ 19 lên 24 boxes): bổ sung 4 trẻ bị sót (`d22_wb13.jpg`, `d22_wb17.jpg`, `d22_wb18.jpg`, `d22_wb20.jpg`), sửa trẻ bị gán nhầm `adult` & bổ sung `child_seat` (`d22_wb15.jpg`), bổ sung người lớn bị sót (`d22_wb11.jpg` `S5`), đổi 3 vật/nôi trống bị gán nhầm `person` về đúng `item`/`child_seat` (`d22_wb12.jpg`, `d22_wb16.jpg`, `d22_wb19.jpg`).
- **Đối chiếu bản gán độc lập lần 2 (5 ảnh OMS: `wb08, wb11, wb13, wb15, wb17`; 3 ảnh Pose: `wb08, wb13, wb20`)**:
  - **Đồng thuận nhãn OMS**: 100% trùng khớp lớp, `seat`, `age`, `belt`, `can_review` trên cả 5 ảnh độc lập; IoU trước chốt đạt `0.852–0.991` ngoại trừ box trẻ `S3` tại `d22_wb13.jpg` (`IoU=0.660`).
  - **Ca bất đồng OMS & Pose tại `d22_wb13.jpg`**: Bản lần 1 của Bình (`ybr=548`) cắt mất phần đầu tối của trẻ sơ sinh trong nôi `S3`, và bản Pose lần 1 của Ngọc để `0` skeleton. Sau khi reviewer (Long) soi ảnh gốc xác nhận đầu trẻ kéo xuống `y≈590`, nhóm chốt box trẻ `S3` theo bản Hưng (`162.9, 379.5, 340.1, 594.8`, `occluded=1`, `can_review=true`) và bổ sung skeleton `S3` của Hưng (`11 visible, 6 occluded, 0 outside`, đạt `IN_SCOPE`) vào `exports/after/pose.xml`.
  - **Ca bất đồng Pose tại `d22_wb08.jpg` và `d22_wb20.jpg`**: Bản độc lập của Bình phản ánh chính xác hơn các điểm nhìn thấy rõ ở `S5` (`d22_wb08.jpg`: `14v/1o/2x`, chỉ 2 cổ chân `16, 17` đặt `outside=1` do cắt mép dưới; `d22_wb20.jpg`: `16v/1o/0x`) → reviewer chốt bản của Bình vào `exports/after/pose.xml`.
  - **Ca sửa cờ `R_CHILD_REVIEW_FLAG`**: Bật `can_review=true` cho 2 box trẻ `S3` tại `d22_wb04.jpg` (`92258c17549c4aac-b2`) và `d22_wb05.jpg` (`34a27eb5dca8b327-b2`).
  - **Ca lệch cờ `occluded` (`wb11, wb13, wb15, wb17`)**: IoU đều `0.961–0.991`; reviewer đối chiếu ảnh, thống nhất giữ `occluded=1` với các box bị che/cắt mép đáng kể và ghi vào review log.
- **Ca Pose chưa đủ scope (`UNCERTAIN_SCOPE`)**:
  - `d22_wb01.jpg` (`e8e680bd647e83b3-p1`, `person` `S3`): Ảnh cabin cực tối, chỉ thấy mờ viền áo sọc, vai và bàn tay phải; mặt và thân dưới chìm trong bóng tối (`3 visible, 5 occluded, 9 outside` — dưới ngưỡng `6 visible`). Nhóm giữ nguyên box OMS (`belt=unknown`), giữ skeleton kèm cảnh báo `R_SCOPE` và xác nhận `UNCERTAIN_SCOPE` trong `qc/review_log.csv`.
  - `d22_wb03.jpg` (`S3`): Cậu bé đội mũ ngồi trực tiếp trên băng ghế không có `child_seat`; theo guideline không đoán tuổi bằng kích thước nên gán `adult`, ghi nhận để Coach tham khảo.

## QC và quyết định bàn giao

- **Bằng chứng QC**:
  - Phiếu QC 4 (đủ 8/8 mục `yes` kèm ảnh và annotation UID): [qc/qc_form.csv](../../qc/qc_form.csv).
  - Nhật ký review (14 dòng ghi đủ sửa prelabel, bất đồng độc lập và `R_SCOPE`): [qc/review_log.csv](../../qc/review_log.csv).
- **Quyết định bàn giao đề xuất**: **Release**
  - **Căn cứ**:
    1. Bản cuối `exports/after/` đạt **`0` `ERROR`** trên toàn bộ 20 ảnh OMS (41 boxes) và 8 ảnh Pose (10 skeletons); **0 `R_CHILD_REVIEW_FLAG`**; toàn bộ 8/8 trẻ em đều được gán đúng `age=child` + `can_review=true` và kiểm tra không bỏ sót trẻ.
    2. 5 ảnh OMS độc lập đạt 100% đồng thuận lớp và thuộc tính (`seat`, `age`, `belt`, `can_review`); ca bất đồng `d22_wb13.jpg` (IoU 0.660 & thiếu skeleton Pose) và `d22_wb08.jpg`, `d22_wb20.jpg` đã được reviewer đối chiếu trực tiếp ảnh gốc và chốt triệt để.
    3. 8/8 mục trong `qc/qc_form.csv` đạt `yes` có bằng chứng; ca `UNCERTAIN_SCOPE` duy nhất (`d22_wb01.jpg`) đã được giải trình đầy đủ bằng chứng ảnh tối.

## Phân công và lệnh chạy lại

- **Danh sách thành viên & phân công**: Xem [TEAM.md](../../TEAM.md) và 4 báo cáo cá nhân trong [report/team/](.).
- **Lệnh chạy lại chuẩn hóa, kiểm tra, xóa metadata và nghiệm thu bài nộp** (từ gốc repo sau khi kích hoạt `.venv`):

```powershell
# 1. Cài gói đề và kiểm tra môi trường
python -m oms_lab install-pack --pack "D:\class-b-student"
python -m pytest -q
python -m oms_lab preflight --config config/lab.yaml

# 2. Chuẩn hóa & kiểm tra prelabel khởi tạo
python -m oms_lab normalize --input data/prelabels/work_noisy.xml --manifest work/images.jsonl --out work/noisy
python -m oms_lab check --input work/noisy --out reports/noisy --config config/lab.yaml

# 3. Chuẩn hóa, kiểm tra và so sánh before/after
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare

# 4. Công cụ bonus lập bảng bằng chứng Pose (src/pose_evidence.py) và unit test
python src/pose_evidence.py --oms exports/before/oms.xml --pose exports/before/pose.xml --manifest work/images.jsonl --out reports/pose_evidence_before.csv
python src/pose_evidence.py --oms exports/after/oms.xml --pose exports/after/pose.xml --manifest work/images.jsonl --out reports/pose_evidence_after.csv
python -m pytest -q tests/test_pose_evidence.py

# 5. Làm sạch metadata XML và kiểm tra bài nộp
python -m oms_lab strip-metadata
python -m oms_lab verify-submission
```
