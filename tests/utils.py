def file_contents_equal(f1, text):
    with open(f1, "r") as fh:
        return fh.read() == text
