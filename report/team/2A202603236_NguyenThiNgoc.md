# Báo cáo cá nhân Day 22 OMS

- Họ tên: Nguyễn Thị Ngọc
- MSSV: 2A202603236
- Nhóm: Nhom4HI, K5-L2, ca chiều (`class-b`)
- Vai trò: Annotator 2 (ảnh trống đợt 2 và Pose đợt 2), hỗ trợ reviewer kiểm bằng chứng Pose

## Phần việc phụ trách

| Việc | Ảnh | Loại nhãn | Ghi chú |
|---|---|---|---|
| Calibration | `d22_c01`–`d22_c04` | OMS | Làm chung cả nhóm, ghi nháp lớp, ghế, belt, ghế trống |
| Gán lần 1, OMS Job 2 | `d22_wb06`–`d22_wb10` | OMS (`person`, `child_seat`, `item`) | Ảnh trống, vẽ mới |
| Gán lần 1, Pose Job 2 | `d22_wb08`, `d22_wb09`, `d22_wb13`, `d22_wb20` | Pose 17 điểm | Ảnh trống, vẽ mới |
| Gán độc lập lần 2 | `d22_wb17` | OMS | Làm trên task riêng, không mở bản của Bình trước khi cả hai export |
| Kiểm bằng chứng Pose | 8 ảnh Pose | Pose | Cùng Long rà `UNCERTAIN_SCOPE`, `outside`, `seat` khớp box |
| Báo cáo nhóm | `group_report.md` | — | Viết mục *Seat map và bộ dữ liệu* |
| Công cụ | `src/pose_evidence.py` | — | Script lập bảng bằng chứng Pose cho reviewer |

## Đóng góp và kiểm chéo

**Gán nhãn.** Với 5 ảnh OMS `wb06`–`wb10`, mình vẽ box ôm phần nhìn thấy. Ghế được gán theo chỗ hông đặt lên bệ ghế, và chỉ dùng S3, S4, S5. Ghế trẻ trống vẫn được vẽ `child_seat`. Belt chỉ ghi `fastened` khi thấy rõ dây chéo vai–hông. Box trẻ được bật `can_review=true`.

| Ảnh | Nhãn OMS | Ghi chú |
|---|---|---|
| `d22_wb06.jpg` | 1 `child_seat` S3 | Ghế trẻ trống |
| `d22_wb07.jpg` | 1 `child_seat` S3 | Ghế sơ sinh có phủ vải, đã kiểm không có trẻ bên trong |
| `d22_wb08.jpg` | 1 `child_seat` S3, 1 `person` S3 child, 1 `person` S5 adult | Trẻ ngồi ghế trẻ, `can_review=true` |
| `d22_wb09.jpg` | 1 `child_seat` S3, 1 `person` S5 adult | Ghế sơ sinh trống, người lớn cúi sát cửa phải |
| `d22_wb10.jpg` | 1 `item` S3, 1 `item` S5 | Ảnh rất tối, phải tăng sáng để thấy. Vật trắng/đỏ ở giữa phía dưới là bộ phận ghế xe nên không gán `item` |
| `d22_wb17.jpg` (độc lập) | 1 `child_seat` S3, 1 `person` S3 child, 1 `child_seat` S5 | Ghế trẻ S5 trống vẫn gán |

Belt của mọi người đều là `not_fastened`, vì dây xe treo ở trụ, không chéo qua vai–hông.

Pose: `wb08` có 2 skeleton (S3, S5), `wb09` có 1 (S5), `wb20` có 1 (S5), `wb13` không có skeleton. Sau khi sửa trên CVAT, cả 4 skeleton đều `IN_SCOPE` và không có điểm visible ở (0, 0).

Với 4 ảnh Pose, mỗi người đủ scope có một skeleton 17 điểm. ID chẵn là bên phải ảnh và ID lẻ là bên trái ảnh. Điểm ngoài khung được đánh `outside=1`, không để ở (0, 0) với trạng thái visible. Thuộc tính `seat` của skeleton trùng với box `person`.

**Kiểm chéo.**

- Ảnh `wb08`: Bình gán OMS độc lập lần 2, Bình gán Pose lần 2. Long chốt bản cuối.
- Ảnh `wb13`: Hưng gán Pose lần 2. Long chốt bản cuối.
- Ảnh `wb20`: Bình gán Pose lần 2. Long chốt bản cuối.
- Ảnh `wb17`: mình gán OMS độc lập lần 2 cho bản lần 1 của Bình. Kết quả đối chiếu: đồng thuận 100% về số box (3 boxes: `child_seat` S3, `person` child S3 `can_review=true`, `child_seat` S5), lớp, ghế, tuổi và belt (`IoU = 0.932–0.990`); chỉ lệch cờ `occluded` của `child_seat` S5 (Bình `0`, Ngọc `1`), Long đã chốt giữ `occluded=0` theo ảnh gốc.
- Pose: mình chạy `src/pose_evidence.py` trên `exports/before` và `exports/after`, rồi mở từng dòng có cờ trong CVAT cùng Long để xác nhận.

