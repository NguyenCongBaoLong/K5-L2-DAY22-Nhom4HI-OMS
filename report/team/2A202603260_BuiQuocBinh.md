# Báo cáo cá nhân Day 22 OMS

- **Họ tên**: Bùi Quốc Bình
- **MSSV**: 2A202603260
- **Nhóm / Ca**: Nhom4HI — K5-L2, ca chiều (`class-b`, bộ ảnh `d22_wb01.jpg` – `d22_wb20.jpg`)

## Phần việc phụ trách

- **Vai trò**: Annotator 3 (Sửa prelabel OMS & gán độc lập lần 2).
- **CP1 (Calibration)**: Tham gia calibration trên 4 ảnh `d22_c01.jpg` – `d22_c04.jpg`, thống nhất seat map `zoe_rear_v1` (chỉ gán `S3`, `S4`, `S5`; cấm `S1`, `S2`), quy tắc trẻ em (`age=child`, `can_review=true`), ghế trẻ em trống (`child_seat`), và quy tắc gán `belt` trên ảnh thiếu sáng.
- **CP2 — Lần 1 (Sửa prelabel OMS Job 3 & 4)**: Kiểm tra trực tiếp từng ảnh và sửa toàn bộ 10 ảnh `d22_wb11.jpg` – `d22_wb20.jpg` khởi tạo từ `data/prelabels/work_noisy.xml`.
- **CP2 — Gán độc lập lần 2** (trên task riêng, không xem bản của Nguyễn Thị Ngọc trước khi export):
  - **OMS độc lập** (1 ảnh): `d22_wb08.jpg`.
  - **Pose 17 điểm độc lập** (2 ảnh): `d22_wb08.jpg` (2 người tại `S3`, `S5`) và `d22_wb20.jpg` (1 trẻ tại `S5`).
- **CP3–CP4**: Tổng hợp danh sách lỗi đã phát hiện & sửa từ `work_noisy.xml` gửi Trưởng nhóm (Nguyễn Công Bảo Long) để cập nhật `qc/review_log.csv` và `report/team/group_report.md`; hoàn thiện báo cáo cá nhân `report/team/2A202603260_BuiQuocBinh.md` và nộp URL fork trên LMS.

## Đóng góp và kiểm chéo

- **Xử lý lỗi prelabel (`d22_wb11.jpg` – `d22_wb20.jpg`)**: Khắc phục toàn bộ 3 `ERROR`, 1 `REVIEW` trong `reports/noisy/issues.csv` cùng các lỗi thị giác không hiện trên checker (số box hợp lệ tăng từ 19 lên 24):
  - `d22_wb11.jpg`: sửa lỗi `E_SEAT_LAYOUT` (`seat=S1` → `S3`), bổ sung `person` bị bỏ sót ở `S5`, cập nhật `belt=not_fastened`.
  - `d22_wb12.jpg`: bổ sung thuộc tính `belt=not_fastened` bị thiếu ở `S3` (`E_SCHEMA`); đổi nhãn thùng carton ở `S5` từ `person` (`belt=fastened`) sang `item`.
  - `d22_wb13.jpg`: bổ sung trẻ sơ sinh bị bỏ sót (`person`, `seat=S3`, `age=child`, `belt=unknown`, `can_review=true`) trong `child_seat`.
  - `d22_wb14.jpg`: xóa box `person` trùng lặp ở `S3` (`R_DUP_SEAT`), đặt `belt=not_fastened`.
  - `d22_wb15.jpg`: sửa `person` ở `S5` từ `age=adult`, `can_review=false` sang `age=child`, `can_review=true`, `belt=not_fastened` và bổ sung box `child_seat` bị thiếu tại `S5`.
  - `d22_wb16.jpg`: đổi nhãn nôi trẻ em trống ở `S3` từ `person` (`belt=fastened`) sang `child_seat`.
  - `d22_wb17.jpg`: bổ sung trẻ em bị bỏ sót (`person`, `seat=S3`, `age=child`, `belt=not_fastened`, `can_review=true`) trong `child_seat` ở `S3`.
  - `d22_wb18.jpg`: bổ sung trẻ sơ sinh bị bỏ sót (`person`, `seat=S3`, `age=child`, `belt=unknown`, `can_review=true`, `occluded=1`); đã kiểm tra tăng sáng vùng tối ở `S5` để xác nhận `child_seat` tại `S5` trống.
  - `d22_wb19.jpg`: đổi nhãn ba lô ở `S3` từ `person` (`belt=fastened`) sang `item`; bổ sung `belt=not_fastened` cho `person` ở `S5` (`E_SCHEMA`).
  - `d22_wb20.jpg`: bổ sung trẻ em bị bỏ sót (`person`, `seat=S5`, `age=child`, `belt=not_fastened`, `can_review=true`) trong `child_seat` ở `S5`.
