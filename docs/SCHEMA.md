# Record schema

## Reviewed subset

Each task file in `data/reviewed_test_subset/` contains a JSON list of 20 records.

| Field | Meaning |
|---|---|
| `id` | Stable subset identifier derived from the task and canonical original record hash |
| `record_type` | `physician_reviewed_test_subset` |
| `task` | `descriptors`, `diagnosis`, `differential`, `management`, or `consultation` |
| `split` | `test` |
| `source` | Source dataset; SkinCon examples also identify the underlying Fitzpatrick17k source |
| `image` | Original relative image reference; the referenced image is not included |
| `conversations` | Original reviewed human question and gpt/reference answer; `<image>` is an input placeholder |
| `review.status` | `approved` or `revised`; both indicate physician-reviewed retained records |
| `mcq_meta` | Original differential-diagnosis candidate metadata, when present |
| `provenance` | Release version and SHA-256 of the canonical original record |

The role name `gpt` follows the conversation-file convention and does not mean that the retained answer is an unreviewed model output. The `consultation` public task corresponds to the original file key `patient_concern`; original prompt wording and task tags are preserved.

For differential diagnosis, `correct_letter` and `correct_text` identify the selected candidate, while `coarse_label` represents the broader mapped category. The conversation answer and the fine-grained candidate can therefore use different levels of specificity. These original fields are retained without relabeling.

To reconstruct the original record for hash verification, retain `image`, `conversations`, `review`, and `mcq_meta` (if present), serialize as UTF-8 JSON with sorted keys and separators `(',', ':')`, then calculate SHA-256.

## Synthetic examples

`examples/schema_examples.json` contains five invented examples marked `example_type: synthetic_schema_only`, with `image: <image-withheld>`. They demonstrate field structure and are not reviewed cases or part of the released subset statistics.
