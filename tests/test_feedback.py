"""The lists of feedback on each application. They hold summaries, never who sent something.

When adding an item: write a summary in both languages instead of copying the message,
because people also put names in the text. Leave out the sender, the browser, the
screenshots and the link to the work item.
"""

import re
import unittest
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
ITEM = re.compile(
    r'<details class="or-item" id="feedback-(\d+)" markdown="1">\n<summary>.*?#(\d+) .*?'
    r'<time datetime="([\d-]+)">.*?or-state--(open|closed)".*?</summary>(.*?)</details>',
    re.DOTALL,
)


APPS = sorted(page.parent.name for page in DOCS.glob("en/*/feedback.md"))


class FeedbackList(unittest.TestCase):
    def setUp(self):
        self.pages = {
            app: {
                lang: (DOCS / lang / app / "feedback.md").read_text(encoding="utf-8")
                for lang in ("en", "nl")
            }
            for app in APPS
        }

    def items(self, app, lang):
        return [match.groups() for match in ITEM.finditer(self.pages[app][lang])]

    def test_every_application_with_feedback_is_checked(self):
        self.assertIn("pa", APPS)
        # PA has messages, so the pattern still recognises a card.
        self.assertTrue(self.items("pa", "en"))

    def test_both_languages_list_the_same_items(self):
        for app in APPS:
            with self.subTest(app=app):
                english, dutch = self.items(app, "en"), self.items(app, "nl")
                self.assertEqual([item[:4] for item in english], [item[:4] for item in dutch])
                for lang, items in (("en", english), ("nl", dutch)):
                    self.assertEqual(self.pages[app][lang].count("<details"), len(items), lang)

    def test_newest_first_and_each_number_once(self):
        for app in APPS:
            with self.subTest(app=app):
                numbers = [int(item[0]) for item in self.items(app, "en")]
                self.assertEqual(numbers, sorted(set(numbers), reverse=True))
                self.assertTrue(all(item[0] == item[1] for item in self.items(app, "en")))

    def test_no_sender_and_no_link_to_the_work_item(self):
        for app in APPS:
            for lang, text in self.pages[app].items():
                for forbidden in ("@", "git.open-regels.nl", "E-mailadres", "Browser", "/uploads/"):
                    with self.subTest(app=app, lang=lang, forbidden=forbidden):
                        self.assertNotIn(forbidden, text)


if __name__ == "__main__":
    unittest.main()
