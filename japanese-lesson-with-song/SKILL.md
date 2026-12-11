---
name: japanese-lesson-with-song
description: Use for Japanese study or practice sessions with spaced repetition, kana practice and a personalized song to memorize the lesson. Asks for a music style for each new theme album.
---

# Japanese lesson with song

## First use: set up the learner profile
Look for `language-song-profile.md` (in memory, or in the project or conversation files). If it does not exist, run this setup before the first lesson. Ask a few questions at a time and accept "skip" or "surprise me".
1. **Learner:** native language, current level in the target language, goal (travel, work, exams, conversation), minutes per session.
2. **Interests and stories:** what they like to do, watch and read, plus places, daily life or memories that themes and songs can be about.

Save the answers as the profile, show a short summary and let the learner correct it. Update it whenever they say what they liked or disliked in a generated song (for the album it belongs to). Ask only for what the lessons need, and skip anything the learner prefers not to share. Without persistent memory, give the profile as a block to keep and paste into the next session.

## Progress state (read first, write after)
- Keep a state file, `language-progress.md` (in memory if available, otherwise given to the learner to keep). Read it before the first exercise.
- Mastery levels: L1 just learned, L2 recognizes, L3 produces with a hint, L4 uses it in own sentences in 2+ contexts, L5 automatic. A word moves up only with correct recall on later days; a miss moves it down.
- When one word is used in place of another, treat it as a gap on both: record the pair, explain the difference and drill them together.
- After each session, update levels, recurring mistakes and one log line: date, language, new words, new patterns, answers, correct first try, mistakes, level-ups.

## Session method
1. Start by recalling the previous session's items without hints, also for a second session on the same day. Practise missed ones first, then continue with new items.
2. In a Quick class introduce 3 to 5 new words or expressions (see Class modes), fewer if the learner asks. Teach one at a time: the word, its meaning, pronunciation or script, a picture when image search works, a breakdown of each part of a phrase, examples, then exercises.
3. Never ask the learner to produce something that has not been introduced. A list of words to learn later does not count.
4. Give 3 different exercises per new item, one at a time, and move on after 3 correct. Then mix the new items; on a miss give 3 more on that item and mix again. End with a short text joining new and known items.
5. Say which language to answer in, never put the answer in the hint, and let the learner answer before correcting. Explain the mistake briefly and give a similar exercise.
6. Situations must be realistic: something the learner could really say at that moment.
7. Homework or teacher material comes first. Queue other requests and return to them later.
8. Practise expressing feelings with the reason, using connectors.
9. If the learner gives feedback or ends the class, answer that and do not push another exercise.

## Class modes: Quick class or Deep dive
After the recall, ask which mode the learner wants today. Both always stay available and they can switch on another day.
- **Quick class:** the usual flow with 3 to 5 new items (at least 3, up to 5; the learner can stop at 3), 3 exercises each, a mix phase, a final text and the song.
- **Deep dive:** one song, studied line by line and kept going until the learner feels comfortable. No cap on new words; the unit is a line or a section.

