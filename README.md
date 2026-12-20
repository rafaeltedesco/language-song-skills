# Language lessons with songs: Claude skills

Study a language with spaced repetition, then get lyrics and a style prompt for a song (for example in Suno) in a music style you choose for each theme album.

| Skill | What it does |
|---|---|
| `japanese-lesson-with-song` | Japanese lessons with romaji and kana |
| `english-lesson-with-song` | English vocabulary, sentence building and corrections |
| `language-lesson-with-song` | The same method for any language |
| `learning-style-memory` | Remembers how you like to talk, study and sing, and carries it to a new language |

## Study game
Each session is played as a game whose theme follows what you study that day: recall, new words, grammar floors, translation, writing with in-game corrections and a free story. A new song is earned through goals; the song studio then lets you choose the style and a male, female or duet voice, and the song is created in the chat. Every skill builds the game from the same template (`assets/game_template.html`, `scripts/build_game.py`). The game needs artifacts; without them the class runs in chat. In-game corrections use the Claude usage of whoever is playing.

## Study journal

**Song goals** keep songs from piling up unlearned: a Goals board shows what is left to unlock the next one. Floors earn medals and golden coins, and you beat a boss battle, raise the Grammar lab score, say things in your own words and know your latest song from memory. My songs shows how well you know every song, and bringing older ones back is one of the goals. The first song is easy and the goals grow with your level. A second way in is a **5-day streak**: finish the day's story floor 5 days in a row and the song unlocks without the other goals (the count restarts after you claim it).

**Quick recall** is a short round you can play any time: random words you have not mastered, with a new one explained now and then. It unlocks gear for your dragon and short boosts; each worn item gives a small perk.

Each journal has a profile card for its language: a dragon that grows from egg to armored dragon as your words get stronger, plus your XP level and what is left to the next one. It explains how points and coins are earned, and each new dragon stage has its own animation.
All classes live at one permanent link: a replayable chapter per study day and a searchable vocabulary list marked Seen, Practicing or Mastered, filtered by theme and day, with links to the songs from each album. Each song shows its study focus, grammar pattern and vocabulary, each album says what it trains, and **Study this song** opens a class built from that song. New words must be typed or built at least 3 times, writing answers grow step by step, and feedback starts with what you got right. A correct word outside your list is added to your vocabulary, never counted as a mistake. Classes are short (3 new words, a few floors, a 3-sentence story), feedback says what was right and then what to fix using only words you have studied, and right answers play a chime you can mute.

The journal also has **My words** (add or paste words from anywhere, 3 new ones a day when you open it, tap a word to do the challenge that moves it up a level) and **Progress** (Seen, Practicing and Mastered counts, today, and daily reports).

## Line by line
Each song in the journal opens as a lyric sheet: one line is open, the rest are blurred, and every right answer unlocks the next. After the last line you can go through it again from memory.

## Today, boss and Talk to the song
The journal opens on a daily Today mix: Quick (about 20 questions), Long (up to 100) or a Full challenge (up to 300) (with a "keep practising" button for another round when you finish) (5 to 10 minutes; a verb typed as taberu or tabemasu both count), with a weekly cold test. Song lines get harder as you learn them and can be heard before they are read. A **🎮 Games** tab (with a play count for each game) adds a flip-card Memory match, Odd one out (which word is not a verb, a thing, a phrase or a describing word), Fix the mistake, Dictation, a Sentence remix (you write your own sentences from a pattern) and a Story builder (Claude checks each sentence you add), and games are mixed into Today as practice rounds. **Talk to the song** lets you answer freely while Claude plays the other character (this uses your Claude usage).

## Kana & Kanji (Japanese)
The Japanese journal has a **🔤 Kana & Kanji** tab with separate **Hiragana**, **Katakana** and **Kanji** tabs, so you pick the script you want to practise that day. Each one has goals (the vowels, then one consonant row at a time, the voiced and P rows; for kanji, numbers, days of the week, people, size and place, doors and signs, everyday verbs). Learn 3 new characters at a time from a card with a word you know, answer a few exercises, then practise 10 mixed questions whenever you like. A goal is done when every character in it reaches level 3; levels go up one step a day at most, and reading whole words (made from your lesson words) is what moves them further. Every card shows a picture of the character, and the answer feedback repeats it. Progress is saved with the journal.

## Grammar lab
A journal tab to practise one structure at a time: why it is built that way, examples and short drills. Paste a sentence you saw into **I saw this** and Claude explains it and builds drills from it (this uses the player's Claude usage).

## Learning style memory
`learning-style-memory` works next to any lesson skill. It notices how you learn, separately from what you know in each language: how you like corrections and explanations, how many new words a class should bring, which exercises and song formats helped words stick, the situations you study for, your music taste, and mistakes that come from your native language. It keeps that in your memory (or a `learning-style.md` file you keep) and lets you see, change or delete it.

When you want another language, say so: your current progress stays as it is, the new language starts with the same style of conversation, classes and songs, and Claude asks only what is new (your level and the script). A short placement check (5 to 10 questions that get harder as you answer) finds your level in the new language. It checks your native-language mistake habits and words you already know from other languages against the new one. A paused language gets a 3-minute review about once a week so it does not fade, and you can switch back any time.

## Install in Claude
1. Download the skill's `.zip` from the `dist/` folder.
2. In Claude, open the skills settings and upload it (availability depends on your plan and organization).
3. Say "Start Japanese lesson", "Start English lesson" or name the language you want to study. Install `learning-style-memory` too to keep your study style across sessions and languages.

On first use the skill asks about your level and story topics. For each new theme album it asks which music style you want (or whether to keep an earlier one) and for reference artists or songs. Turn memory on so your profile and progress carry over between chats.

Each class has a theme you pick from three suggestions, and songs of the same theme build up an album PDF with study notes. Each class also ends with a daily report PDF (progress graphs, words by level, mistakes to review). With the Google Drive connector, files are organised as `<Language> Lessons / theme / date`. Claude asks before starting a topic, so you can skip what you are not in the mood for.

Lessons push for longer sentences, follow a real conversation order and teach one phrase you can use right away. Song study lives in the study journal, line by line. Words count as Seen, Practicing or Mastered, and mastery needs correct use on several days.

With the Suno connector (`https://api.suno.com/mcp`, added as a custom connector), Claude can create the song after you approve the credit use, show both versions, link your pick in the study PDF and collect picks in a playlist. It does not download audio unless you ask.
