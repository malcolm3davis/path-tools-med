from path_tools_med import get_highest_backup_version


def test_get_highest_backup_version(tmp_path_with_files):

    tmp_path = tmp_path_with_files["tmp_path"]

    f1 = tmp_path_with_files["f1.txt"]
    assert get_highest_backup_version(f1) == 0

    f3bak = tmp_path_with_files["f3.txt.bak"]
    assert get_highest_backup_version(f3bak) == 2
