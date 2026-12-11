# Great Books Wisdom — daily content

The Great Books Wisdom Android app downloads new content from this repository every day. The app reads `content/index.json`, then fetches any `content/days/YYYY-MM-DD.json` it has not seen yet. Anything pushed to `main` reaches every installed app within minutes.

## The daily job

Run once per day. Use the date in India Standard Time (Asia/Kolkata) as `DATE`.

1. If `content/days/DATE.json` already exists, stop: today's content is done.
2. Run `python3 scripts/validate.py --catalog` to print every book and read theme already used. Never repeat a book title, and don't repeat a read theme used in the last 30 days.
3. Write `content/days/DATE.json` with exactly **3 cards** and **1 read** in the format below. **If `drafts/DATE-read.json` exists, use that file, unchanged, as the day's read instead of writing a new one** (the owner approved it), then delete the draft file in the same commit. Still write the 3 new cards.
4. Add `{"date": "DATE", "cards": 3, "reads": ["<read id>"]}` to the end of `days` in `content/index.json`.
5. Run `python3 scripts/validate.py`. Fix every error it reports and run it again until it passes.
6. Commit with the message `Daily content DATE` and push to `main`.

## Day file format

```json
{
  "date": "2026-12-07",
  "cards": [
    {
      "title": "The Art of Loving",
      "author": "Erich Fromm",
      "origin": "Germany/USA",
      "era": "1956",
      "cat": "dev",
      "learnings": ["...", "...", "..."],
      "try": "One small, concrete action for today."
    }
  ],
  "reads": [
    {
      "id": "grief-2026-12-07",
      "cat": "mind",
      "scene": "mind",
      "title": "Short evocative title",
      "sub": "Theme through Author A, Author B and Author C",
      "books": ["Book Title — Author", "..."],
      "sections": [
        ["Section heading", "Paragraph one.", "Paragraph two."]
      ]
    }
  ]
}
```

- `cat` and `scene` must be one of: `dev` (human development, relationships, character), `arts` (arts, culture, history, society), `learn` (learning, education, thinking skills), `work` (work, purpose, leadership, money), `mind` (inner peace, wisdom, spirituality, emotions).
- The `scene` value picks the read's artwork: `mind` misty mountains, `dev` ocean sunrise, `learn` firefly forest, `arts` lanterns, `work` golden hills.
- A read `id` uses lowercase letters, digits and hyphens only, and ends with the date.

## Content rules

- **Real books only.** Every title, author, country and date must be accurate. If you aren't sure of a fact, choose a different book.
- **Own words only.** Never quote the books. No song lyrics, poems or passages, not even one line. Paraphrase ideas in plain, warm English.
- **Cards:** each learning is one sentence of at most 22 words, and it must make sense on its own in a motivational reel. `try` is one practical action that can be done today.
- **World balance.** Across the 3 cards, use at least two regions (for example India, China and Japan, the Middle East, Africa, Europe, the Americas). Over each week, include classics as well as modern books, and authors of different genders.
- **Mix of subjects.** Over each week, cover every `cat`. Each day's 3 cards should use at least two different `cat` values.
- **The read** is a 10-minute read of 1,900–2,300 words in 8–11 sections. It weaves 5–7 real books on one theme of inner development. It explains each book's key ideas in context, includes a section on common misunderstandings or traps, and ends with a practical section (a daily practice, a 7-day plan or questions to carry). It should be calm, intelligent and encouraging, never preachy.
- **Rotating read themes** (pick one not used in the last 30 days, or a fresh theme in the same spirit): grief and loss, forgiveness, courage, friendship, parenting, ageing well, gratitude, resilience, simplicity and money, leadership, communication, creativity, nature and wonder, happiness, attention, ethics and character, faith and doubt, solitude, anger, humility, hope, discipline, kindness, curiosity, identity, service, time, failure, joy, meaning in suffering.
- Write for a general Indian and international audience. Keep advice universal and avoid medical, legal or financial instructions.
