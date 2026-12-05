import io
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import mywc  # noqa: E402


def run_stdin(data, *args):
    out, err = io.StringIO(), io.StringIO()
    status = mywc.run(list(args), stdin_bytes=data, out=out, err=err)
    return out.getvalue(), err.getvalue(), status


class TestSpec(unittest.TestCase):
    def test_b001_default_order(self):
        out, _, _ = run_stdin(b"hello world\nfoo bar baz\n")
        self.assertEqual(out, "      2       5      24\n")  # also B-006

    def test_b002_no_final_newline(self):
        out, _, _ = run_stdin(b"no newline")
        self.assertEqual(out.split(), ["0", "2", "10"])

    def test_b002_blank_lines(self):
        out, _, _ = run_stdin(b"a\n\nb\n", "-l")
        self.assertEqual(out, "3\n")

    def test_b003_empty(self):
        out, _, _ = run_stdin(b"")
        self.assertEqual(out.split(), ["0", "0", "0"])

    def test_b003_words_with_tabs_and_spaces(self):
        out, _, _ = run_stdin(b"  many   spaces\there\n", "-w")
        self.assertEqual(out, "3\n")

    def test_b004_flag_order_is_fixed(self):
        a, _, _ = run_stdin(b"x y\n", "-w", "-l")
        b, _, _ = run_stdin(b"x y\n", "-lw")
        self.assertEqual(a, b)
        self.assertEqual(a.split(), ["1", "2"])

    def test_b005_single_column_no_padding(self):
        out, _, _ = run_stdin(b"x\n", "-c")
        self.assertEqual(out, "2\n")


class TestFiles(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.a = os.path.join(self.dir.name, "a.txt")
        self.b = os.path.join(self.dir.name, "b.txt")
        with open(self.a, "wb") as f:
            f.write(b"hello world\nfoo bar baz\n")
        with open(self.b, "wb") as f:
            f.write(b"x\n")

    def tearDown(self):
        self.dir.cleanup()

    def run_files(self, *args):
        out, err = io.StringIO(), io.StringIO()
        status = mywc.run(list(args), out=out, err=err)
        return out.getvalue(), err.getvalue(), status

    def test_b007_width_from_total_bytes(self):
        out, _, _ = self.run_files(self.a)
        self.assertEqual(out, f" 2  5 24 {self.a}\n")

    def test_b008_total_row(self):
        out, _, _ = self.run_files(self.a, self.b)
        rows = out.strip().split("\n")
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[2], " 3  6 26 total")

    def test_b009_missing_file(self):
        out, err, status = self.run_files(os.path.join(self.dir.name, "nofile.txt"))
        self.assertEqual(out, "")
        self.assertIn("No such file or directory", err)
        self.assertEqual(status, 1)

    def test_b009_continues_after_missing_file(self):
        out, err, status = self.run_files("nofile.txt", self.b)
        self.assertIn(self.b, out)
        self.assertEqual(status, 1)


if __name__ == "__main__":
    unittest.main()
