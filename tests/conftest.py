from pathlib import Path

import pytest


@pytest.fixture
def tmp_path_with_files(tmp_path: Path):

    paths = {"tmp_path": tmp_path}
    for name in [
        "f1.txt",
        "f2.txt",
        "f2.txt.bak",
        "f3.txt",
        "f3.txt.bak",
        "f3.txt.bak.~2~",
        "f4.txt",
    ]:
        fp = tmp_path.joinpath(name)
        with fp.open("w") as fh:
            fh.write(name)
        paths[name] = fp
    return paths


@pytest.fixture
def tmp_path_with_files_and_dirs(tmp_path_with_files: Path):
    tmp_path = tmp_path_with_files["tmp_path"]
    d1 = tmp_path.joinpath("d1")
    d1.mkdir()
    tmp_path_with_files["d1"] = d1
    for name in ["f1.txt", "f2.txt"]:
        fp = d1.joinpath(name)
        fk = f"d1/{name}"
        with fp.open("w") as fh:
            fh.write(fk)
        tmp_path_with_files[fk] = fp
    return tmp_path_with_files
