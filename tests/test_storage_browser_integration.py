#!/usr/bin/env python3
"""Source-level integration checks for storage browser status handling."""

from pathlib import Path
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
STORAGE_BROWSER = REPO_ROOT / "main/pages/shared/storage_browser.c"
SIMULATOR_CMAKE = REPO_ROOT / "simulator/CMakeLists.txt"


class StorageBrowserIntegrationTests(unittest.TestCase):
    def test_both_listing_paths_use_distinct_status_message_helper(self):
        source = STORAGE_BROWSER.read_text(encoding="utf-8")
        self.assertEqual(source.count("storage_browser_list_message("), 1)
        self.assertEqual(source.count("if (handle_list_status("), 2)
        self.assertNotIn("ret != ESP_OK || raw_count == 0", source)

    def test_internal_errors_are_not_classified_as_sd_access_failures(self):
        source = STORAGE_BROWSER.read_text(encoding="utf-8")
        self.assertIn("ret == ESP_ERR_NO_MEM || ret == ESP_ERR_INVALID_ARG", source)
        self.assertIn("STORAGE_BROWSER_LIST_INTERNAL_ERROR", source)
        self.assertIn("STORAGE_BROWSER_LIST_SD_UNAVAILABLE", source)

    def test_simulator_links_storage_browser_message_helper(self):
        source = SIMULATOR_CMAKE.read_text(encoding="utf-8")
        self.assertIn(
            "${APP_PAGES_DIR}/shared/storage_browser_messages.c", source
        )


if __name__ == "__main__":
    unittest.main()
