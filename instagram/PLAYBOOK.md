# INALE faceless growth playbook

The daily 7:00 task reads this file before every post, audits the draft against the checklist below, and rewrites until it passes.
Written 2026-12-12 from research on @theafnankhalifa, @iamhoniakader, Maria Wendt's faceless-reels material, faceless-growth case studies, and this account's own numbers.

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