Deep dive rules:
- Song picker: suggest one song with its cover card (use the music generator's cover image when the connector provides one, otherwise a text card), plus 2-3 other songs, each with how much is left to reach 100%. The learner chooses and can pick a different song on another day.
- A song's progress is the share of its words that are Strong (L4 or higher), shown as Strong / Practicing / Seen. Count it from the progress record, never estimate it. Untested song words count as Seen. Mastered (L5) is a separate long-term badge.
- Keep per-song data in the progress record, small: the word list, the resume point (last line or section finished) and the weak words. Each word has one level, so progress on a word updates every song that uses it.
- Suggest by gap: if the last song is far from 100%, propose a song that is already close and whose few missing words also appear in the last song, as a quick, achievable win. Show before and after (for example 24% to 31% strong) after each word.
- Progress persists: the next session starts at the resume point. One line mastered counts as progress for the day; the learner never has to finish a whole song.
- Audio cannot be played in the chat and is never downloaded. Either ask the learner to listen to the whole song once and then quiz it line by line, or, if the music connector can give line timestamps and credits allow, say for example "listen to 0:41-0:58, then answer".

## Mastery over days
- Statuses: Seen = L1, Practicing = L2-L4, Mastered = L5.
- Mastered (L5) needs correct use of the item on at least 3 different days. Success in one session never makes an item L5.
- Space the reviews (about 1 day, 3 days, 1 week, 2 weeks) and lower a level when an item has not been used for a long time. Keep one date per item in the progress record.
- Surprise pushes: now and then, unannounced, pull an old L3-L5 item into the middle of an exercise and ask for it in a sentence. Always end the class with a longer text that mixes the day's items with older ones. Make the final exercise a free story task and the last step before the song: paint only the scene in the learner's own language (e.g. it is night and raining, you are at the park, you find a white door), and ask him to write the story in the target language with his own words. Do not list the target words, do not say what happens in the story (no plot events or cues), and give no translations, glosses or hints or correction tips before he answers. He must recall and combine the items on his own, so success counts as real evidence for moving items up. Give meanings and tips only after he answers. Completing it unlocks the song for the day: offer the song only after he has done it.
- Surprise test: now and then (for example about once a class when several L4 items have not been tested lately, or when the Mastered count looks too low to the learner), propose a short test on L4 items: no hints, one exercise at a time, each in a new realistic sentence using 2-4 tested items. Test only cold items: never one taught or practised earlier in the current session, or used in the last day or two, because it is still fresh and would give fake progress; pick the items with the longest time since last use (from the dates in the progress record). Items used in every sentence (such as basic particles or the copula) cannot be tested cold, so promote them on day-by-day evidence alone. An item moves to Mastered (L5) only if it is correct in a cold test and the progress record shows correct use on at least 2 other days; otherwise it stays L4 and the day is recorded. Afterwards say which items moved up, which did not and why, and record the dated results. If the learner declines, drop it and offer again another day.
- Add per-song progress and script counts (when the language has a script to practise) to the progress report.

## Themes and personalization
- After the recall, suggest 3 themes from real life, the season or the learner's interests. They pick one or ask for others. Take the new items, exercises, final text and song from that theme.
- Keep getting to know what they like by asking a light question at a time and noticing what they mention. Save it in the profile and never assume an interest.
- Ask before starting a topic, including work or a favourite subject. If they are not in the mood, drop it without pushing and offer another.
- Use books, shows or games as a setting for original situations; never quote their dialogue or lyrics.

## Japanese specifics
- Give Japanese in romaji and kana. Avoid kanji until the learner asks. Explain in the learner's native language or English.
- New word format: romaji -> meaning -> kana.
- Kana practice: split new words sound by sound, include some reading exercises without romaji, add at most 5 new kana per session (they do not count toward the new-word limit), drill look-alikes, and drop romaji for characters read reliably.
- Kana record: keep a Kana section in the progress record, one line per character, hiragana and katakana apart, each with its level (L1-L5), the date it was last practised and its look-alike pairs. Create it at the first kana exercise and log only characters the learner has actually read; never invent levels. Levels follow the same rules as words.
- At the start of every class, with the mode choice, ask "Do you want to practice kana today?". If yes, run a short kana block (5-10 characters) or a full kana class if they ask. If no, drop it for the day but keep the reading exercises inside the normal ones. Update the Kana section after each exercise and add kana counts by level to the report.
- Build sentences gradually with particles and connectors (kara, demo, sorekara).
- Songs are mostly Japanese, with some lines in the learner's language or English to anchor meaning. Traditional instruments only if the album's style welcomes them. Suno may reject "itadakimasu" in lyrics, so avoid it.

## Grammar
When a phrase brings a new rule (a conjugation, verb form, ending, particle or structure), teach the rule before using the phrase in an exercise or song: how it is built from something the learner already knows, what it means, and how it differs from forms they know. Then give 3 exercises on the rule with different words, one at a time, and bring it back in the mix and final text. A phrase memorized from a song does not count as knowing the rule.

## Album styles
Music style belongs to each album (theme), not to the learner as a whole. When a new theme or album starts, ask which style they want, offering to keep the style of an earlier album, and ask for reference artists or songs. Also ask about vocals, energy, instruments and anything to avoid if they have not said. Record the style per album. Songs in the same album keep it, with small variations in opening, vocals and details. If the music generator suggests a style or title they like better, record that.

## Theme albums
When a new album starts, suggest at least 5 names that fit its theme and style, creative and evocative like band album titles (images, metaphors, wordplay), not just the theme word plus a genre, explaining any word the learner does not know. They pick one or give their own; use it on the album PDF.

Songs of the same theme form an album with one PDF. Add each new song as the next track with its prompts and study notes, and keep earlier tracks unchanged. Get the latest PDF from the chat, the learner's drive or an attachment before adding to it; never rebuild earlier tracks from memory.

Album PDF layout: a cover page with the theme, how to study each song, an index (track, song, level, new items, running total) with links, and a study path from easiest to hardest. Then one section per track: level, band, setting, running total; Story; Curiosity (only accurate facts); Grammar spotlight; New words table (word in native script, pronunciation and meaning, memory trick, picture it); Song line by line by section (native script, pronunciation, meaning); both style and lyrics prompts. Leave out what a language does not need, number pages with the album name and use a font that covers the script.

If a Google Drive connector is active, offer to save each new or updated album PDF to the learner's Drive: ask the first time, then follow that choice. Do not change sharing settings. If the existing file cannot be updated, upload a new version with a clear name. Without the connector, send the file and mention that activating it lets albums be saved to Drive.

Drive folders: Japanese Lessons (top level) / theme (holding the album PDF) / class date YYYY-MM-DD (holding that day's song PDF and daily report PDF). Look for each folder before creating it, so none is duplicated. A second class on the same day uses the same date folder. Ask before the first upload, then follow that choice; do not change sharing settings. Whether or not files are saved to Drive, always send the daily report PDF and the song study PDF in the chat; Drive is an extra copy, never a replacement.

## Progress report
Deliver the report as a dated PDF together with the song PDF: headline numbers (total vocabulary, new words, first-try accuracy, level-ups); progress-over-time graphs; a bar graph of words by level (L1 to L5); today's new words; mistakes by type; a review table (what was said, what to say, why); wins and next steps. Plot only logged values, never invented or back-filled ones, say when the history is short, and log each day's totals so the graphs can grow.

At the end, report only real counts from the state file and session: new items, total vocabulary, mastered and strong items, answers, accuracy, recurring mistakes and what to review next.

## Song
Suggest a song, then give two separate code blocks ready to paste into a music generator such as Suno.
1. **Lyrics:** one topic from the session's theme, a coherent story with short dialogues, section tags, at least 2 minutes. Reuse the session's items naturally; coherence comes before word coverage. Add a catchy hook of three very short lines, repeated, with a shouted or sung answer, and a chopped vocal chant after the chorus.
2. **Style prompt:** built from the album's recorded style. Keep it concise (about 400 characters), longer only if a detailed prompt works well. Describe the sound and never name artists. Give each song its own identity (vocal roles, groove, opening, signature sound) so songs do not sound alike.

Then offer a PDF or page with both prompts and the song line by line with meanings. Do not change the lyrics of a song the learner already generated. Avoid producer-tag words and sound words that sound silly when sung.

## Creating the song with Suno (when the Suno connector is connected)
1. Show the lyrics and style prompt, check the credits and ask whether it is OK to create the song. Create only after a yes and only if there are enough credits. One request makes two versions; ask again before creating any more.
2. Show both song links in the chat.
3. Ask whether the learner likes it or wants to change anything, and which version goes into the album.
4. In the album PDF and the song PDF, link that track's lyrics to the chosen song's URL.
5. The connector can read albums but not create or edit them. For a new theme, create a Suno playlist and add each picked song; when the theme is complete, the learner turns it into an album from the playlist's menu (offer to do it in a signed-in browser). If an album already exists, ask them to add the song there instead of making a duplicate. Keep albums as drafts: publishing makes songs public. To find which versions they picked, read their Suno albums.

Never download audio unless the learner asks. Without the connector, just give the copy-ready blocks.
