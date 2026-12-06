# Great Books Wisdom — content

The Great Books Wisdom Android app reads its new content from this repository. A scheduled Claude task adds 3 new book cards and one 10-minute read here every day. Every installed app downloads them the next time it opens.

- `content/index.json` lists every day of content.
- `content/days/YYYY-MM-DD.json` holds that day's cards and read.
- `content/builtin.json` lists the books already inside the app, so they aren't repeated.
- `scripts/validate.py` checks the files before each push.
- `CLAUDE.md` holds the writing rules for the daily task.

You can edit or delete any day file here, and the app follows. If you delete a day, also remove its entry from `index.json`, and run `python3 scripts/validate.py` before pushing.
