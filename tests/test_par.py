from par import DISCORD_MAX_LEN, parse_title


def test_filename_becomes_editing_status():
    result = parse_title("Code", "main.py — PSpresence")
    assert result == {"details": "Editing main.py", "state": "PSpresence"}


def test_empty_title_falls_back_to_app_name():
    assert parse_title("Finder", "") == {"details": "Using", "state": "Finder"}


def test_missing_app_and_title_does_not_crash():
    assert parse_title(None, None) == {"details": "Using", "state": "an app"}


def test_plain_title_shows_app_and_title():
    assert parse_title("Notes", "Groceries") == {
        "details": "Notes",
        "state": "Groceries",
    }


def test_long_titles_fit_discord_limit():
    result = parse_title("Notes", "a" * 300)
    assert len(result["state"]) == DISCORD_MAX_LEN
    assert result["state"].endswith("...")