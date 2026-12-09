# Báo cáo cá nhân Day 22 OMS

- **Họ tên**: Nguyễn Công Bảo Long
- **MSSV**: 2A202603297
- **Vai trò**: Trưởng nhóm & Reviewer / QC Lead (Nhóm 4HI — K5-L2, Ca chiều `class-b`)

## Phần việc phụ trách

- **CP1 (Setup & Điều phối)**: Fork và clone repo công khai `K5-L2-DAY22-Nhom4HI-OMS`, thiết lập môi trường `.venv`, cài gói `class-b-student` (`d22_wb01.jpg`–`d22_wb20.jpg`), chạy `pytest` (33/33 pass), `preflight` (`OFFLINE_READY`), phân tích sẵn lỗi prelabel `work_noisy.xml`; tạo 4 task trên CVAT local (`class-b-Nhom4HI-OMS`, `class-b-Nhom4HI-Pose`, `class-b-Nhom4HI-OMS-Indep`, `class-b-Nhom4HI-Pose-Indep`) và phân chia công việc cho 4 thành viên.
- **CP2–CP3 (Gộp XML, Đối chiếu độc lập & QC 4)**:
  - Thu gom, kiểm tra từng file XML của Hưng, Ngọc, Bình (tất cả đạt `0 ERROR`), gộp bản lần 1 thành `exports/before/oms.xml` (20 ảnh, 41 boxes) và `exports/before/pose.xml` (8 ảnh, 9 skeletons).
  - Tự động đối chiếu 5 ảnh OMS độc lập (`wb08, wb11, wb13, wb15, wb17`) và 3 ảnh Pose độc lập (`wb08, wb13, wb20`), đối chiếu chéo `person` OMS ↔ `skeleton` Pose trên cả 8 ảnh Pose.
  - Soi trực tiếp ảnh gốc để chốt bản cuối `exports/after/oms.xml` và `exports/after/pose.xml` (10/10 skeletons), hoàn thiện `qc/qc_form.csv`, `qc/review_log.csv` và quyết định bàn giao **Release**.
- **CP4 (Báo cáo & Nộp bài)**: Tổng hợp `TEAM.md`, `report/team/group_report.md`, chạy `strip-metadata`, `verify-submission`, commit, push và gắn tag `day22-submission`.

## Đóng góp và kiểm chéo

- **Kiểm chéo cho Phạm Võ Quang Hưng**: Phát hiện và sửa 2 cảnh báo `R_CHILD_REVIEW_FLAG` (chưa bật `can_review=true`) tại `d22_wb04.jpg` (`92258c17549c4aac-b2`) và `d22_wb05.jpg` (`34a27eb5dca8b327-b2`); xác nhận ca `R_SCOPE` (`UNCERTAIN_SCOPE`, chỉ 3/17 điểm visible do cabin quá tối) tại `d22_wb01.jpg` (`e8e680bd647e83b3-p1`).
- **Kiểm chéo cho Nguyễn Thị Ngọc và Bùi Quốc Bình**: Đối chiếu toàn bộ 5 ảnh OMS và 3 ảnh Pose độc lập; cập nhật bản Pose chính xác hơn về trạng thái `visible/occluded/outside` tại `d22_wb08.jpg` và `d22_wb20.jpg` theo bản của Bình.
- **Một ca điển hình đã giải quyết (`d22_wb13.jpg`)**:
  - Trên ảnh `d22_wb13.jpg`, bản OMS lần 1 của Bình (`ybr=548`, `IoU=0.660` so với Hưng) bị cắt mất phần đầu tối của trẻ sơ sinh trong nôi `S3`, đồng thời bản Pose lần 1 của Ngọc để `0` skeleton (bỏ sót trẻ).
  - Sau khi kiểm tra trực tiếp ảnh gốc, xác nhận đầu trẻ kéo xuống `y≈590` và thân/chân đủ scope Pose → chốt box OMS trẻ `S3` theo bản độc lập của Hưng (`162.9, 379.5, 340.1, 594.8`, `occluded=1`, `can_review=true`) và bổ sung skeleton `S3` của Hưng (`11v/6o/0x`) vào `exports/after/pose.xml`, nâng tổng số skeleton bản cuối từ 9 lên 10 (khớp 100% số người trên 8 ảnh Pose).

## Bằng chứng

- Manifest & môi trường: `qc/pack_manifest.jsonl`, `work/images.jsonl`, `reports/noisy/issues.csv`.
- Kết quả trước/sau review: `exports/before/oms.xml`, `exports/before/pose.xml`, `exports/after/oms.xml`, `exports/after/pose.xml`, `reports/before/issues.csv`, `reports/after/issues.csv` (`n_error=0`, `0 R_CHILD_REVIEW_FLAG`), `reports/compare/compare.json`.
- Hồ sơ QC & báo cáo: `qc/qc_form.csv`, `qc/review_log.csv`, `TEAM.md`, `report/team/group_report.md`.
