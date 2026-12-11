# Language lessons with songs: Claude skills

Study a language with spaced repetition, then get lyrics and a style prompt for a song (for example in Suno) in a music style you choose for each theme album.

| Skill | What it does |
|---|---|
| `japanese-lesson-with-song` | Japanese lessons with romaji and kana |
| `english-lesson-with-song` | English vocabulary, sentence building and corrections |
| `language-lesson-with-song` | The same method for any language |

## Install in Claude
1. Download the skill's `.zip` from the `dist/` folder.
2. In Claude, open the skills settings and upload it (availability depends on your plan and organization).
3. Say "Start Japanese lesson", "Start English lesson" or name the language you want to study.

On first use the skill asks about your level and story topics. For each new theme album it asks which music style you want (or whether to keep an earlier one) and for reference artists or songs. Turn memory on so your profile and progress carry over between chats.

Each class starts with a choice of mode. **Quick class** teaches 3 to 5 new items, then a final text and a song. **Deep dive** studies one song line by line, with a picker that shows how much of each song is left to master, and it saves your resume point so even one mastered line counts. Mastery comes from using words on different days, so old words come back by surprise and every class ends with a longer text. Japanese also keeps hiragana and katakana levels and asks whether you want kana practice each class.

Each class has a theme you pick from three suggestions, and songs of the same theme build up an album PDF with study notes. Each class also ends with a daily report PDF (progress graphs, words by level, mistakes to review). With the Google Drive connector, files are organised as `<Language> Lessons / theme / date`. Claude asks before starting a topic, so you can skip what you are not in the mood for.

With the Suno connector (`https://api.suno.com/mcp`, added as a custom connector), Claude can create the song after you approve the credit use, show both versions, link your pick in the study PDF and collect picks in a playlist. It does not download audio unless you ask.
