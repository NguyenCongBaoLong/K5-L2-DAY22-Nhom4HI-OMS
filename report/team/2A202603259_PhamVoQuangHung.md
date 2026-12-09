# Báo cáo cá nhân Day 22 OMS

- Họ tên: Phạm Võ Quang Hưng
- MSSV: 2A202603259
- Nhóm: Nhom4HI, K5-L2, ca chiều (`class-b`)
- Vai trò: Annotator 1

## Phần việc phụ trách

- **Calibration** `d22_c01`–`d22_c04` cùng nhóm. Đã ghi nhận định từng ảnh (lớp, ghế, belt, ghế trống) trong [ghi chú làm việc](../../notes/Hung_ghi_chu.md#1-calibration-d22_c01d22_c04-không-nộp).
- **Gán lần 1, OMS Job 1**: vẽ mới `d22_wb01.jpg`–`d22_wb05.jpg` (5 ảnh trống, `prelabel=none`).
- **Gán lần 1, Pose Job 1**: skeleton 17 điểm trên `d22_wb01`, `d22_wb03`, `d22_wb04`, `d22_wb05`.
- **Gán độc lập lần 2** (task riêng, chưa xem bản của Bình/Ngọc): OMS `d22_wb11`, `d22_wb13`, `d22_wb15`; Pose `d22_wb13`.
- **Ghi chú ca khó** `wb01`–`wb05` gửi Long đưa vào [báo cáo nhóm](group_report.md).

## Đóng góp và kiểm chéo

- Gán OMS Job 1: 8 box (6 `person`, 2 `child_seat`). Hai trẻ ở `wb04`, `wb05` gán đúng `age=child` nhưng **lần 1 quên bật `can_review`**. Checker báo `R_CHILD_REVIEW_FLAG`; lỗi này được sửa (bật `can_review=true`) ở bản after.
- Pose Job 1: 5 skeleton (`wb03` có 2 người). 4 skeleton `IN_SCOPE` (`wb03` ×2, `wb04`, `wb05`). 1 skeleton `UNCERTAIN_SCOPE` ở `wb01`: ảnh quá tối, chỉ 3 điểm `visible`.
- Gán độc lập lần 2 OMS: 8 box. Trẻ ở `wb13` (S3, chỉ thấy chân) và `wb15` (S5, ngồi ghế trẻ) đều `age=child`, `can_review=true`. Có kèm `child_seat` cùng ghế.
- Gán độc lập lần 2 Pose `wb13`: 1 skeleton cho trẻ sơ sinh S3. Trẻ nằm ngửa, chân hướng lưng ghế; đầu nằm trong vùng tối dưới chăn nên mốc đầu (ID 1–5) để `occluded`. Có 11 điểm `visible`, đạt `IN_SCOPE`. Khi kiểm lại, phát hiện lần đầu đánh số trái/phải theo giải phẫu của trẻ, nên đã đổi cả 8 cặp ID cho đúng quy ước "ID chẵn = phải ảnh".
- Kiểm chéo: là người gán lần 2 cho 3 ảnh OMS mà Bình gán lần 1 từ prelabel (`wb11`, `wb13`, `wb15`) và ảnh pose `wb13` mà Ngọc gán lần 1. Long đối chiếu hai bản.
- **Một ca đã giải quyết**: `wb02`, mảng sáng có họa tiết ở đáy ảnh dễ bị nhầm là đồ vật. Đối chiếu với `d22_c02` (cùng góc camera) thấy đó là lưng ghế trước, bộ phận cố định của xe. Guideline cấm vẽ `item` cho phần cố định của xe nên không vẽ.
- Ca đưa sang review: `wb03`, cậu bé đội mũ ở S3 trông trẻ nhưng không ngồi ghế trẻ. Gán `adult` vì guideline không cho đoán tuổi theo kích thước, rồi ghi vào review để reviewer quyết.

## Bằng chứng

Mã annotation lấy từ `normalize` trên export của Hưng. Sau khi Long gộp bài, mã có thể đổi; khi đó đối chiếu lại với `reports/before/issues.csv`.

| Ảnh | Nội dung | Annotation id |
|---|---|---|
| `d22_wb01.jpg` | person S3 adult, belt `unknown` (ảnh tối) | `e8e680bd647e83b3-b1` |
| `d22_wb01.jpg` (pose) | skeleton S3, 3 điểm `visible` → `R_SCOPE` (`UNCERTAIN_SCOPE`) | `e8e680bd647e83b3-p1` |
| `d22_wb02.jpg` | person S5 adult, belt `not_fastened`; không vẽ item cho ghế trước | `ec4606aa0b22007a-b1` |
| `d22_wb03.jpg` | 2 person adult S5/S3; ca review tuổi ở S3 | `736df97a23bc2eb4-b1`, `-b2` |
| `d22_wb04.jpg` | child_seat S3 + person S3 child. Lần 1 `can_review=false` → `R_CHILD_REVIEW_FLAG`, sửa ở bản after | `92258c17549c4aac-b1`, `-b2` |
| `d22_wb05.jpg` | child_seat S3 + person S3 child (sơ sinh). Lần 1 `can_review=false` → `R_CHILD_REVIEW_FLAG`, sửa ở bản after | `34a27eb5dca8b327-b1`, `-b2` |
| `d22_wb13.jpg` (OMS độc lập) | person S3 child `can_review=true` (chỉ thấy chân), child_seat S3, item S5 (thùng carton) | `b3c031e8f6ed0651-b1`, `-b3`, `-b2` |
| `d22_wb15.jpg` (OMS độc lập) | person S5 child `can_review=true`, child_seat S5, person S3 adult | `1d68e48fb28ae4c4-b1`, `-b2`, `-b3` |
| `d22_wb13.jpg` (pose độc lập) | skeleton trẻ sơ sinh S3, mốc đầu `occluded`, 11 điểm `visible` → `IN_SCOPE`; đã sửa đảo ID trái/phải | `b3c031e8f6ed0651-p1` |

- Export liên quan: `exports/before/oms.xml`, `exports/before/pose.xml`. Bản gán độc lập gửi riêng cho Long để đối chiếu.
- Kết quả checker trên phần của Hưng: 0 ERROR. REVIEW gồm `R_CHILD_REVIEW_FLAG` ở `wb04`, `wb05`, `R_SCOPE` ở `wb01` và `R_PENDING` ở `wb13`, `wb15` (cờ `can_review` của trẻ đã bật đúng).
- Review log: `qc/review_log.csv`, các dòng của `wb03`, `wb11`, `wb13`, `wb15`.

## Sử dụng AI

Dùng Claude Code để đọc tài liệu đề, cài môi trường, tạo task CVAT, tăng sáng ảnh tối để quan sát.
