import pytest

from path_tools_med import PathRerooter


def test_path_rerouter(tmp_path_with_files_and_dirs):

    tmp_path = tmp_path_with_files_and_dirs["tmp_path"]
    del tmp_path_with_files_and_dirs["tmp_path"]

    rerooter = PathRerooter(tmp_path, "/new/root")

    for name, pth in tmp_path_with_files_and_dirs.items():
        new_pth = rerooter.fix(pth)
        assert str(new_pth) == f"/new/root/{name}"

    with pytest.raises(RuntimeError):
        new_pth = rerooter.fix("/some/path")

    new_pth = rerooter.fix("/some/path", ignore=True)
    assert str(new_pth) == "/some/path"

    rerooter = PathRerooter(tmp_path, "/new/root", ignore=True)
    new_pth = rerooter.fix("/some/path")
    assert str(new_pth) == "/some/path"

    new_pth = rerooter.fix("/some/path", ignore=True)
    assert str(new_pth) == "/some/path"

    rerooter = PathRerooter(None, None)

    for name, pth in tmp_path_with_files_and_dirs.items():
        new_pth = rerooter.fix(pth)
        assert new_pth == pth
