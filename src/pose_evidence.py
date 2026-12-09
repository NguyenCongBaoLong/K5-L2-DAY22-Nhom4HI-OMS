"""Bảng bằng chứng Pose cho reviewer (phần việc của Ngọc, CP3).

Đọc một cặp export CVAT for images 1.1 (oms.xml + pose.xml) và ghi một CSV,
mỗi dòng là một skeleton hoặc một box person chưa có skeleton trên ảnh pose:

- số điểm visible / occluded / outside, có mốc đầu (ID 1-5) hay không, scope;
- điểm visible nằm ở (0, 0) — dấu hiệu quên bật outside;
- seat của skeleton có hợp lệ trên seat map và có box person cùng ghế không;
- tâm các điểm có tọa độ có nằm trong box person cùng ghế không.

Chạy từ gốc repo:

    python src/pose_evidence.py --oms exports/after/oms.xml --pose exports/after/pose.xml \
        --manifest work/images.jsonl --out reports/pose_evidence_after.csv

Script chỉ đọc XML, không sửa nhãn. Mọi dòng có cột `flags` khác rỗng cần mở ảnh
trong CVAT để xác nhận rồi ghi vào qc/review_log.csv.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from oms_lab.normalize import load_manifest_by_name, normalize_xml  # noqa: E402
from oms_lab.qc import pose_scope  # noqa: E402
from oms_lab.schema import HEAD_IDS  # noqa: E402

COLUMNS = [
    "file_name", "pose_uid", "seat", "visible", "occluded", "outside",
    "head_evidence", "scope", "zero_visible_ids", "seat_valid",
    "person_box_uid", "center_in_box", "flags",
]


def _inside(x: float, y: float, bbox: list[float]) -> bool:
    x1, y1, x2, y2 = bbox
    return x1 <= x <= x2 and y1 <= y <= y2


def build_rows(oms_xml: Path, pose_xml: Path, manifest: dict, seat_map: dict) -> list[dict]:
    oms = normalize_xml(oms_xml, manifest)
    pose = normalize_xml(pose_xml, manifest)
    names = {row["image_uid"]: row["file_name"] for row in oms["images"] + pose["images"]}
    pose_images = {row["image_uid"] for row in pose["images"]}
    persons: dict[tuple[str, str], list[dict]] = {}
    for box in oms["boxes"]:
        if box["label"] == "person":
            persons.setdefault((box["image_uid"], box["seat"]), []).append(box)

    rows, covered = [], set()
    for sk in pose["poses"]:
        pts = sk["points"]
        states = [pt["state"] for pt in pts]
        by_id = {pt["id"]: pt for pt in pts}
        head = any((by_id.get(i) or {}).get("state") in {"visible", "occluded"} for i in HEAD_IDS)
        zero = [pt["id"] for pt in pts if pt["state"] == "visible"
                and float(pt.get("x") or 0) == 0 and float(pt.get("y") or 0) == 0]
        seat = sk["seat"]
        seat_ok = seat_map["seats"].get(seat) == "observable"
        boxes = persons.get((sk["image_uid"], seat), [])
        box = boxes[0] if boxes else None
        coords = [(float(pt["x"]), float(pt["y"])) for pt in pts if pt.get("x") is not None]
        center_ok = ""
        if box and coords:
            cx = sum(x for x, _ in coords) / len(coords)
            cy = sum(y for _, y in coords) / len(coords)
            center_ok = "yes" if _inside(cx, cy, box["bbox"]) else "no"
        scope = pose_scope(pts)
        flags = []
        if len(pts) != 17:
            flags.append("NOT_17_POINTS")
        if scope != "IN_SCOPE":
            flags.append(scope)
        if zero:
            flags.append("VISIBLE_AT_0_0")
        if not seat_ok:
            flags.append("BAD_SEAT")
        if not box:
            flags.append("NO_PERSON_BOX_SAME_SEAT")
        elif len(boxes) > 1:
            flags.append("MULTI_PERSON_SAME_SEAT")
        if center_ok == "no":
            flags.append("CENTER_OUTSIDE_BOX")
        covered.add((sk["image_uid"], seat))
        rows.append({
            "file_name": names.get(sk["image_uid"], sk["image_uid"]),
            "pose_uid": sk["annotation_uid"], "seat": seat,
            "visible": states.count("visible"), "occluded": states.count("occluded"),
            "outside": states.count("outside"), "head_evidence": "yes" if head else "no",
            "scope": scope, "zero_visible_ids": " ".join(map(str, zero)),
            "seat_valid": "yes" if seat_ok else "no",
            "person_box_uid": box["annotation_uid"] if box else "",
            "center_in_box": center_ok, "flags": ";".join(flags),
        })

    # Person box trên ảnh pose mà không có skeleton: cần ghi lý do (ngoài scope) làm bằng chứng.
    for (image_uid, seat), boxes in sorted(persons.items(), key=lambda kv: (names.get(kv[0][0], ""), str(kv[0][1]))):
        if image_uid in pose_images and (image_uid, seat) not in covered:
            for box in boxes:
                rows.append({
                    "file_name": names.get(image_uid, image_uid), "pose_uid": "", "seat": seat,
                    "visible": "", "occluded": "", "outside": "", "head_evidence": "",
                    "scope": "", "zero_visible_ids": "", "seat_valid": "",
                    "person_box_uid": box["annotation_uid"], "center_in_box": "",
                    "flags": "PERSON_WITHOUT_SKELETON",
                })
    rows.sort(key=lambda r: (r["file_name"], str(r["seat"]), r["pose_uid"]))
    return rows


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--oms", type=Path, required=True)
    ap.add_argument("--pose", type=Path, required=True)
    ap.add_argument("--manifest", type=Path, default=Path("work/images.jsonl"))
    ap.add_argument("--seat-map", type=Path, default=Path("config/seat_maps/zoe_rear.json"))
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)

    manifest = load_manifest_by_name(args.manifest) if args.manifest.exists() else {}
    seat_map = json.loads(args.seat_map.read_text(encoding="utf-8"))
    rows = build_rows(args.oms, args.pose, manifest, seat_map)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    flagged = [r for r in rows if r["flags"]]
    print(f"{len(rows)} rows, {len(flagged)} need review -> {args.out}")
    for r in flagged:
        print(f"  {r['file_name']} seat={r['seat']} {r['pose_uid'] or r['person_box_uid']}: {r['flags']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
