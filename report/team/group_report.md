# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

*Người viết mục: Nguyễn Thị Ngọc.*

**Ca và gói ảnh**

| Mục | Giá trị |
|---|---|
| Lớp / ca | K5-L2, ca chiều, `class-b` |
| Mã gói | `class-b-student` (giải nén ngoài fork, cài bằng `python -m oms_lab install-pack --pack "<thư mục class-b-student>"`) |
| Manifest gói | `qc/pack_manifest.jsonl`, 20 dòng `split=work`, giữ nguyên do lệnh cài gói tạo. SHA-256: `42f422c6d1bd913ee2a798979ed2bed819f88655a5fd428e852c706b920080b0` |
| Ảnh bài làm | `d22_wb01.jpg`–`d22_wb20.jpg`, 960×640, RGB tổng hợp, camera `sviro_zoe_rear` |
| Ảnh vẽ mới (`prelabel=none`) | `wb01`–`wb10` |
| Ảnh sửa prelabel (`prelabel=noisy`) | `wb11`–`wb20`, khởi tạo từ `data/prelabels/work_noisy.xml`. Prelabel cố ý có lỗi, chỉ dùng làm điểm xuất phát, không nộp lại |
| Ảnh Pose (`pose_required=true`) | `wb01`, `wb03`, `wb04`, `wb05`, `wb08`, `wb09`, `wb13`, `wb20` |
| Gán độc lập lần 2 | OMS: `wb08`, `wb11`, `wb13`, `wb15`, `wb17`. Pose: `wb08`, `wb13`, `wb20` |
| Calibration (không nộp) | `d22_c01`–`d22_c04` trong starter |

Task CVAT: `class-b-Nhom4HI-OMS` (20 ảnh, segment size 5, overlap 0, 4 job) và `class-b-Nhom4HI-Pose` (8 ảnh, segment size 4, overlap 0, 2 job), cùng một task phụ cho lượt gán độc lập. Nhãn nạp từ `config/cvat_oms_labels.json` và `config/cvat_pose_labels.json`. Export dùng định dạng CVAT for images 1.1 ở cấp task, đã tắt *Save images*.

**Seat map áp dụng: `zoe_rear_v1`** (`config/seat_maps/zoe_rear.json`)

| Mã ghế | Trạng thái trên camera | Cách nhóm áp dụng |
|---|---|---|
| S1 (ghế lái) | `not_present` | Không gán. Gán S1 là lỗi `E_SEAT_LAYOUT` |
| S2 (ghế phụ) | `not_present` | Không gán. Gán S2 là lỗi `E_SEAT_LAYOUT` |
| S3 | `observable`, ghế bên trái ảnh | Hông người hoặc đế ghế trẻ em đặt ở chỗ ngồi bên trái băng sau |
| S4 | `observable`, ghế giữa | Chỉ dùng khi hông nằm giữa băng sau. Trong bộ ảnh, ghế này thường trống, nhưng vẫn là ghế thật |
| S5 | `observable`, ghế bên phải ảnh | Hông người hoặc đế ghế trẻ em đặt ở chỗ ngồi bên phải băng sau |

Quy ước nhóm thống nhất từ calibration:

- Ghế được xác định theo chỗ hông đặt lên bệ ghế, không theo vị trí đầu hay tay. Với `child_seat` và `item`, ghế được xác định theo chỗ đế vật đặt lên.
- Nhóm không suy ghế từ tâm box. Các dải `bands_x_fraction` trong seat map (S3 `[0, 0.35]`, S4 `[0.35, 0.65]`, S5 `[0.65, 1]`, vùng mơ hồ ±0.04) chỉ dùng để nhận ra ca cần xem lại, không dùng làm luật gán.
- Skeleton Pose mang thuộc tính `seat` trùng với box `person` cùng ảnh. Thuộc tính này là khóa nối giữa hai task (không dùng `shape_id` của CVAT).
- `item` nằm trên sàn hoặc ở vị trí khác ngoài ghế được gán `floor` hoặc `other`.

**Bộ dữ liệu và giấy phép**

- Nguồn: SVIRO (Synthetic Vehicle Interior Rear Seat Occupancy), Renault Zoe, tập train, camera hàng ghế sau. Tác giả: Dias da Cruz, Wasenmüller, Beise, Stifter, Stricker, WACV 2020, DFKI. https://sviro.kl.dfki.de/
- Giấy phép: **CC BY-NC-SA 4.0**. Phải ghi công DFKI / SVIRO, không dùng cho mục đích thương mại, phát lại bản sửa thì giữ cùng giấy phép. Chi tiết ở `data/licenses/SVIRO.md`.
- Ảnh là cảnh render (`capture_kind=synthetic`, `subject_kind=synthetic_person`), không có hành khách thật và không có trẻ thật. Vì vậy, recall trẻ thật là N/A. Bỏ sót trẻ tổng hợp vẫn tính là Rework trong lab.
- Nguồn không có nhãn dây an toàn, nên `belt` được điền theo phần nhìn thấy. Khi không đủ căn cứ, nhóm gán `unknown` và ghi review.
- Pose gốc của nguồn là xương Unreal, không có mũi, mắt và tai. Nhóm vẫn gán đủ 17 điểm theo guideline, ID 1–17 theo ảnh (ID chẵn = bên phải ảnh).
- Dữ liệu chỉ nằm trên máy lab. JPEG của gói lớp, file ZIP và `work_noisy.xml` không được commit lên fork (xem `.gitignore` và `docs/DATA_USAGE.md`). Fork chỉ chứa XML export, CSV QC, báo cáo và `qc/pack_manifest.jsonl`.

## Before/after và ca khó

Ghi tên ảnh, mã annotation khi có, bất đồng giữa hai lượt gán và cách reviewer xử lý. Nêu trường hợp pose chưa đủ scope kèm bằng chứng.

## QC và quyết định bàn giao

Liên kết phiếu QC và review log. Ghi Release, Hold hoặc Rework cùng căn cứ.

## Phân công và lệnh chạy lại

Liên kết TEAM.md. Ghi lệnh dùng để chuẩn hóa, chạy checker và kiểm bài nộp.
