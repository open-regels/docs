import tempfile
import unittest
from pathlib import Path

from scripts.parity import check_files, check_nav, check_parity, nav_paths


class Parity(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for lang in ("en", "nl"):
            self.add(lang, "index.md")
            self.nav(lang, '[{ "Home" = "index.md" }]')

    def add(self, lang, name):
        path = self.root / "docs" / lang / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Page\n", encoding="utf-8")

    def nav(self, lang, value):
        text = f"[project]\nnav = {value}\n"
        (self.root / f"zensical.{lang}.toml").write_text(text, encoding="utf-8")

    def files(self):
        return check_files(self.root / "docs" / "en", self.root / "docs" / "nl")

    def navs(self):
        return check_nav(self.root / "zensical.en.toml", self.root / "zensical.nl.toml")

    def test_in_step_trees_pass(self):
        self.assertEqual(check_parity(self.root), [])

    def test_page_only_in_dutch(self):
        self.add("nl", "a/b.md")
        self.assertEqual(self.files(), ["only in docs/nl: a/b.md"])

    def test_page_only_in_english(self):
        self.add("en", "a/b.md")
        self.assertEqual(self.files(), ["only in docs/en: a/b.md"])

    def test_non_markdown_files_ignored(self):
        self.add("en", "a/image.png")
        self.assertEqual(self.files(), [])

    def test_nav_order_differs(self):
        self.nav("en", '[{ "A" = "a.md" }, { "B" = "b.md" }]')
        self.nav("nl", '[{ "B" = "b.md" }, { "A" = "a.md" }]')
        messages = self.navs()
        self.assertEqual(len(messages), 1)
        self.assertIn("a.md", messages[0])
        self.assertIn("b.md", messages[0])

    def test_nav_entry_in_one_config_only(self):
        self.nav("en", '[{ "Home" = "index.md" }, { "B" = "b.md" }]')
        messages = self.navs()
        self.assertEqual(len(messages), 1)
        self.assertIn("b.md", messages[0])

    def test_same_pages_in_different_sections(self):
        self.nav("en", '[{ "A" = ["a.md", "b.md"] }]')
        self.nav("nl", '[{ "A" = ["a.md"] }, { "B" = ["b.md"] }]')
        self.assertEqual(len(self.navs()), 1)

    def test_page_missing_from_the_navigation(self):
        for lang in ("en", "nl"):
            self.add(lang, "forgotten.md")
        self.assertEqual(check_parity(self.root), ["not in the navigation: forgotten.md"])

    def test_menu_entry_without_a_page(self):
        for lang in ("en", "nl"):
            self.nav(lang, '[{ "Home" = "index.md" }, { "Gone" = "a/gone.md" }]')
        self.assertEqual(
            check_parity(self.root), ["in the navigation, but there is no such page: a/gone.md"]
        )

    def test_menu_entry_for_another_site(self):
        for lang in ("en", "nl"):
            self.nav(lang, '[{ "Home" = "index.md" }, { "PA" = "https://pa.open-regels.nl" }]')
        self.assertEqual(check_parity(self.root), [])

    def test_nav_nested_sections_flattened(self):
        nav = [{"A": "index.md"}, {"B": ["b/index.md", {"C": "b/c.md"}]}]
        self.assertEqual(nav_paths(nav), ["index.md", "b/index.md", "b/c.md"])


if __name__ == "__main__":
    unittest.main()
