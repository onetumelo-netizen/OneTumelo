# @nutriplangang daily post runbook

One carousel a day at 7:00 Europe/Berlin on **@nutriplangang** (faceless, high-protein air fryer dinners for busy moms). It sells the *30-Day Air Fryer High Protein Challenge* (by One Tumelo). The playbook is at https://claude.ai/artifact/CNrudWpu2oADKx1HdxB9ia.

Files in this folder:
- `queue.json`: one entry per date. `status` is `ready` (slides and caption are written; photos are URLs) or `to_generate` (you write them from `kit_text`).
- `render.py`: typesets the slides (1080×1350, 4:5). Call `render(slides, outdir, prefix)`. Each slide's `photo` must be a local file path.
- `log.md`: one line per published post.

## Hard rules

1. **Account.** Every Instagram call goes through Composio with `account="nutriplangang"` (IG user id `30021319927474522`). Never touch @onetumelodreamchaser. If a response shows another username, stop and publish nothing.
2. **Never buy anything.** Do not buy Higgsfield credits, upgrade, top up or open pricing (never call SHOW_PLANS_AND_CREDITS). Before generating, call `HIGGSFIELD_MCP_BALANCE`. If credits are below 40, generate nothing, publish nothing that day, and notify One: "Higgsfield credits are low (N left). The queue is paused; nothing was bought."
3. **Facts only from the kit.** Every gram, temperature, time and protein number comes from `kit_text`. Never invent protein numbers, calories, testimonials or claims about "my kids". If the kit gives no protein figure, leave protein out.
4. **No text in AI images.** Higgsfield makes photos only. All words are set by `render.py`.

## Generating a `to_generate` entry

### a) Write the slides (5–6) as JSON in the shape `render.py` expects

