from dotenv import load_dotenv
import os


def check_dotenv(vars: list[str]) -> bool:
    load_dotenv()
    result: bool = True
    for var in vars:
        value: str | None = os.getenv(var)
        if (value):
            print(f"\033[32m[OK]\033[0m {var}")
        else:
            print(f"\033[31m[KO]\033[0m {var}")
            result = False
    if (not result):
        print("\n\033[31mEdit your .env file\033[0m")
    return (result)


if (__name__ == "__main__"):
    vars: list[str] = ["MATRIX_MODE", "DATABASE_URL",
                       "API_KEY", "LOG_LEVEL", "ZION_ENDPOINT"]
    if (check_dotenv(vars)):
        matrix_mode: str | None = os.getenv("MATRIX_MODE")
        database: str | None = os.getenv("DATABASE_URL")
        log_level: str | None = os.getenv("LOG_LEVEL")
        print(f"\nMode: {matrix_mode}")
        print(f"Database: connected to {database}")
        print("API Access: Authenticated")
        print(f"Log Level: {log_level}")
        print("Zion Network: Online")
