# DermClin-MT: public annotation subset

This repository provides **100 physician-reviewed test annotations**, with **20 records for each of five tasks**. Release version: `reviewed-subset-100-v1-20261211` (11 December 2026).

**No original images are distributed here.** The public subset is a small part of the curated DermClin-MT dataset described in the accompanying manuscript, not the full dataset or the complete experiment inputs.

## Public scope

| Task | File | Public records |
|---|---|---:|
| Lesion description | `data/reviewed_test_subset/descriptors.json` | 20 |
| Disease diagnosis | `data/reviewed_test_subset/diagnosis.json` | 20 |
| Differential diagnosis | `data/reviewed_test_subset/differential.json` | 20 |
| Management advice | `data/reviewed_test_subset/management.json` | 20 |
| Patient consultation | `data/reviewed_test_subset/consultation.json` | 20 |
| **Total** | | **100** |

The full curated dataset reported in the paper contains **25,118 training records and 6,386 test records (31,504 in total)**. These totals are not the number of records downloadable here. The original construction pool contained 34,440 records. This release contains no training annotations and does not enable reproduction of all full-dataset results.

Each public record preserves its reviewed question, answer, relative source-image reference, and review status. Differential-diagnosis records also preserve candidate metadata. Both unchanged and revised records have been reviewed by physicians. Reviewer identities and internal audit logs are not included. DDI-derived records are excluded from this subset.

Records were selected deterministically within each task using a fixed SHA-256 ranking, independently of model predictions or scores. The seed, eligibility rules, source distributions, and file checksums are in [data/manifest.json](data/manifest.json). Selection is task-balanced, not source-stratified or representative of the full dataset's disease distribution.

## Read and validate

Download or clone the repository, then run with Python 3 (standard library only):

```sh
python3 scripts/validate_preview.py
```

```python
import json
from pathlib import Path
records = json.loads(Path('data/reviewed_test_subset/diagnosis.json').read_text(encoding='utf-8'))
record = records[0]
print(record['conversations'][0]['value'])  # reviewed prompt
print(record['conversations'][1]['value'])  # reviewed answer
print(record['image'])                     # source reference, not an included file
```

The original Chinese text is preserved. Annotation reading requires no images. For image-based research, obtain the relevant images from their original providers under the applicable terms and resolve the relative references against your own local source collection; see [data/README.md](data/README.md) and [source information](docs/SOURCES.md). This repository does not bypass provider access conditions.

## Other contents

- [Schema and fields](docs/SCHEMA.md)
- [Release boundary](docs/RELEASE_BOUNDARY.md)
- [Five synthetic schema examples](examples/schema_examples.json): illustrative records, **not part of the 100 reviewed annotations**.
- [Annotation interface demonstration](annotation_tool/README.md): a separate demonstration, not a complete archived review database.

The subset comes from the test split. Keep it separate from training data when comparing methods on the corresponding test collection. Subset results must be identified as such and must not be presented as full-benchmark results.

## Licenses and attribution

Author-created content in `data/reviewed_test_subset/*.json` is covered by the [DermClin-MT Research-Only Non-Commercial License](data/LICENSE). Existing software, documentation, and synthetic schema examples retain [Apache-2.0](LICENSE). Third-party annotations and source images retain their original terms; neither license grants rights to third-party material. No DOI has been assigned to this subset. When reporting use, cite the accompanying DermClin-MT manuscript, the repository URL, the release version, and the commit used. Research use only; annotations are not clinical advice.
