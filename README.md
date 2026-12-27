# Smart Merge Resolver: Fuzzy Key Matching For Pandas Merges

A command line sketch that isolates orphan join keys from two CSV or JSON files, asks a language model to pair name variants such as Apple Inc and Apple into a JSON mapping, rewrites the left keys, and finishes with an inner pandas merge.

Write-up with honest limits: https://muhammadrauf.com/smart-merge-resolver-fuzzy-matching-pandas/

## Honest scope

- The skeleton is real: only orphan keys go to the model, exact matches stay deterministic, mapping written as auditable JSON, small two module pipeline.
- Human review never pauses execution. The mapping is written and applied in the same run, verified with Target merging into Target Media, the exact false pair the plan warns about. No propose only flag, confirmation prompt, or approved pair record.
- Without an API key, substring containment is the matcher, unlabelled. Verified: Target pairs with Target Media, Apple pairs with Pineapple Co, ambiguous matches keep the last candidate, empty string matches everything, many to one collapse is silent. No score, threshold, legal suffix handling, or ambiguity detection.
- The model mapping is trusted completely. All orphans ride in one uncapped call, no chunking, candidate retrieval, confidence, reason, or leave unmatched rule. Mapping keys and values are never validated against the actual orphan lists, verified with an invented target vanishing silently. Customer and vendor names leave the machine with no privacy notice.
- An existing mapping file is reused with no freshness, coverage, or provenance check, verified with a new company dropped by a stale mapping. A corrupt mapping silently becomes an empty mapping and still succeeds, verified. A non object mapping crashes, verified. The fixed default filename is shared across jobs in one folder.
- The inner merge drops unmatched rows on both sides with no count or list. Duplicate keys multiply rows silently, verified. The original left key spelling is overwritten. Float and integer keys crash the merge, verified. Missing keys vanish unreported.
- Test import style is broken as committed, verified: tests import the merge module as top level while it uses a relative import. No tests for false pairs, stale mappings, duplicates, or the review gate.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Merge-Resolver.git
cd Smart-Merge-Resolver
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.merge_ai left.csv right.csv --left-on Company --right-on Name
```

## Usage

Use it to draft a mapping for human inspection, never as an unattended revenue merge. Read every proposed pair before trusting output rows, check unmatched keys separately, and watch duplicate keys on both sides.

## Testing

Syntax checks passed on all three Python files on 28 December 2026. The fallback matcher, orphan isolation and merge execution were executed directly with pandas against false positive names, duplicate keys, missing values, numeric keys, stale and corrupt mapping files, and invented mapping entries. The existing pytest suite was not run because pytest, the model library and dotenv are not installed in this check, and its import path was verified against the code. No live model was called.

## Build order

1. Propose only first run, merge only after approval.
2. Validate mapping keys, values and one to one pairs.
3. Add confidence and leave uncertain names unmatched.
4. Label fallback mode, replace substring with scored matching.
5. Fingerprint mapping files, fail loudly on corrupt JSON.
6. Report rows in, rows out and unmatched keys.
7. Warn on duplicate keys before they multiply rows.
8. Keep original left key beside the resolved key.
9. Chunk orphans with candidate retrieval and a cost cap.
10. Fix test imports, cover false pairs and stale files.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep failure behaviour explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
