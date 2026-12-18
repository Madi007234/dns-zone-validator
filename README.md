# DNS Zone Validator

Offline DNS inventory linting with record consistency and dependency checks.

**Python 3.10+ · No runtime dependencies · Offline-first · JSON / CSV / Markdown / HTML**

## Why use it?

Validate A/AAAA addresses, TTL ranges, duplicate records, CNAME conflicts and cycles, and internal MX targets. Review a zone export before deployments.

## Quick start

```bash
git clone https://github.com/Madi007234/dns-zone-validator.git
cd dns-zone-validator
python app.py examples/sample.json
python app.py examples/sample.json --format html --output report.html
```

Open `report.html` in any browser. The report includes summary metrics and a searchable table; it requires no server or JavaScript libraries.

## Example input

```json
{
  "zone": "example.test",
  "records": [
    {
      "name": "example.test",
      "type": "MX",
      "value": "10 mail.example.test",
      "ttl": 3600
    },
    {
      "name": "mail.example.test",
      "type": "A",
      "value": "192.0.2.10",
      "ttl": 3600
    },
    {
      "name": "www.example.test",
      "type": "CNAME",
      "value": "example.test",
      "ttl": 300
    }
  ]
}
```

## CLI reference

| Option | Purpose |
| --- | --- |
| `FILE` | JSON input with the structure shown above |
| `--format json\|csv\|markdown\|html` | Select format (default JSON) |
| `--output PATH` | Write locally instead of printing |
| `--strict` | Exit 2 when actionable findings exist; invalid input exits 1 |

## Architecture

```mermaid
flowchart LR
    A[JSON input] --> B[Domain validation]
    B --> C[Analysis engine]
    C --> D[Structured result]
    D --> E[JSON / CSV / Markdown / HTML]
```

`app.py` handles arguments, `dns_zone_validator/engine.py` owns domain rules, `reporting.py` renders results, and `tests/` exercises correctness and failure cases.

## Example report

[Open the generated demonstration report](examples/demo.html) (download and open locally). All example data is synthetic.

## Development

```bash
python -m unittest discover -s tests -v
```

## Assumptions and limitations

This lints JSON inventories and does not perform DNS queries, parse BIND zone syntax or validate DNSSEC signatures.

## Contributing

Open an issue describing a reproducible example, expected result, and actual result. Add a test for domain changes; never include credentials or private data.

## Project status

Version 0.2.0 is an educational, AI-assisted portfolio prototype. It is not a certified or production-grade product. Test on representative inputs before use.
