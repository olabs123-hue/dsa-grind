# DSA Grind — Python Algorithm Practice

Personal data structures and algorithms practice repository. Python solutions are synchronized via LinkCode.

## Synced solutions versus independent practice

The `python/` directory contains files synchronized by LinkCode; synchronization
alone does **not** demonstrate independent problem solving or an accepted
online-judge submission. The repository previously counted 27 files on
25 November 2026, which is a historical snapshot, not the current count.

A migration helper identifies files **first added on or after 30 November 2026**
that explicitly contain the `Synced by: LinkCode` marker. It prints a dry run
by default; applying it moves only those files into `reference/`.
Older or modified files require separate manual review before they can be
described as independently solved.

```bash
python scripts/separate_synced_references.py
python scripts/separate_synced_references.py --apply
git diff --cached --stat
git commit -m "Separate recently synced reference solutions"
git push
```

After migration, `reference/` denotes synced study material, **not** proof
of who authored or solved it. Only claim independent solutions when you can
substantiate them through your own work and submission records.

## Public repository evidence (verified 25 November 2026)

- **27 Python solution files** counted in the public repository's `main` branch under `python/` on 25 November 2026 (GitHub recursive repository tree; 27 tracked `.py` files, none truncated).
- Topics represented include arrays, hashing, two pointers, sliding window, trees, graphs, dynamic programming, sorting and string processing.
- Files are source-code practice evidence. **27 files does not independently prove 27 accepted online-judge submissions.**
- **No LeetCode/Codeforces contest rating is claimed here.** Add a verified public contest profile and rating only once available.

## Reproducible local file count

Run `python scripts/count_solutions.py` from the repository root to count
tracked Python practice files in `python/`. The script prints JSON and
explicitly reports the online-judge accepted count and contest rating as
**unverified**; it does not authenticate against LeetCode or Codeforces.

Repository visibility was verified as **public** on 25 November 2026. Readers can inspect the solution sources, but online-judge acceptance still requires separate submission records.

## Solution index

Browse the [Python practice folder](python/) for individual implementations, or run applicable solutions/tests locally. Automated acceptance verification has **not** been established for all files.

Only state “27 problems solved/accepted” if the online judge submission records confirm that count.

## Maintenance

When new solutions are pushed, update the verified count and optionally add a per-problem entry with its problem link, submission status and test coverage.
