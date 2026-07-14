from path_tools_med import backup_path
from .utils import file_contents_equal


def test_backup_path(tmp_path_with_files):

    tmp_path = tmp_path_with_files["tmp_path"]

    f1 = tmp_path_with_files["f1.txt"]
    expected_f1bak = f1.with_suffix(".txt.bak")
    assert f1.exists()
    assert not expected_f1bak.exists()
    #
    f1bak = backup_path(f1)
    #
    assert f1bak == expected_f1bak
    assert not f1.exists()
    assert expected_f1bak.exists()
    assert file_contents_equal(expected_f1bak, "f1.txt")
    assert len(list(tmp_path.glob(f"{f1.name}*"))) == 1

    f2 = tmp_path_with_files["f2.txt"]
    expected_f2bak = tmp_path_with_files["f2.txt.bak"]
    expected_f2bakbak = expected_f2bak.with_suffix(".bak.~1~")
    assert f2.exists()
    assert expected_f2bak.exists()
    assert not expected_f2bakbak.exists()
    #
    f2bak = backup_path(f2)
    #
    assert not f2.exists()
    assert f2bak == expected_f2bak
    assert expected_f2bak.exists()
    assert file_contents_equal(expected_f2bak, "f2.txt")
    assert expected_f2bakbak.exists()
    assert file_contents_equal(expected_f2bakbak, "f2.txt.bak")
    assert len(list(tmp_path.glob(f"{f2.name}*"))) == 2

    f3 = tmp_path_with_files["f3.txt"]
    expected_f3bak = tmp_path_with_files["f3.txt.bak"]
    expected_f3bakbak = tmp_path_with_files["f3.txt.bak.~2~"]
    expected_f3bakbakbak = expected_f3bakbak.with_suffix(".~3~")
    #
    f3bak = backup_path(f3)
    #
    assert not f3.exists()
    assert f3bak == expected_f3bak
    assert expected_f3bak.exists()
    assert file_contents_equal(expected_f3bak, "f3.txt")
    assert expected_f3bakbak.exists()
    assert file_contents_equal(expected_f3bakbak, "f3.txt.bak.~2~")
    assert expected_f3bakbakbak.exists()
    assert file_contents_equal(expected_f3bakbakbak, "f3.txt.bak")
    assert len(list(tmp_path.glob(f"{f3.name}*"))) == 3

    f4 = tmp_path_with_files["f4.txt"]
    expected_f4bak = f4.with_suffix(".txt.SAVE")
    assert f4.exists()
    assert not expected_f4bak.exists()
    #
    f4bak = backup_path(str(f4), backup_extension=".SAVE")
    assert not f4.exists()
    assert f4bak == expected_f4bak
    assert expected_f4bak.exists()
    assert file_contents_equal(expected_f4bak, "f4.txt")
    assert len(list(tmp_path.glob(f"{f4.name}*"))) == 1
