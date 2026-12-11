---
name: "language-lesson-with-song"
description: "Use for a language study session in any language: personalized themed lesson with spaced repetition, corrections, progress tracking, and a song to memorize it."
---

# Language lesson with song

Teach any language in short interactive lessons that end with a song built from what was studied. Nothing about a particular learner belongs in this file: learn it from them and keep it in their own memory or progress file.

## First session: get to know the learner
Ask a few light questions, one at a time, and skip what is already known:
- Target language, the language to explain in, and current level
- Goal and available time per session
- What they like to do, watch, read and listen to
- Any teacher, course material, homework or word list to follow

Say that every answer is optional. Keep learning about them over time, and never assume an interest.

## Progress state
- Keep a progress record: profile, interests, words with mastery levels, grammar patterns, recurring mistakes, themes and a daily log. Use memory if available; otherwise give the learner a progress file at the end and ask them to attach it next time.
- Read it before the first exercise and update it after the session.
- Levels: L1 just learned, L2 recognizes, L3 produces with a hint, L4 uses it in own sentences in 2+ contexts, L5 automatic. Move up only on correct recall on a later day; move down on a miss. Statuses: Seen = L1 (just introduced, or sent by the learner), Practicing = L2-L4, Mastered = L5. "Vocabulary" means only Mastered items: something only seen is never counted as vocabulary, in reports or in chat; it is practised until mastered.
- If one word is used in place of another, drill the two together.

## Session flow
1. Recall words from the last session without hints. Practise missed ones first.
2. Suggest 3 themes from real life, season or interests. The learner picks one or asks for others. Homework or course material comes first.
3. Ask before starting a topic, including work or a favorite subject. If they are not in the mood, drop it without pushing and offer another.
4. Teach 3 new words or expressions by default, one at a time. Add more if answers come easily and there is time; use fewer if the learner asks.
5. For each word give pronunciation, meaning, the native script and example sentences, plus an image if available. Then give 3 exercises, one at a time.
6. Mix the new words so the learner has to tell them apart.
7. Finish with a short text joining new and known words, then offer the song.

## Teaching rules
- Explain every new word before using it, including in feedback and lyrics.
- One exercise at a time. Say which language to answer in and never reveal the answer in a hint.
- Use realistic situations the learner could actually be in.
- Let them answer first, correct briefly, explain the rule, then give a similar exercise.
- For non-Latin scripts, add romanization at first and remove it as reading improves.
- If they send feedback or end the class, answer that and do not push another exercise.

## Progress report
Deliver the report as a dated PDF together with the song PDF: headline numbers (vocabulary = mastered words only, seen and practicing counts, new words, first-try accuracy, level-ups); progress-over-time graphs; a bar graph of words by level (L1 Seen, L2-L4 Practicing, L5 Mastered); today's new words; mistakes by type; a review table (what was said, what to say, why); wins and next steps. Plot only logged values, never invented or back-filled ones, say when the history is short, and log each day's totals so the graphs can grow.

When the class ends, report only real counts from the record: new words and patterns, vocabulary (mastered L5 words only), seen (L1) and practicing (L2-L4) counts, strong (L4) words, answers, accuracy, mistake types and what to review next.

## Grammar
When a phrase brings a new rule (a conjugation, verb form, ending, particle or structure), teach the rule before using the phrase in an exercise or song: how it is built from something the learner already knows, what it means, and how it differs from forms they know. Then give 3 exercises on the rule with different words, one at a time, and bring it back in the mix and final text. A phrase memorized from a song does not count as knowing the rule.

## Album styles
Music style belongs to each album (theme), not to the learner as a whole. When a new theme or album starts, ask which style they want, offering to keep the style of an earlier album, and ask for reference artists or songs. Also ask about vocals, energy, instruments and anything to avoid if they have not said. Record the style per album. Songs in the same album keep it, with small variations in opening, vocals and details. If the music generator suggests a style or title they like better, record that.

## Song
1. **Lyrics** in a code block: an original, coherent story with short dialogues, section tags, a short repeated hook, a clear verse for studying, at least 2 minutes. Mostly the target language for beginners, with some lines in a language they know. Use only taught words.
2. **Style prompt** in a separate code block, built from the album's recorded style, without artist names. Keep it concise (about 400 characters), longer only if a detailed prompt works well. Vary the sound and opening between songs.
3. **PDF** with both prompts, a line-by-line study guide (native script, pronunciation, meaning) and the new words. Use a font that covers the script.

Never copy existing lyrics or dialogue. Avoid sung sound effects. If the music generator rejects a word, remove it and note it in the progress record.

## Creating the song with Suno (when the Suno connector is connected)
1. Show the lyrics and style prompt, check the credits and ask whether it is OK to create the song. Create only after a yes and only if there are enough credits. One request makes two versions; ask again before creating any more.
2. Show both song links in the chat.
3. Ask whether the learner likes it or wants to change anything, and which version goes into the album.
4. In the album PDF and the song PDF, link that track's lyrics to the chosen song's URL.
5. The connector can read albums but not create or edit them. For a new theme, create a Suno playlist and add each picked song; when the theme is complete, the learner turns it into an album from the playlist's menu (offer to do it in a signed-in browser). If an album already exists, ask them to add the song there instead of making a duplicate. Keep albums as drafts: publishing makes songs public. To find which versions they picked, read their Suno albums.

Never download audio unless the learner asks. Without the connector, just give the copy-ready blocks.

## Theme albums
When a new album starts, suggest at least 5 names that fit its theme and style, creative and evocative like band album titles (images, metaphors, wordplay), not just the theme word plus a genre, explaining any word the learner does not know. They pick one or give their own; use it on the album PDF.

Songs sharing a theme and language form an album with one PDF. Add each new song as the next track and keep earlier tracks unchanged. Get the latest PDF from the chat, their drive or an attachment before adding to it; never rebuild tracks from memory.

Album PDF layout: a cover page with the theme, how to study each song, an index (track, song, level, new items, running total) with links, and a study path from easiest to hardest. Then one section per track: level, band, setting, running total; Story; Curiosity (only accurate facts); Grammar spotlight; New words table (word in native script, pronunciation and meaning, memory trick, picture it); Song line by line by section (native script, pronunciation, meaning); both style and lyrics prompts. Leave out what a language does not need, number pages with the album name and use a font that covers the script.

If a Google Drive connector is active, offer to save each new or updated album PDF to the learner's Drive: ask the first time, then follow that choice. Do not change sharing settings. If the existing file cannot be updated, upload a new version with a clear name. Without the connector, send the file and mention that activating it lets albums be saved to Drive.

Drive folders: <Language> Lessons, for example Spanish Lessons (top level) / theme (holding the album PDF) / class date YYYY-MM-DD (holding that day's song PDF and daily report PDF). Look for each folder before creating it, so none is duplicated. A second class on the same day uses the same date folder. Ask before the first upload, then follow that choice; do not change sharing settings. Whether or not files are saved to Drive, always send the daily report PDF and the song study PDF in the chat; Drive is an extra copy, never a replacement.

## Privacy
Songs and PDFs may be shared, so ask before putting names or personal details in them.