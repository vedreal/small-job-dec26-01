import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


def test_length_gate():
    assert 1 <= len(main.ENTRY) + 1 <= 1000


def test_parts_in_order():
    marks = ["COMPANY:", "JOB:", "WORK:", "SHIFT LEAD (62/100):",
             "WORK, AGAIN:", "SHIFT LEAD (93/100):"]
    pos = [main.ENTRY.index(m) for m in marks]
    assert pos == sorted(pos)


def test_no_link_no_invented_numbers_in_work():
    assert "http" not in main.ENTRY and "www." not in main.ENTRY
    work = main.ENTRY.split("WORK, AGAIN:")[1].split("SHIFT LEAD")[0]
    assert not any(ch.isdigit() for ch in work)


def test_both_versions_have_three_lines():
    first = main.ENTRY.split("WORK:\n")[1].split("SHIFT LEAD")[0]
    second = main.ENTRY.split("WORK, AGAIN:\n")[1].split("SHIFT LEAD")[0]
    assert first.count("\n- ") + first.startswith("- ") == 3
    assert second.count("\n- ") + second.startswith("- ") == 3


def test_end_to_end_writes_file():
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "sub", "entry.txt")
        env = dict(os.environ, ENTRY_OUT=out)
        r = subprocess.run([sys.executable, "main.py"], capture_output=True,
                           text=True, env=env,
                           cwd=os.path.dirname(os.path.abspath(__file__)))
        assert r.returncode == 0, r.stderr
        data = open(out, encoding="utf-8").read()
        assert data == main.ENTRY + "\n"
        assert len(data) <= 1000


if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
    print("all tests passed")
