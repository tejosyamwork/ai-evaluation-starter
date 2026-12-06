import tempfile
import unittest
from pathlib import Path
from evaluate import summarize


class EvaluationTests(unittest.TestCase):
    def test_summarizes_passes(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'results.csv'
            path.write_text('task,variant,run,passed\na,base,1,true\nb,base,1,false\n')
            self.assertEqual(summarize(path), {'base': [1, 2]})

    def test_rejects_duplicates(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'results.csv'
            path.write_text('task,variant,run,passed\na,base,1,true\na,base,1,false\n')
            with self.assertRaisesRegex(ValueError, 'duplicate'):
                summarize(path)

    def test_rejects_short_rows(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'results.csv'
            path.write_text('task,variant,run,passed\na,base,1\n')
            with self.assertRaisesRegex(ValueError, 'missing field'):
                summarize(path)


if __name__ == '__main__':
    unittest.main()
