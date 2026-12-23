# Symbol Master Reconciler

Tickers can change without the financial instrument changing. If two vendor symbol masters disagree, reconciling by a validated ISIN is usually a better starting point than joining ticker text.

```bash
python symbol_master_reconciler.py example.json
```

The sample has `XNAS / ABC` in the left snapshot and `XNAS / ABC.NEW` in the right, both with ISIN `US0378331005`. The result retains both aliases and marks the ISIN as `both`.

### What the report tells you

- `both`, `left_only`, and `right_only` describe membership across the two snapshots.
- A venue-symbol associated with more than one ISIN is reported as `alias_conflict`, not resolved arbitrarily.
- Invalid ISIN structure or check digits are reported separately.

Pass two arrays called `left` and `right`; each row needs `venue`, `symbol` and `isin`. The [example JSON](example.json) demonstrates the input.

The ISIN check follows the structure described by [ISO 6166](https://www.iso.org/standard/78502.html). A valid check digit doesn't prove an identifier is assigned to an instrument. Historical ticker reuse and effective-dated aliases require authoritative reference data outside this tool.

Python 3.11+, standard library only. `audit(data)` is also available as a Python function. Use `-` to read JSON on stdin. Exit codes: 0 clean, 1 findings, 2 invalid input.

Run `python -m unittest discover -v` for the tests.

MIT license.
