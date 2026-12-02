import pathlib as pl


def get_input(file_path: str, lines: bool=False) -> list[str] | str:
    path: pl.Path = pl.Path(file_path)

    if not path.exists():
        raise FileNotFoundError("Specified file does not exist or could not be found.")

    with open(path, "r") as f:
        return f.readlines() if lines else f.read()
