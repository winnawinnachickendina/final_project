import tempfile
import unittest
from pathlib import Path

import pandas as pd

import maincode


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.movies = pd.DataFrame(
            {
                "Released_Year": [1994, 1998],
                "Genre": ["Drama, Crime", "Comedy"],
                "Series_Title": ["Example One", "Example Two"],
                "IMDB_Rating": [9.2, "8.0"],
            }
        )

    def test_process_movies_splits_genres_and_creates_decades(self):
        processed = maincode.process_movies(self.movies)
        self.assertEqual(set(processed["Genre"]), {"Drama", "Crime", "Comedy"})
        self.assertEqual(set(processed["Decade"]), {1990})

    def test_filter_movies_matches_decade_and_genre(self):
        processed = maincode.process_movies(self.movies)
        results = maincode.filter_movies(processed, 1990, "Drama")
        self.assertEqual(results["Series_Title"].tolist(), ["Example One"])

    def test_save_processed_movies_creates_csv(self):
        processed = maincode.process_movies(self.movies)
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "processed.csv"
            maincode.save_processed_movies(processed, output)
            saved = pd.read_csv(output)
            self.assertEqual(len(saved), 3)

    def test_load_movies_requires_expected_columns(self):
        with tempfile.TemporaryDirectory() as directory:
            invalid = Path(directory) / "invalid.csv"
            pd.DataFrame({"Title": ["Example"]}).to_csv(invalid, index=False)
            with self.assertRaises(ValueError):
                maincode.load_movies(invalid)


if __name__ == "__main__":
    unittest.main()
