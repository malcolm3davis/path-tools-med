from path_tools_med import make_versioned_backup
from .utils import file_contents_equal


def test_make_versioned_backup(tmp_path_with_files):

    tmp_path = tmp_path_with_files["tmp_path"]

    f1 = tmp_path_with_files["f1.txt"]
    expected_f1bak = f1.with_suffix(".txt.~1~")
    assert f1.exists()
    assert not expected_f1bak.exists()
    #
    f1bak = make_versioned_backup(f1)
    #
    assert not f1.exists()
    assert f1bak == expected_f1bak
    assert expected_f1bak.exists()
    assert file_contents_equal(expected_f1bak, "f1.txt")
    assert len(list(tmp_path.glob(f"{f1.name}*"))) == 1

    f3bak = tmp_path_with_files["f3.txt.bak"]
    expected_f3bakbak = f3bak.with_suffix(".bak.~3~")
    assert f3bak.exists()
    assert not expected_f3bakbak.exists()
    #
    f3bakbak = make_versioned_backup(f3bak)
    #
    assert not f3bak.exists()
    assert f3bakbak == expected_f3bakbak
    assert expected_f3bakbak.exists()
    assert file_contents_equal(expected_f3bakbak, "f3.txt.bak")
    assert len(list(tmp_path.glob(f"{f3bak.name}*"))) == 2
