# DNS Zone Validator

[Инструкция на русском](docs/README.ru.md)

Check a local DNS inventory for invalid addresses, duplicate records, alias conflicts, and missing internal MX targets. The tool also flags inconsistent TTLs for records with the same owner and type.

## Run on your computer

Install Python 3.10 or newer. There are no runtime packages to install. Download the repository as a ZIP and extract it, or clone it:

```bash
git clone https://github.com/Madi007234/dns-zone-validator.git
cd dns-zone-validator
```

Run these commands from the folder that contains `app.py`.

### Windows (PowerShell)

```powershell
py -3 --version
py -3 app.py examples/sample.json
py -3 app.py examples/sample.json --format html --output report.html
```

If `py` is not available, use `python` and check its version first.

### Linux and macOS

```bash
python3 --version
python3 app.py examples/sample.json
python3 app.py examples/sample.json --format html --output report.html
```

Open `report.html` in a browser. It is a local file, so no server is needed.

## Read the results

The [sample inventory](examples/sample.json) is ready to run. The optional [mixed TTL example](examples/mixed-ttl.json) has two A records for the same owner, one with a TTL of 300 and one with a TTL of 900. The report shows one `INCONSISTENT_RRSET_TTL` finding for the record set.

Options: `--format json|csv|markdown|html`, `--output PATH` and `--strict`. The default is JSON printed to the terminal. Invalid input exits with code 1. In strict mode, actionable findings exit with code 2.

## Run the tests

Windows: `py -3 -m unittest discover -s tests -v`

Linux and macOS: `python3 -m unittest discover -s tests -v`

GitHub Actions installs the package and runs the tests on Windows, Ubuntu and macOS with Python 3.10 and 3.13.

## Limits

The input is a JSON inventory, not a BIND zone file. The tool does not query DNS, verify DNSSEC, or change any record.
