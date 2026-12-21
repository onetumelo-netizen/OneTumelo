# @nutriplangang Reels runbook

Reels post three times a day at 11:47, 17:47 and 20:47 Europe/Berlin. The 7:00 carousel task (RUNBOOK.md) was paused on 2026-12-16 at One's request.

Files in this folder:
- `reels_queue.json`: one entry per Reel. `post_at` is Europe/Berlin time. `video_url` is the finished MP4 (9:16, music already mixed in, on-screen text burned in). `status` is `ready` or `posted`.
- `reels_log.md`: one line per published Reel.

**Writing new Reels for the queue:** first read `CONTENT_STRATEGY.md` (sections B, D and E): open with a situation hook, not a protein number; no more than 2 Reels in a row may start with a number; make one compilation Reel a week; follow the seasonal calendar. The posting steps below don't change: they post only what is in the queue, exactly as written.

## Hard rules

1. **Account.** Every Instagram call goes through Composio with `account="nutriplangang"` (IG user id `30021319927474522`). Never touch @onetumelodreamchaser. If a response shows another username, stop and publish nothing.
2. **Post only what is in the queue.** Do not edit the video or rewrite the caption. Do not generate anything and do not spend Higgsfield credits. Never buy, top up or upgrade anything, and never open pricing or plans.
3. **Never reply to comments.** Only list PLAN comments so One can send the free kit.

## Each run

1. Pick the Reel: the entry with `status` "ready" and the earliest `post_at` that is no more than 30 minutes in the future of now (Europe/Berlin). If none is due, stop quietly. If there are no `ready` entries left at all, notify One once per day (only on the 11:47 run): "The @nutriplangang Reels queue is empty. Ask Claude to make more Reels or pause this task."
2. Duplicate check: `INSTAGRAM_GET_IG_USER_MEDIA` (ig_user_id "me", limit 10, fields id,caption,timestamp,permalink,media_product_type,username). If a post from the last 20 hours starts with the same first caption line, mark the entry `posted` with that permalink and stop.
3. Confirm the video URL answers HTTP 200 (a HEAD request in COMPOSIO_REMOTE_WORKBENCH).
4. `INSTAGRAM_POST_IG_USER_MEDIA`: ig_user_id 30021319927474522, media_type "REELS", video_url, caption, share_to_feed true, audio_name from the entry, thumb_offset 1000.
5. `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` with the container id (max_wait_seconds 240). If it is still processing, poll `INSTAGRAM_GET_POST_STATUS` every ~10 s for up to 3 minutes, then publish once FINISHED.
6. Get the permalink with `INSTAGRAM_GET_IG_MEDIA` (fields id,permalink,username).
7. Set the entry's `status` to "posted", add `permalink` and `media_id`, append `| post_at | id | title | permalink |` to `reels_log.md`, commit and push to main.
8. Read comments on @nutriplangang media from the last 3 days (`INSTAGRAM_GET_IG_MEDIA_COMMENTS`). List every comment containing PLAN (case-insensitive) from someone other than nutriplangang, with username.
9. Notify One with one short message: Reel title, permalink, Reels left in the queue, and the PLAN usernames waiting for the free kit.

If any step fails after one retry, publish nothing partial, say which step failed and the error, and notify One.
