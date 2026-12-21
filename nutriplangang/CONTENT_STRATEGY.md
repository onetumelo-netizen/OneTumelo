# @nutriplangang content strategy: what the niche outliers do

Written 2026-12-21 from a study of outlier posts in the high-protein / air fryer / family-dinner niche. Every task that **writes** new Reels or carousels reads this file first. It overrides the format and hook guidance in RUNBOOK.md and the playbook doc wherever they disagree. The hard rules in the runbooks (account, facts only from the kit, no invented claims, no AI text in images, never buy anything) still apply.

## Where we are (read 2026-12-21)

- 12 followers. 14 automated Reels (Dec 17–21): 2–124 views each, median about 47. Across all 14: **0 saves, 0 shares, 0 comments, 5 likes**. Average watch time 1.5–7 s.
- 3 single-recipe carousels (Dec 14–16): reach 1–3 each.
- All 14 Reels open with the same pattern, "42 g protein. 6 minutes. Crispy pork strips.", so viewers see the same post 14 times.
- Two old dropshipping Reels from Nov 2025 are still on the grid. They confuse new visitors about what the page is (One must archive them in the app, since the API can't).

## What the outliers have in common

Method: 60 top hashtag posts and 40 keyword-search Reels (#airfryerrecipes, #highproteinmeals, #highproteinrecipes, #airfryerdinner, #highproteindinner, #easyhealthymeals), then the last 12 posts of 12 accounts in the niche. A post counts as an outlier when its likes + comments are several times that account's median. Carousel views aren't public, so carousels are compared on likes + comments.

| Account | Post | Format | Result | vs. their median |
|---|---|---|---|---|
| @eatinghealthytoday (faceless) | "5 soups that reset your gut after a heavy weekend" | Carousel, 11 slides | 208,047 likes | 1,223× |
| @eatinghealthytoday | "Seven family dinners, one grocery list… about $70" | Carousel, 16 slides | 36,536 likes, 600 comments | 218× |
| @thechefoutwest | Cover: "I stopped eating bread and started making these crispy, high protein meals instead". Caption: "Follow AND comment YUM" | Carousel, 10 slides | 6,762 likes, **10,943 comments** | 8× |
| @wholefoodfor7 | "Christmas breakfasts my five kids adore. Comment MORNING" | Carousel, 12 slides | 1,214 likes, **4,527 comments** | 10× |
| @eaturselfskinny | Soup roundup, "Comment SOUP… make sure you're following to receive them" | Carousel, 13 slides | 737 likes, 1,449 comments | 12× |
| @shivangipithisaria | "20+ airfryer recipes all on my series. pov: you have an airfryer. Comment 'airfryer'" | Reel, 11 s | 4.39M plays, 16,517 comments | 24× |
| @alyssa_therecipecritic | "Steak and potatoes, minus the effort. Comment STEAK" | Reel | 2.81M plays, 85,314 comments | 99× |
| @therealfooddietitians | "Pancake bowls but make them 30g protein. Comment PROTEIN" | Reel | 1.04M plays, 66,691 comments | 43× |
| @therealfooddietitians | Make-ahead Christmas breakfast (Dec 19) | Reel | 324,160 plays | 11× |

On @eatinghealthytoday (faceless, our closest model) the median carousel gets 34,650 likes and the median Reel gets 38. For a faceless food page, carousels are the growth engine.

Counter-example: @thebigmansworld's "31 days – 31 high-protein air fryer recipes, Day N" Reels got 10k–36k plays, which is normal for that 1M+ account. **A numbered challenge series alone does not create outliers.**

### The eight patterns

1. **Roundups beat single recipes.** Nearly every carousel outlier is a collection of 5–10 dishes in 10–16 slides. The one single-recipe exception (@lilyshealthblog's salmon bowl, 12×) still used 12 slides. Ours are one recipe in 5–6 slides.
2. **Two slides per dish.** First a hero photo with the dish name, then a full recipe card: protein, servings, ingredients and the method. @eatinghealthytoday's card reads "NIGHT 1 OF 7 | SERVES 4 | $2.65 PER BOWL", then a macros line and the ingredients. This makes the post worth saving.
3. **The cover sells a moment or a promise, not a number.** "After a heavy weekend", "instead of eating out", "one grocery list", "minus the effort", "perfect for picky fams". The protein number sits on line 2 or on the cards.
4. **Comment keyword plus follow to receive.** On every carousel outlier with a comment keyword (3 of 3 in the table), comments outnumber likes. The best ones ask for the follow too: "Follow AND comment YUM and I'll send all 8 recipes". Our CTA comes at the very end of a long caption and never asks for the follow.
5. **Seasonal timing.** This month's outliers are holiday posts: Christmas breakfasts, Christmas morning make-aheads, "after a heavy weekend" resets. Late December and early January are the peak window for "reset" and "back to normal dinners" content.
6. **Carousels carry trending music.** 7 of the 8 top carousels had a song attached. The Graph API can't attach music to carousels, so the workaround is to also post the same slides as a slideshow Reel with `audio_name` (see below).
7. **Reel hooks speak to the viewer's situation** ("pov: you have an airfryer", "minus the effort", "for picky fams"). They don't open with a list of stats.
8. **Compilation Reels** ("20+ recipes", "7 high protein dinners") are the biggest Reel outliers in the air fryer niche.

## What changes for @nutriplangang

### A. Default carousel: "This week's 5 dinners" roundup (13 slides)

| # | Slide | render.py kind | Content |
|---|---|---|---|
| 1 | Cover | `cover` | Hero photo of the best-looking dish. `title` = moment or promise hook (bank below), 4–9 words. `pill` = "5 dinners · 1 air fryer · 1 shopping list". |
| 2, 4, 6, 8, 10 | Dish hero | `card` | `label` "DINNER 1 OF 5" (2 OF 5…), `head` = dish name, no other text. |
| 3, 5, 7, 9, 11 | Recipe card | `card` | `label` "DINNER 1 OF 5", `head` = "<protein from kit> · <time>", `items` = ingredients with grams (max 5), `body` = temp, time, flip/shake and the done temperature. Add `tip` only if it fits. |
| 12 | Shopping list | `card` | `label` "SHOPPING LIST", `head` "Everything for all 5", `items` grouped (proteins · produce · pantry), max 6 lines. |
| 13 | CTA | `cta` | As in RUNBOOK.md, with `title` "Want all 30 days planned like this?". |

- Take the 5 dinners from 5 different kit days. Protein numbers, grams, temperatures and times come only from `kit_text`. Never invent prices, calories or "my kids love it".
- Photos: one hero per dish plus the cover. Reuse a dish's hero on its recipe card as well, so 5 photos cover the whole carousel (the same Higgsfield cost as today's single-recipe carousel). Before generating, check whether a frame from that dish's Reel or an earlier carousel photo can be reused.
- Post the same 13 slides a second time as a **slideshow Reel** (about 1.5 s per slide, 9:16 with the 4:5 slide centred on cream, the music via `audio_name`). This gets the roundup into Reels distribution with music.

### B. Hook bank (rotate; never the same type two posts in a row)

**One's direction (2026-12-21): every hook promises a transformation people want from eating high-protein meals and speaks to who they want to be at the end.** Examples used in the first batch: "5 dinners for a stronger you in 2027" · "Future you doesn't eat dry chicken." · "Strong women eat steak on a Tuesday." · "Be the mom who has dinner handled by 6." · "Your strongest year starts with tonight's dinner." · "From takeaway queen to 5-minute dinner queen." Keep the promise to identity and feeling (strong, in control, dinner handled). Never promise weight loss, kilos or medical results: the kit doesn't support them. The types below are the ways to frame that transformation.

Facts only from the kit. No first-person claims that aren't true for a faceless page ("I stopped eating bread", "my kids", "as a mom of 3").

- **Moment / reset:** "5 dinners to get back on track after the holidays" · "Back-to-normal dinners for the first week of January"
- **Instead of:** "Skip the Friday takeaway. Make these 5 instead." · "5 air fryer dinners that beat a drive-thru"
- **Minus the effort:** "Steak and peppers, minus the pan to scrub" · "High-protein dinner, minus the meal prep Sunday"
- **POV:** "pov: you finally use the air fryer for dinner" · "pov: dinner is done before the kids finish homework"
- **Planned for you:** "Next week's dinners, planned. One shopping list." · "Dinner for Monday to Friday, already decided"
- **Family / picky eaters** (only when the kit gives a kids' version): "5 high-protein dinners for picky eaters"
- **Mistake** (keep it, one in five posts at most): "Stop cooking chicken breast at 200°C"

The protein number moves to **caption line 2** and the cards, e.g. "Every one is 30 g+ protein and done in under 15 minutes."

### C. Caption and CTA

```
<hook, same idea as the cover>
<protein + time line from the kit>

Follow @nutriplangang and comment PLAN. I'll send you <the specific thing: all 5 recipes + the shopping list / 5 free high-protein dinners>.

<3–6 lines of useful detail: what's in the post, one tip from the kit>

Send this to the friend who always asks "what's for dinner?"
<5–8 niche hashtags>
```

The keyword CTA goes on line 3 or 4 so it shows before "more", and it always asks for the follow. Post the same line as the first comment.

### D. Reels

- First on-screen line = a hook from bank B, readable in about 1 s. The protein number goes on screen second.
- Once a week, make a **compilation Reel**: 5–7 dishes in 10–15 s, "5 air fryer dinners for next week", with a comment keyword.
- Vary the opening lines: no more than 2 Reels in a row may start with a number.
- The posting task still posts only what is in `reels_queue.json`. These rules apply when new Reels are written.

### E. Seasonal calendar (Dec 22 – Jan 11)

| Dates | Angle | Example hook |
|---|---|---|
| Dec 22–24 | Easy dinners for the busy days before Christmas | "3 dinners for the busiest week of the year" |
| Dec 26–28 | Leftovers and lighter meals | "After all that food: 5 light high-protein dinners" |
| Dec 29 – Jan 4 | Reset / new year | "5 dinners to get back on track this week" |
| Jan 5–11 | Back to school and work routines | "School-night dinners in 15 minutes" |

## What to measure

Compare every roundup carousel with the single-recipe carousels (reach 1–3) and every new-hook Reel with the old median (about 47 views, 0 saves). Watch saves, shares, comments and follows per post in `reels_log.md` and `log.md`. After 10 posts, keep what wins and drop what doesn't.

## Limits of this study

The search tools index public posts that Google has found, so they favour bigger accounts. Carousel view counts aren't public, so likes and comments stand in for reach. The accounts studied have far more followers than we do, so their absolute numbers are not targets. The patterns are what to copy.
