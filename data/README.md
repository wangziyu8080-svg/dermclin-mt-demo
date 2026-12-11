# Physician-reviewed annotation subset

Version: `reviewed-subset-100-v1-20261211`.

There are 100 task-specific question-answer records, 20 per task, drawn from the physician-reviewed test collection. They refer to 100 distinct source-image paths; no image files are included. The original reviewed text is unchanged. Review outcomes are retained for traceability, while the public total combines all reviewed-and-retained records.

## Source counts

| Source | Records |
|---|---:|
| Derm7pt | 5 |
| DermaCon-IN | 49 |
| PAD-UFES-20 | 10 |
| SkinCon/Fitzpatrick17k | 36 |

## Selection and integrity

`manifest.json` records source-file hashes, eligibility rules, the fixed seed, and the SHA-256 ranking used to select the first 20 eligible records per task. No model outcome was used to select cases. `SHA256SUMS` records the exact bytes of the five public JSON files; paths are relative to the repository root. Run `python3 scripts/validate_preview.py` from that root to check counts, record structure, hashes, and absence of images.

## Image-based use

Read the JSON annotations directly with Python or any JSON reader. To use the images, obtain them independently from the [source providers](../docs/SOURCES.md) and map each `image` relative reference to your local source collection. The placeholder `<image>` in prompts is not image content. No images are retrieved by the validation script.

This subset supports inspection of task definitions and reviewed annotations. It is not the full training or evaluation collection used in the paper. The remaining records are not distributed in this repository. See [LICENSE](LICENSE) for author-created annotation terms, and retain all applicable source terms.
