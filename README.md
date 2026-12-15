# A2 Deutsch Trainer by MJ

A vocabulary trainer for the German **A2** level (Goethe). It is built from my own A2 notes and is the follow-up
to my [A1 Deutsch Trainer](https://github.com/moosaayoubjatoi/a1-deutsch-trainer). It works a bit like Duolingo, but it is
focused on remembering words **quickly**: every answer is timed.

**Live:** https://mj-a2-deutsch.vercel.app

## What it does

- **964 entries** in 10 topic lessons: jobs, personal details, free time, weather, health, travel & traffic,
  studies & work, mixed, plus **50 word opposites** and **30 synonym pairs**.
  They cover nouns with their article, verbs, adjectives and whole phrases.
- **Question types:**
  - multiple choice in both directions, typing the German word, picking *der / die / das*, building phrases from tiles;
  - **opposites:** "What is the opposite of *der Vorteil*?", asked in both directions, later typed from memory;
  - **synonyms:** "Which word means the same as *probieren*?", asked the same ways.
  A separate **Opposites · Synonyms** practice is on the home screen.
- **Wrong options that look like the answer:** they share spelling, root, prefix/ending, topic or article, so guessing
  doesn't work. For opposites, a synonym of the asked word is a typical trap. Extra words (up to B1) are used only
  as wrong options, and after the answer every option shows its meaning.
- **Timer and speed rating:** there is a 12-second timer.
  - Right within 6 s → *mastered*.
  - Right within 8 s → *familiar*.
  - Right but slower → *revision*, which counts as right, not wrong.
- **Spaced repetition** with Leitner boxes (reviews after 1, 2, 4, 8, 16, 32 days).
  Missed words come back in the same lesson and again the next day.
- **Dashboard:** today's numbers, daily XP goal, streak, progress by word type and by lesson,
  a 14-day chart and the words that trip you up.
- **Accounts:** register and log in with email + password, and the progress is the same on every device.
  The A2 app has its own accounts and progress, separate from the A1 app.
- **Interface:** light and dark mode, works on mobile, German pronunciation with the browser's German voice,
  keyboard shortcuts.

## Words I hadn't explained in my notes

Many words in my A2 notes had no English meaning written next to them. Each one got its general dictionary meaning,
checked against the topic it was written under (for example *bedeckt* in the weather lesson = "overcast").
The full list, grouped by lesson, plus a table of meanings in my notes that were wrong and got fixed:
**[source/A2-missed-meanings.md](source/A2-missed-meanings.md)** (285 words).

## Tech

- Vanilla **HTML, CSS and JavaScript**, with no framework and no build step.
- **Online:** hosted on **Vercel**, with **Supabase** for auth and a Postgres table holding one JSON progress row
  per user. Row-level security means each user can read and write only their own row (`cloud.js`).
- **Offline / local:** a small **Python** standard-library server (`server.py`) keeps profiles in JSON files.
  It uses PBKDF2 password hashing, atomic writes and daily backups. Start it with `Start A2 German.bat`.
- **Vocabulary pipeline:** `source/A2-vocab.txt` (my notes) is turned into `vocab.js` by `source/build_vocab.py`
  (pair lines for opposites / synonyms included).

## Run locally

```bash
python server.py          # opens http://127.0.0.1:8766
```

## Database setup (Supabase)

```sql
create table public.progress (
  user_id    uuid primary key references auth.users(id) on delete cascade,
  name       text,
  progress   jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.progress enable row level security;
create policy "read own progress"   on public.progress for select to authenticated using ((select auth.uid()) = user_id);
create policy "insert own progress" on public.progress for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "update own progress" on public.progress for update to authenticated
  using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
```

After that, put the project URL and the publishable key into `config.js`.

---
Designed & developed by **MJ**.
