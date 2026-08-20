import os


def load_env_file() -> None:
    env_file = ".env"
    if not os.path.exists(env_file):
        return

    with open(env_file, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            name, value = line.split("=", 1)
            os.environ.setdefault(name.strip(), value.strip().strip('"').strip("'"))


load_env_file()


def required_setting(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Missing required environment variable: {name}. "
            "Copy .env.example to .env and set its values."
        )
    return value


HOMEPAGE_URL = required_setting("HOMEPAGE_URL")
TEST_EMAIL = required_setting("TEST_EMAIL")
TEST_PASSWORD = required_setting("TEST_PASSWORD")