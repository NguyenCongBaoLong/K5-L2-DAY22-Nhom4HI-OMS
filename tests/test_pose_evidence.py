import json
from pathlib import Path

from src.pose_evidence import build_rows

SEAT_MAP = {
    "seats": {
        "S1": "not_present",
        "S2": "not_present",
        "S3": "observable",
        "S4": "observable",
        "S5": "observable",
    }
}

MANIFEST = {
    "d22_wb01.jpg": {
        "image_uid": "img_wb01",
        "file_name": "d22_wb01.jpg",
        "width": 960,
        "height": 640,
        "pose_required": True,
    }
}


def _points_xml(n_visible: int, zero_visible: bool = False) -> str:
    lines = []
    for i in range(1, 18):
        if i == 1 and zero_visible:
            lines.append('<points label="1" outside="0" occluded="0" points="0.0,0.0"/>')
        elif i <= n_visible:
            lines.append(f'<points label="{i}" outside="0" occluded="0" points="200.0,{150 + i * 10}.0"/>')
        else:
            lines.append(f'<points label="{i}" outside="1" occluded="0" points="0.0,0.0"/>')
    return "\n".join(lines)


def test_pose_evidence_flags_uncertain_scope_and_missing_skeleton(tmp_path: Path):
    oms_xml = tmp_path / "oms.xml"
    pose_xml = tmp_path / "pose.xml"
    oms_xml.write_text(
        """<?xml version="1.0" encoding="utf-8"?>
<annotations>
  <version>1.1</version>
  <image id="0" name="d22_wb01.jpg" width="960" height="640">
    <box label="person" occluded="0" xtl="100" ytl="100" xbr="400" ybr="600">
      <attribute name="seat">S3</attribute>
      <attribute name="age">adult</attribute>
      <attribute name="belt">unknown</attribute>
      <attribute name="can_review">false</attribute>
    </box>
    <box label="person" occluded="0" xtl="500" ytl="100" xbr="800" ybr="600">
      <attribute name="seat">S5</attribute>
      <attribute name="age">child</attribute>
      <attribute name="belt">not_fastened</attribute>
      <attribute name="can_review">true</attribute>
    </box>
  </image>
</annotations>""",
        encoding="utf-8",
    )
    pose_xml.write_text(
        f"""<?xml version="1.0" encoding="utf-8"?>
<annotations>
  <version>1.1</version>
  <image id="0" name="d22_wb01.jpg" width="960" height="640">
    <skeleton label="person">
      <attribute name="seat">S3</attribute>
      {_points_xml(n_visible=3)}
    </skeleton>
  </image>
</annotations>""",
        encoding="utf-8",
    )

    rows = build_rows(oms_xml, pose_xml, MANIFEST, SEAT_MAP)
    assert len(rows) == 2
    by_seat = {r["seat"]: r for r in rows}
    assert "UNCERTAIN_SCOPE" in by_seat["S3"]["flags"]
    assert by_seat["S3"]["center_in_box"] == "yes"
    assert by_seat["S5"]["flags"] == "PERSON_WITHOUT_SKELETON"


def test_pose_evidence_flags_visible_at_origin(tmp_path: Path):
    oms_xml = tmp_path / "oms.xml"
    pose_xml = tmp_path / "pose.xml"
    oms_xml.write_text(
        """<?xml version="1.0" encoding="utf-8"?>
<annotations>
  <version>1.1</version>
  <image id="0" name="d22_wb01.jpg" width="960" height="640">
    <box label="person" occluded="0" xtl="100" ytl="100" xbr="400" ybr="600">
      <attribute name="seat">S3</attribute>
      <attribute name="age">adult</attribute>
      <attribute name="belt">unknown</attribute>
      <attribute name="can_review">false</attribute>
    </box>
  </image>
</annotations>""",
        encoding="utf-8",
    )
    pose_xml.write_text(
        f"""<?xml version="1.0" encoding="utf-8"?>
<annotations>
  <version>1.1</version>
  <image id="0" name="d22_wb01.jpg" width="960" height="640">
    <skeleton label="person">
      <attribute name="seat">S3</attribute>
      {_points_xml(n_visible=10, zero_visible=True)}
    </skeleton>
  </image>
</annotations>""",
        encoding="utf-8",
    )

    rows = build_rows(oms_xml, pose_xml, MANIFEST, SEAT_MAP)
    assert len(rows) == 1
    assert "VISIBLE_AT_0_0" in rows[0]["flags"]
    assert rows[0]["zero_visible_ids"] == "1"
