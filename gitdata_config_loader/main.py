import argparse
from pydantic import ValidationError
from .settings import Settings


def load_settings() -> Settings:
    parser = argparse.ArgumentParser(description="GitData Config Loader")
    parser.add_argument("--datasource-url")
    parser.add_argument("--username")
    parser.add_argument("--password")
    parser.add_argument("--table")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    cli_overrides = {
        k: v for k, v in {
            "datasource_url": args.datasource_url,
            "username": args.username,
            "password": args.password,
            "table": args.table,
            "verbose": args.verbose if args.verbose else None,
        }.items() if v not in (None, "")
    }

    try:
        return Settings(**cli_overrides)
    except ValidationError as e:
        print("Configuration error:\n", e)
        raise SystemExit(2)


def main():
    cfg = load_settings()
    print(cfg.model_dump(exclude={"password"}))
    # Example usage:
    # password_plain = cfg.password.get_secret_value()


if __name__ == "__main__":
    main()
