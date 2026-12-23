# symbol-master-reconciler

Compare symbol master snapshots by validated ISIN and identify venue-symbol conflicts.

## Why use it

Use one left and one right list of venue, symbol, ISIN records. ISIN is checked for its 12-character structure and check digit; format validity is not proof of assignment. Alias joins are based on ISIN, with source records retained. A venue-symbol key associated with multiple ISINs is flagged rather than silently resolved. See ISO 6166 overview https://www.iso.org/standard/78502.html. Ticker history and corporate actions need independently verified effective dates.

## Run

Python 3.11+; no dependencies or network access. Clone this repository, then run:

```bash
python symbol_master_reconciler.py example.json
python -m unittest discover -v
```

Input is a JSON object with the fields in `example.json`. Use `-` for stdin.
Results are JSON; decimal monetary results are emitted as exact decimal strings.
Exit status: 0 no findings, 1 audit findings (inspect the `issues` array), 2 invalid input.
Import `audit(data)` for the same functionality as the CLI.

Synthetic input only; use authorized sources and verify conventions against the vendor or issuer.
This tool does not supply market data, make trades, or provide investment advice. No warranty.

## License
MIT.