- **Kiểm chéo độc lập với Nguyễn Thị Ngọc (`d22_wb08.jpg`, `d22_wb20.jpg`)**:
  - Gán độc lập OMS cho `d22_wb08.jpg` (3 boxes: `child_seat` `S3`, `person` `age=child` `S3` với `can_review=true`, `person` `age=adult` `S5`).
  - Gán độc lập Pose 17 điểm cho 3 nhân vật trên `d22_wb08.jpg` và `d22_wb20.jpg`, tuân thủ quy ước ID theo ảnh (1 = mũi, chẵn 2–16 = bên phải ảnh, lẻ 3–17 = bên trái ảnh), gắn thuộc tính `seat` khớp với box OMS, và đặt `outside=1` cho 2 điểm cổ chân (`16, 17`) của người lớn `S5` ở `d22_wb08.jpg` do bị cắt ngoài mép dưới khung hình.
- **Một ca điển hình đã giải quyết (`d22_wb15.jpg` & `d22_wb18.jpg`)**:
  - Tại `d22_wb15.jpg` ghế `S5`, prelabel nhận diện nhân vật là `adult` (`can_review=false`) và bỏ qua hoàn toàn ghế trẻ em. Sau khi đối chiếu ảnh gốc, nhân vật là trẻ em ngồi trên ghế trẻ xanh → sửa `age=child`, bật `can_review=true`, đặt `belt=not_fastened` và vẽ bổ sung `child_seat` tại `S5`.
  - Tại `d22_wb18.jpg`, vùng `S5` rất tối nên dễ gây nhầm lẫn; sau khi kiểm tra chi tiết vùng tối xác nhận `child_seat` tại `S5` trống, đồng thời phát hiện và bổ sung trẻ sơ sinh trong nôi tại `S3` (chân chạm mép dưới `y=639` nên đặt `occluded=1`, `can_review=true`).

## Bằng chứng

- Tệp prelabel gốc và báo cáo lỗi khởi tạo: `data/prelabels/work_noisy.xml`, `reports/noisy/issues.csv` (`n_error=3`, `n_review=1`, 19 boxes).
- Kết quả chuẩn hóa và tự kiểm cục bộ phần việc của Bùi Quốc Bình (`oms_lab check`):
  - `work/binh/oms_wb11_wb20_after.xml` (`d22_wb11.jpg`–`d22_wb20.jpg`, 10 ảnh, 24 boxes): `n_error=0`, `n_review=5` (`R_PENDING` do 5 box trẻ em bật `can_review=true`).
  - `work/binh/oms_wb08_independent.xml` (`d22_wb08.jpg`, 1 ảnh, 3 boxes): `n_error=0`, `n_review=1` (`R_PENDING` cho trẻ em tại `S3`).
  - `work/binh/pose_wb08_wb20_independent.xml` (`d22_wb08.jpg`, `d22_wb20.jpg`, 2 ảnh, 3 skeletons): `n_error=0`, `n_review=0` (đều đạt `IN_SCOPE`).
  - Ghi chú calibration: `work/binh/calibration_notes.md`; tổng hợp lỗi bàn giao cho `qc/review_log.csv`: `work/binh/binh_review_log_rows.csv` và `work/binh/binh_review_notes_for_long.md`.
- Tệp liên quan khi nộp cuối: `TEAM.md`, `qc/review_log.csv`, `exports/before/oms.xml`, `exports/before/pose.xml`, `exports/after/oms.xml`, `exports/after/pose.xml`, `report/team/group_report.md`.
