"""The list of feedback on PA. It holds summaries, never who sent something.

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


class FeedbackList(unittest.TestCase):
    def setUp(self):
        self.pages = {
            lang: (DOCS / lang / "pa" / "feedback.md").read_text(encoding="utf-8")
            for lang in ("en", "nl")
        }

    def items(self, lang):
        return [match.groups() for match in ITEM.finditer(self.pages[lang])]

    def test_both_languages_list_the_same_items(self):
        english, dutch = self.items("en"), self.items("nl")
        self.assertTrue(english)
        self.assertEqual([item[:4] for item in english], [item[:4] for item in dutch])
        for lang, items in (("en", english), ("nl", dutch)):
            self.assertEqual(self.pages[lang].count("<details"), len(items), lang)

    def test_newest_first_and_each_number_once(self):
        numbers = [int(item[0]) for item in self.items("en")]
        self.assertEqual(numbers, sorted(set(numbers), reverse=True))
        self.assertTrue(all(item[0] == item[1] for item in self.items("en")))

    def test_no_sender_and_no_link_to_the_work_item(self):
        for lang, text in self.pages.items():
            for forbidden in ("@", "git.open-regels.nl", "E-mailadres", "Browser", "/uploads/"):
                self.assertNotIn(forbidden, text, lang)


if __name__ == "__main__":
    unittest.main()
