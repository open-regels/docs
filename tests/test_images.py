import json
import tempfile
import unittest
from pathlib import Path

from scripts.images import ImagesError, check_images, load_shots


class ImageCase(unittest.TestCase):
    """A project with one photographed page, used in both languages."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.shot = {"file": "pa/start.png", "steps": [["open", "/"], ["see", "Welkom"]]}
        self.record = {
            "pa": {"date": "2026-12-18", "build": "build 009c119 · #39", "shots": [self.shot]}
        }
        self.write("docs/images/pa/start.png", "png")
        for lang, alt in (("en", "The start page"), ("nl", "De startpagina")):
            self.page(lang, f"![{alt}](/images/pa/start.png)\n")

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def page(self, lang, text):
        self.write(f"docs/{lang}/a.md", text)

    def check(self):
        self.write("docs/data/screenshots.json", json.dumps(self.record))
        return check_images(self.root)


class CheckImages(ImageCase):
    def test_a_photographed_image_in_both_languages_passes(self):
        self.assertEqual(self.check(), [])

    def test_image_that_does_not_exist(self):
        (self.root / "docs/images/pa/start.png").unlink()
        self.assertEqual(
            self.check(),
            [
                "docs/en/a.md: there is no image docs/images/pa/start.png",
                "docs/nl/a.md: there is no image docs/images/pa/start.png",
            ],
        )

    def test_image_without_a_description(self):
        self.page("nl", "![ ](/images/pa/start.png)\n")
        self.assertEqual(self.check(), ["docs/nl/a.md: pa/start.png has no description"])

    def test_image_in_one_language_only(self):
        self.page("nl", "Geen afbeelding.\n")
        self.assertEqual(self.check(), ["docs/nl/a.md: lacks pa/start.png, which docs/en/a.md shows"])

    def test_image_that_no_page_shows(self):
        self.write("docs/images/pa/old.png", "png")
        self.assertEqual(
            self.check(), ["docs/images/pa/old.png: not in docs/data/screenshots.json",
                           "docs/images/pa/old.png: no page shows it"],
        )

    def test_image_beside_the_page_is_refused(self):
        self.page("en", "![The start page](/images/pa/start.png) ![x](start.png)\n")
        self.assertEqual(
            self.check(), ["docs/en/a.md: write start.png as /images/…, from docs/images/"]
        )

    def test_image_in_a_code_block_is_an_example(self):
        for lang in ("en", "nl"):
            self.page(lang, "![x](/images/pa/start.png)\n\n```markdown\n![y](/images/z.png)\n```\n")
        self.assertEqual(self.check(), [])


class LoadShots(ImageCase):
    def rejected(self, fragment):
        self.write("docs/data/screenshots.json", json.dumps(self.record))
        with self.assertRaises(ImagesError) as caught:
            load_shots(self.root)
        self.assertIn(fragment, str(caught.exception))

    def test_unknown_step(self):
        self.shot["steps"].append(["submit", "Versturen"])
        self.rejected("pa/start.png: unknown step 'submit'")

    def test_step_with_the_wrong_number_of_values(self):
        self.shot["steps"].append(["fill", "Naam"])
        self.rejected("pa/start.png: 'fill' takes 2 values")

    def test_last_step_must_be_see(self):
        self.shot["steps"].append(["open", "/"])
        self.rejected("pa/start.png: the last step must be 'see'")

    def test_file_outside_the_folder_of_the_application(self):
        self.shot["file"] = "../start.png"
        self.rejected("../start.png: must be a .png in pa/")

    def test_unknown_field(self):
        self.record["pa"]["site"] = "https://example.org"
        self.rejected("pa: needs date, build, shots, and may have width")

    def test_a_width_of_the_window(self):
        self.record["pa"]["width"] = 1280
        self.write("docs/data/screenshots.json", json.dumps(self.record))
        self.assertEqual(load_shots(self.root)["pa"]["width"], 1280)

    def test_a_width_that_is_no_window(self):
        for width in ("1280", 200, 3000, True):
            with self.subTest(width=width):
                self.record["pa"]["width"] = width
                self.rejected("pa: width is a number of pixels from 375 to 1920")

    def test_same_file_twice(self):
        self.record["pa"]["shots"].append(self.shot)
        self.rejected("pa/start.png: is in the list more than once")


if __name__ == "__main__":
    unittest.main()
