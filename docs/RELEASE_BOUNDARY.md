# Release boundary

## Included

- 100 genuine physician-reviewed annotations from the test split, 20 per task.
- Reviewed questions and answers, source-relative image references, review outcome (`approved` or `revised`), and differential candidate metadata where present.
- Release manifest, deterministic selection description, record identifiers, and SHA-256 checksums.
- Existing five synthetic examples, schema documentation, and annotation-interface demonstration.

## Not included

- Any original image, cropped image, thumbnail, or embedded image payload.
- The full 25,118-record training set or full 6,386-record test set.
- DDI-derived examples, complete taxonomy mappings, model weights, complete experimental predictions, or private review databases.
- Reviewer identities, credentials, or internal review histories.

The full curated total of 31,504 records is a manuscript statistic, not this repository's public download size. The five synthetic examples are separate from the 100 reviewed records. Source references enable authorized users to associate annotations with separately acquired source images; they do not provide image access or change source licensing terms.
