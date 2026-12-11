#!/usr/bin/env python3
import json
import hashlib
from collections import Counter
from pathlib import PurePosixPath
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "examples" / "schema_examples.json"
VALID_TASKS = {
    "descriptors",
    "diagnosis",
    "differential",
    "management",
    "consultation",
}
FORBIDDEN_SUFFIXES = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tif", ".tiff",
    ".dcm", ".nii", ".nii.gz", ".zip", ".tar", ".gz", ".7z",
    ".sqlite", ".sqlite3", ".db", ".log", ".pid",
}
FORBIDDEN_KEYS = {
    "source", "source_id", "source_index", "original_image_id", "original_url",
    "relative_image_path", "patient_id", "case_id",
}


def fail(message: str) -> None:
    raise ValueError(message)


def walk(value, where="root") -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            if key.lower() in FORBIDDEN_KEYS:
                fail(f"forbidden reconstructable field at {where}.{key}")
            walk(child, f"{where}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            walk(child, f"{where}[{index}]")
    elif isinstance(value, str):
        lowered = value.lower()
        if "http://" in lowered or "https://" in lowered:
            fail(f"URL found in public example at {where}")


def main() -> int:
    files = [path for path in ROOT.rglob("*") if path.is_file() and ".git" not in path.parts]
    for path in files:
        name = path.name.lower()
        suffix = ".nii.gz" if name.endswith(".nii.gz") else path.suffix.lower()
        if suffix in FORBIDDEN_SUFFIXES:
            fail(f"forbidden image/archive file: {path.relative_to(ROOT)}")

    records = json.loads(DATA.read_text(encoding="utf-8"))
    if not isinstance(records, list) or len(records) != 5:
        fail("preview must contain exactly five synthetic examples")
    if {record.get("task") for record in records} != VALID_TASKS:
        fail("preview must contain exactly one example for each task")

    for index, record in enumerate(records):
        if record.get("example_type") != "synthetic_schema_only":
            fail(f"record {index} is not explicitly synthetic")
        if record.get("image") != "<image-withheld>":
            fail(f"record {index} exposes an image reference")
        conversations = record.get("conversations")
        if not isinstance(conversations, list) or len(conversations) != 2:
            fail(f"record {index} must contain two turns")
        if conversations[0].get("from") != "human" or conversations[1].get("from") != "gpt":
            fail(f"record {index} has invalid roles")
        if "<image>" not in conversations[0].get("value", ""):
            fail(f"record {index} prompt lacks the image token")
        walk(record, f"record[{index}]")

    manifest = json.loads((ROOT / "data/manifest.json").read_text())
    all_records = []
    for task in sorted(VALID_TASKS):
        relative = f"data/reviewed_test_subset/{task}.json"
        raw = (ROOT / relative).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == manifest["files"][relative]["sha256"]
        rows = json.loads(raw)
        assert len(rows) == 20
        assert Counter(r["source"] for r in rows) == manifest["tasks"][task]["source_counts"]
        assert Counter(r["review"]["status"] for r in rows) == manifest["tasks"][task]["review_status_counts"]
        for row in rows:
            assert set(row) <= {"id", "record_type", "task", "split", "source", "image", "conversations", "review", "provenance", "mcq_meta"}
            assert row["task"] == task and row["split"] == "test"
            assert row["record_type"] == "physician_reviewed_test_subset"
            assert row["review"] in ({"status": "approved"}, {"status": "revised"})
            assert "ddi" not in row["image"].lower()
            assert not PurePosixPath(row["image"]).is_absolute() and ".." not in PurePosixPath(row["image"]).parts
            assert [turn["from"] for turn in row["conversations"]] == ["human", "gpt"]
            assert row["provenance"]["release_version"] == manifest["version"]
            original = {k: row[k] for k in ("image", "conversations", "review", "mcq_meta") if k in row}
            canonical = json.dumps(original, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
            assert hashlib.sha256(canonical).hexdigest() == row["provenance"]["original_record_sha256"]
        all_records.extend(rows)
    assert len(all_records) == manifest["public_record_count"] == 100
    assert len({r["id"] for r in all_records}) == 100
    assert len({r["image"] for r in all_records}) == manifest["distinct_image_references"]
    for line in (ROOT / "data/SHA256SUMS").read_text().splitlines():
        digest, relative = line.split(maxsplit=1)
        assert hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() == digest
    print("Validation passed: 100 reviewed test records, 20 per task; original-record and file hashes match.")
    print("Five separate synthetic examples preserved; no image/archive/database files included.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

