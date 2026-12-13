import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import fitz
from chat import read_pages, search, answer


class ChatTests(unittest.TestCase):
    def test_selection(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "example.pdf"
            with fitz.open() as doc:
                doc.new_page().insert_text((50, 70), "The lecture starts at noon.")
                doc.new_page().insert_text((50, 70), "Submission deadline is Friday.")
                doc.save(path)
            hits = search(read_pages(path), "deadline")
            self.assertEqual(hits, [(2, "Submission deadline is Friday.")])

    def test_no_match(self):
        self.assertEqual(search([(1, "A lecture")], "coffee"), [])

    def test_arabic(self):
        self.assertEqual(search([(2, "موعد المحاضرة")], "المحاضرة")[0][0], 2)

    @patch("chat.urlopen")
    def test_local_request(self, fetch):
        fetch.return_value.__enter__.return_value.read.return_value = (
            b'{"message":{"content":"Friday [p. 2]"}}'
        )
        self.assertEqual(answer("When?", [(2, "Friday")], "demo"), "Friday [p. 2]")
        request = fetch.call_args.args[0]
        self.assertIn("[p. 2] Friday", json.loads(request.data)["messages"][1]["content"])
        self.assertEqual(request.host, "127.0.0.1:11434")
