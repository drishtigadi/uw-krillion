# UW Krillion

Unofficial fan-made game. Not affiliated with, endorsed by or sponsored by the University of Waterloo or Krillion.

Open `index.html` in any browser to play. It is one file and needs no internet connection.

- `make_review.py` writes `QUESTION-REVIEW.xlsx`, a review sheet with every prompt, answer, rarity tier and source (not kept in this repository). `apply_review.py` reads corrections back in
- `build_questions.py`: the question bank. Edit answers and tiers here
- `bank_more.py`, `bank_extra.py` and `bank_food.py`: the wider bank. `bank_food.py` has one master list of off-campus places that feeds every food and city prompt. Each prompt has a slot from 0 to 6, and a dive takes one from each slot

There are two modes. The Daily Dive picks the same 7 prompts for everyone from the date in Waterloo. `make_schedule.py` plans it for three years: a prompt stays away for at least 12 days, and prompts that share many answers never come up on the same day or two days in a row. Unlimited draws from the whole bank.

- `src/`: game code, styles, artwork and sound. The name is set at the top of `src/game.js`

After an edit, run `python3 build_questions.py`, `python3 make_schedule.py`, `python3 build.py`, then `node test.js`.

Off-campus place names and addresses were checked against Overture Maps (December 2026 release, overturemaps.org).

`bank_clubs.py` has one master list of student clubs (WUSA directory via search results, WUSA Fall 2023 fair list, Warrior Recreation). `bank_aliases.py` maps everyday words to full answers, such as "rock climbing" to University of Waterloo Climbing Club.

`bank_wide.py` widens the short prompts by joining answers from the other files, so every prompt has at least 15 answers. The one exception is the stream 8 co-op prompt, which has 11 because that is the full list.

Fonts: Jersey 15 and DM Mono, both under the SIL Open Font License (licences in `src/fonts`).
