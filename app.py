from dns_zone_validator.engine import analyze
from dns_zone_validator.reporting import main

if __name__ == "__main__":
    raise SystemExit(main('DNS Zone Validator', analyze))
