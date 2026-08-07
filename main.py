import rich
from rich.console import Console


def main() -> None:
    console = Console(color_system="truecolor")
    var: str = "Hello World"
    console.rule(f"[blue underline]{var}")


if __name__ == "__main__":
    main()
