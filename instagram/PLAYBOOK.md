# INALE faceless growth playbook

## Story-first strategy (2026-12-22) - overrides everything below

One approved a full change of strategy after 2 weeks of parenting-tip posts got almost no reach or engagement (outlier research: the "INALE story-first Instagram strategy" doc). The account now tells **The Story of Inale** itself, as a nightly narrated series in parts.

- **Content:** `instagram/series/inale/series.json` holds every part: date, on-screen hook, narration segments (the book's own words plus hooks and cliffhangers), reel clips, carousel pages, caption, music, narration URL. The daily task posts exactly what is there. Never invent story events, facts or quotes.
- **Reels = One's animations only** (`instagram/series/inale/anim/`), with the AI narrator (Higgsfield, ElevenLabs engine, voice "Naomi") and burned-in captions: `python3 instagram/tools/make_story_reel.py`. A part with no clips gets no reel.
- **Carousels = pictures only** (book art and One's stills in `instagram/series/inale/art/`), as 8 storybook pages: `python3 instagram/tools/make_story_carousel.py`.
- **Every part:** opens on a hook (the story, never advice), keeps one open loop every 10-15 s, ends on a cliffhanger and "Part N+1, tomorrow night". Caption ends with a one-tap prediction question about the story plus a send line for a specific person.
- **Posting time:** every evening (bedtime), 18:47 Europe/Berlin = 19:47 Botswana.
- **Judge it:** after the 5 parts, compare reach and views per reel with December's median (under 5), plus follows and Part 2 viewers vs Part 1.

---


The daily 7:00 task reads this file before every post, audits the draft against the checklist below, and rewrites until it passes.
Written 2026-12-12 from research on @theafnankhalifa, @iamhoniakader, Maria Wendt's faceless-reels material, faceless-growth case studies, and this account's own numbers.

## Niche realignment (2026-12-14) — overrides the audience guidance below

One confirmed the niche: **a children's bedtime story book for kids aged 5–10**. The profile and grid were speaking to climate, STEM parenting and teens at once, so viewers could not tell what following gets them (28 days to 14 Dec: 14 accounts reached, 1 profile visit, 1 link tap, 0 follows). Full research: the "INALE Instagram profile and strategy realignment" doc.

- **Audience for every post:** parents of children aged 5–10, at the bedtime moment. No teen-targeted posts, no financial literacy, no startups. Teen posts day24, day15, day12 and the startup post day22 were removed from the schedule.
- **Positioning line:** "bedtime stories that grow curious kids". Inale's questions, her village and the sun are the curiosity angle; the story comes first, the lesson second.
- **On-screen hook:** speak to tonight's bedtime, not to parenting in general. Examples: "Tonight's story: a girl with no electricity and one big question" · "Your 6-year-old will ask you this after tonight's story" · "A 60-second bedtime story about Inale and the sun". Every hook-bank type below still applies, rewritten for the bedtime moment.
- **Caption line 1 on reframed parent posts (day10, day05):** tie the skill to story time (e.g. "After tonight's story, try this with your quiet child"). One's middle text stays unchanged.
- **CTA set:** a one-emoji question about the story ("Does your child want part 2 tomorrow? Comment 🌙"); a save prompt on carousels ("Save this for tonight's story time"); the STORY/BOOK keyword only when its link is live in dm-freebies.md.
- **Hashtags (3–5 plus #InaleInstituteLabs):** #bedtimestories #bedtimestory #kidsbooks #picturebooks #storytime #readaloud #africankidlit. Drop STEM, teen, leadership and general parenting tags.
- **Benchmarks (read 2026-12-14):** @learn_englishwithjamie 386,604 followers, faceless narrated "Short Stories in Slow English", 5,571–12,945 views per story; @baby.englishwithmia 227,375, fables 5,726–26,068; @maistorybooklibrary 639,392, picture-book picks 19,772–49,556; @getclassmonitor "Comment STORY to unlock the free printable" 213 comments on 923 views. The story itself is the content, in a named series.
- **Weekly re-audit queries** (replace the parenting ones): "bedtime story for kids", "picture book read aloud", "kids bedtime stories".

## What the research showed

**The three creators the brief names are all face-on personal brands.** The face doesn't carry over to a faceless page. What does carry over is how they write hooks, captions and calls to action.

| Creator | Recent reels (12 most recent, pulled 2026-12-12) | What drives it |
|---|---|---|
| Afnan Khalifa | 294k – 5.4M plays each | One bold, emotional or contrarian line, with the story told in the video. Captions are often 2–6 words ("All the above"). **Keyword-comment CTAs explode comments**: "Comment 'event'…" got 6,203 comments on 810k plays. A giveaway ("Comment 'Rolex' + tag 2 friends + share") got 10,646. |
| Honia Kader | 32k – 196k plays | **Transformation stories** win: "imagine telling me in 2023 that this would be my life…" (196k), "grew up with a single mom… no money to old money" (114k). **Curiosity numbers**: "Most people skip number ten." Keyword CTAs: "Comment SALE" got 300 comments on 86k plays. |
| Maria Wendt | Reels could not be pulled (handle not found by the data tool) | She sells a "Faceless Reels Content Toolkit" (365 faceless reel ideas). Her faceless method: aesthetic B-roll, a **text-on-screen hook**, the lesson in the caption, and a **comment-keyword → DM freebie** funnel. |

**Faceless accounts that grow fast share one structure.** Reels bring discovery: they're the only format that regularly reaches non-followers. Carousels bring saves and turn profile visitors into followers. They post 5–7 days a week, use one repeatable format, and open every reel with a text hook readable in the first second.

**About "100k followers in 7 days":** this is not a repeatable formula. Accounts that do it almost always had one outlier video go viral, ran a giveaway (like Afnan's Rolex post), paid for promotion, or bought followers (which kills reach afterwards). The realistic aim is to give every single reel a real chance of becoming that outlier. Published benchmarks for faceless pages that post 5–7 times a week, mostly reels, are about 10k followers in 3–6 months.

**This account's own data (to 2026-12-11):**
- One's personal first-person reels from May–June reached 119–157 accounts.
- The best-engaged post ever is "My nine year old self would be proud" (6 likes, 5 comments). It's a personal transformation line, the same pattern as Honia's top reels.
- The automated slideshow reels (22 s of slow cross-fades, no on-screen hook) reached only 3 accounts. Instagram is not even testing them with non-followers, which points to weak early hold.
- The day02 carousel got 15 views from 4 accounts, so people who see the slides do swipe through them all.

## The formula (apply every day)

### Reel = discovery
1. **On-screen hook text from frame 0**, at most 10 words, big and bold, above the slide (`make_reel.sh` 4th argument). It must make sense with the sound off.
2. **Fast and loopable:** slide 1 holds 3 s, the rest about 2.2 s, about 16 s total. Viewers rewatch to read, and rewatching counts as watch time.
3. **Music hits at full volume from the first frame** (no slow fade-in).
4. Reel caption, first line: repeat or extend the on-screen hook.

### Hook bank (rotate the types; log which type you used)
- **Transformation / personal truth** (best on this account and on Honia's): "Nobody wrote books about girls like me. So I wrote one." / "My nine-year-old self would be proud."
- **Curiosity number:** "Most parents skip step 4. It's the one that matters."
- **Call-out:** "Stop scrolling if your child [specific behaviour]."
- **Contrarian:** "Stop telling your child to be realistic."
- **Mistake / fear:** "The question that kills a child's dream in 3 seconds."
- **Screen-time tension** (weekly re-audit 2026-12-14; 5 of the top 10 niche reels): phone/screen moments between parent and child. @lewishowes 175,201 plays, @drbeckyatgoodinside 50,955 ("You know that moment when you start to say something to your teen about their phone…"), @dr.siggie 45,644, @dr.surbhi_bhaiya_parenting 7,329, @melissajoyliving 4,219. Use only when the post's topic touches screens/feeds (e.g. day19-style media posts).
- **Ultra-short loop** (re-audit 2026-12-14; recurring in faceless/text reels): 8–13 s reels with one line of text, made to rewatch: @sweettoothteaching 7,776 plays (9 s), @randomhousekids 4,579 (8 s), @melissajoyliving 4,219 (13 s). Consider passing a shorter seconds_per_slide to make_reel.sh if 16 s reels keep stalling.
- Re-audit 2026-12-14 also saw "Send this to a parent who needs to hear it" as caption line 1 (@readingroots.uk, 2,790 plays) and a keyword CTA ("Comment 'screen'", @dr.surbhi_bhaiya_parenting, 84 comments on 7,329 plays) — keeps confirming the send-prompt and keyword-CTA rules.
- Only use facts from the post and One's real story (Jwaneng Mine energy manager, the book *The Story of Inale: The Dream Chaser*, Serowe, Botswana). Never invent numbers or results.

### Caption
- Keep it short. Line 1 is the hook. One's middle text stays as written.
- **CTA:** one specific, easy comment prompt. Prefer an **either/or or a one-word answer** ("Comment 🔥 if…", "speed reader or slow savourer?").
- **Keyword-comment CTA** (biggest comment driver in the research): "Comment BOOK to join the waitlist…". Only for keywords in `instagram/dm-freebies.md` whose link is live (not PENDING). The daily task answers every keyword comment with a public reply pointing to the link in bio.
- Also invite a **send/share** ("send this to a parent who…"), because shares drive reach to non-followers.
- **Hashtags:** 3–5 niche tags plus #InaleInstituteLabs (max 8). Big broad tags (#STEM, #science) did nothing here.

### Carousel = saves and follows
- Same caption as the reel. The slides already end with a takeaway; the caption adds "Save this for…" and "Follow for tomorrow's [skill]".

## Daily audit checklist (score each draft; must reach 9/10 before publishing, max 3 rewrite passes)

1. On-screen reel hook is at most 10 words, readable with the sound off, and specific to today's audience.
2. The hook uses a hook-bank type different from the last 2 days (unless that type clearly won in the log).
3. Caption line 1 stops the scroll on its own (no warm-up, no "Today we…").
4. It contains a curiosity gap or tension (a number, a contradiction, a promise of "the step most people skip").
5. One's middle text, facts and names are unchanged; nothing is invented.
6. The CTA ends in one easy question answerable in one word or one emoji.
7. There's a share/send prompt naming a specific person ("a parent who…", "a friend who…").
8. Hashtags: at most 8, niche-first; drop any tag that has been on 3+ logged posts with no reach gain.
9. Reel is under 20 s and music starts immediately.
10. Compared with yesterday's metrics, at least one thing changed that targets yesterday's weakest number (reach → hook/reel; comments → CTA; saves → carousel CTA; shares → send prompt).

## Weekly re-audit (every Monday run)
Pull fresh reels from faceless accounts in the niche: Firecrawl `scrapecreators` → `instagram/search-reels` with 2–3 queries like "parenting tips text on screen", "kids STEM learning", "raising readers", about 2 credits each. Keep the 10 with the most plays. Add any new hook pattern that recurs at least twice to the hook bank above, with the play counts. Note in the log what changed. Keep the spend under 20 credits.