- **cover**: `{"kind":"cover","photo":…,"kicker":"DAY {n} OF 30  ·  AIR FRYER","title":"<hook, 4–9 words>","pill":"<protein / time fact from kit>"}`. The hook follows the playbook hook bank: a protein number, a time, a family angle, or a mistake to avoid. Use a different hook type from the previous 2 days in `log.md`.
- **card** "YOU NEED": `head` plus 3–6 `items` (ingredients with grams).
- **card** steps (1–2 slides): `label` like "STEP 1", a short `head` (e.g. "200°C  ·  9 min"), a `body` of 1–2 sentences, and an optional `tip` (the kit's common mistake or pro tip).
- **card** "SERVE IT TWO WAYS": kids' version plus adult version (serving ideas only, no new facts).
- **cta**: `{"kind":"cta","kicker":"THIS WAS DAY {n} OF 30","title":"30 days of high-protein air fryer dinners, planned for you","bullets":["A new recipe or skill each day, 10–25 min","Printable planner, wall chart + tracker","A4 + US Letter PDF, instant download"],"cta":"Comment PLAN for the link","page":[n, week, "<kit day title>", "<kit DO THIS TODAY text, max 160 chars>", "<N min>"]}`.

Keep the text short. `render.py` raises an error if a card's text takes more than about 58% of the slide; shorten it and re-render.

For non-recipe days (27 and 30, batch cooking), make it a "plan-for-you" carousel: steps of the routine, same slide kinds.

### b) Photos: 5 with `HIGGSFIELD_MCP_GENERATE_IMAGE_BATCH`

Settings: model `gpt_image_2`, `aspect_ratio` "3:4", `quality` "high", `resolution` "2k", `use_unlim` false (about 7 credits each). Then use `HIGGSFIELD_MCP_JOBS_WAIT` (at most 8 jobs run at once).

Shots: (1) the finished dish in a shallow cream bowl at 45°, with calm empty background in the top third; (2) an overhead flat lay of the raw ingredients; (3) a woman's hands only, cream knit sleeves, doing the key step; (4) overhead into a matte black square air fryer basket, single layer; (5) a family table: a child's plate (hand only, no face) next to an adult bowl.

Add this style tail to every prompt: "Editorial food photography for a premium cookbook, full-frame camera, 50mm lens, soft natural window light from the left, gentle shadows, true-to-life colors, real textures and small natural imperfections, matte cream stoneware, terracotta linen napkin, pale oak table, shallow depth of field. No text, no letters, no numbers, no logos, no labels, no packaging, no faces. Not glossy, not oversaturated, not CGI."

### c) Render and check (in COMPOSIO_REMOTE_WORKBENCH)

The Higgsfield CDN may be blocked from your own shell, so do downloading, rendering and uploading inside the Composio workbench:

1. Download `render.py` from `https://raw.githubusercontent.com/onetumelo-netizen/onetumelo/main/nutriplangang/render.py` and `exec` it.
2. Download each photo `result_url` to `/mnt/files/np/daily/<date>/pN.png`, set the slides' `photo` paths, and call `render(...)`.
3. Upload each slide with `upload_local_file` and keep each `s3key`.
4. Check the cover: render a small contact sheet and confirm with `smart_file_extract` (or by reading the slide text you wrote) that no text runs off the slide.

## Lead magnet (free cheat sheet)

`FREEBIE_LINK: PENDING`

The free "Air fryer protein cheat sheet" (one printable page: temp, time, turn and done temperature for 15 kit foods) sits one step before the paid challenge. Cold viewers get the freebie; the freebie's footer sells the 30 days. Its keyword is **TEMPS**.
- While `FREEBIE_LINK` is `PENDING`, use the PLAN-only CTA lines below and never mention the cheat sheet.
- Once One replaces `PENDING` with a live link, use the TEMPS CTA lines. PLAN still works for anyone who wants the paid challenge.

## Caption template

```
<line 1: hook + the dish's searchable name, under 125 characters, e.g. "Air fryer turkey meatballs: 8 juicy ones, 9 minutes, zero pans.">

<1–2 lines: protein/time fact from the kit + why it works>

<ingredients on one line, separated by " · ">
→ <temp, time, flip/shake, done temperature>

<the kit's common mistake as a one-line tip>

<CTA line (see below)>
<save prompt naming a moment + send prompt naming a person, e.g. "Save it for Thursday night. Send it to the mom who always asks what's for dinner.">

<keyword line: one plain sentence a mom would type into Instagram search, e.g. "Easy high-protein air fryer dinner for busy moms and picky kids.">

<exactly 5 hashtags>
```

**CTA line:**
- `FREEBIE_LINK` pending: `Day {n} of the 30-Day Air Fryer High Protein Challenge. Comment PLAN and I'll send you the link 💌`
- `FREEBIE_LINK` live: `Want every temp and time on one free page? Comment TEMPS and I'll send you my air fryer protein cheat sheet 💌 (Day {n} of the 30-Day Challenge: comment PLAN for all 30.)`

**Instagram search (it now ranks on words, not hashtags):**
- The dish's plain name ("air fryer salmon", "high protein chicken breast") goes in caption line 1 and in the cover title or kicker when it fits.
- Instagram allows at most **5 hashtags** per post (since December 2025). Use 3 niche tags about the dish or format plus 2 audience tags. Rotate the audience tags; don't repeat the same 5 two days running. Examples: niche `#airfryersalmon #turkeymeatballs #highproteindinner #airfryerrecipes #proteinmealprep`; audience `#mealprepformoms #familydinnerideas #busymomlife #kidfriendlymeals #easyweeknightdinner`.

**Save and share prompts:** saves and sends push a post to people who don't follow you. Each caption gets one save prompt naming a moment (Sunday prep, a busy Thursday, the next grocery run) and one send prompt naming a person (the mom who always asks what's for dinner, your gym friend, your partner who cooks). Don't reuse yesterday's wording (check `log.md`'s permalink caption).

Under 2,200 characters. Every fact still comes from the kit.

## Publishing

1. Duplicate check: `INSTAGRAM_GET_IG_USER_MEDIA` (me, limit 5). If a post from the last 20 hours starts with the same first line, stop.
2. `INSTAGRAM_CREATE_CAROUSEL_CONTAINER` (ig_user_id 30021319927474522, `child_image_files` = slides in order, `image/jpeg`, with their s3keys, plus the caption). (Planned, not yet active: per-slide alt text via `INSTAGRAM_POST_IG_USER_MEDIA` children. It needs the scheduled task's prompt updated first.)
3. `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` (max_wait_seconds 120).
4. `INSTAGRAM_POST_IG_MEDIA_COMMENTS` on the new post:
   - `FREEBIE_LINK` pending: "Want the other 29 days? Comment PLAN 👇"
   - `FREEBIE_LINK` live: "Free cheat sheet with every temp and time: comment TEMPS 👇 All 30 days: comment PLAN"
5. Append to `log.md`: `| date | kit day | hook | hook type | permalink |`. Set the queue entry's `status` to `posted` and add its permalink. Commit and push to main.
