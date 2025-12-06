import os

from dotenv import load_dotenv

load_dotenv()


def main():
    print("Hello from lang-chain-sample!")
    print(os.getenv("SECRET_KEY"))


if __name__ == "__main__":
    main()