**Một ca đã giải quyết.** Ảnh `d22_wb13.jpg`, ghế S3: em bé nằm trong ghế sơ sinh quay lưng về camera. Chỉ thấy chân, tất và một bàn tay, còn đầu bị thành ghế che hoàn toàn. Không có mốc đầu (ID 1–5) nào visible hoặc occluded, nên em bé thuộc `OUT_OF_SCOPE` theo guideline. Vì vậy mình không vẽ skeleton, nhưng box `person` child của em bé ở task OMS vẫn phải giữ (phần của Bình). Lượt Pose độc lập của Hưng cho ra kết quả khác: Hưng coi đầu em bé nằm trong vùng tối dưới chăn, đánh mốc đầu `occluded` và vẽ 1 skeleton `IN_SCOPE` với 11 điểm `visible`. Đây là bất đồng về scope giữa hai lượt gán. Mình đã chuyển cho Long chốt và ghi vào `qc/review_log.csv`. Kết quả chốt: sau khi kiểm tra ảnh gốc thấy phần đầu tối của trẻ kéo xuống `y≈590`, Long chốt bổ sung skeleton `S3` của Hưng (`11v/6o/0x`, `IN_SCOPE`) vào `exports/after/pose.xml` và chốt box OMS trẻ `S3` theo bản Hưng (`IoU=0.660` so với Bình).

Ngoài ra, khi so với ghi chú của Hưng, mình thấy nhóm dùng cờ `occluded` chưa thống nhất. Mình bật `occluded=1` cho ghế trẻ và người lớn bị cắt ở đáy ảnh (theo bản chuẩn demo `D3_corrected.xml`). Hưng chỉ bật khi bị vật khác che, không bật khi bị cắt ở mép ảnh. Mình đã báo Long để thống nhất trước khi xuất `exports/after` (câu 7 phiếu QC).

**Công cụ hỗ trợ.** Bản nháp nhãn được tạo với sự hỗ trợ của AI (Claude Code): ước lượng tọa độ trên ảnh đã tăng sáng, xuất XML CVAT 1.1 và upload vào task. Mình đã mở từng ảnh trên CVAT để kiểm, chỉnh lại điểm Pose ở `wb08`, `wb09`, `wb20`, và xác nhận các ca chưa chắc ở `wb07`, `wb09`, `wb10` trước khi export.

## Bằng chứng

- Export lần 1: `exports/before/oms.xml` (ảnh `d22_wb06`–`d22_wb10`), `exports/before/pose.xml` (ảnh `d22_wb08`, `d22_wb09`, `d22_wb13`, `d22_wb20`).
- Bản cuối sau review: `exports/after/oms.xml`, `exports/after/pose.xml`.
- Bảng bằng chứng Pose, tạo lại được bằng lệnh sau:

  ```text
  python src/pose_evidence.py --oms exports/before/oms.xml --pose exports/before/pose.xml --manifest work/images.jsonl --out reports/pose_evidence_before.csv
  python src/pose_evidence.py --oms exports/after/oms.xml --pose exports/after/pose.xml --manifest work/images.jsonl --out reports/pose_evidence_after.csv
  ```

  Cờ trong script: `UNCERTAIN_SCOPE` / `OUT_OF_SCOPE` (scope), `VISIBLE_AT_0_0` (quên bật outside), `BAD_SEAT`, `NO_PERSON_BOX_SAME_SEAT`, `MULTI_PERSON_SAME_SEAT`, `CENTER_OUTSIDE_BOX` (skeleton lệch box cùng ghế) và `PERSON_WITHOUT_SKELETON` (person trên ảnh Pose chưa có skeleton, cần ghi lý do ngoài scope).
- Các dòng liên quan trong `qc/review_log.csv`: `d22_wb01.jpg` (`e8e680bd647e83b3-p1`, `UNCERTAIN_SCOPE`), `d22_wb08.jpg` (chốt Pose Bình), `d22_wb13.jpg` (`b3c031e8f6ed0651-b3`, bổ sung skeleton S3 của Hưng), `d22_wb17.jpg` (đối chiếu độc lập OMS với Bình), `d22_wb20.jpg` (chốt Pose Bình).
- Mục *Seat map và bộ dữ liệu* trong `report/team/group_report.md`.
