from .core import validate
def main():
    print(validate({"id": "ADR-1", "status": "accepted"}))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
