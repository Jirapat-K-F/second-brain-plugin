---
name: pick-topics
description: Research and rank the next episode ideas for the user's Thai YouTube Shorts series วิทย์ของของใช้ (science inside everyday products, 2D stickman) and store 5 product candidates in the Second Brain vault - using what the channel has done so far, real audience numbers (views, % viewed, comments), Shopee demand, season and how easy the science is to animate. Use whenever the user asks what the next episode should be, wants product or topic ideas for the series, asks "EP ต่อไปทำอะไรดี", or when plan-episode calls it. Works in Claude Code and in Cowork (phone).
---

# pick-topics

Gives the user 5 ranked product candidates for the next episode. The ranking rests on evidence: what the channel already learned, what the audience did, and what sells. Saves them in the vault.

## Where things are
- **Vault:** Claude Code `D:\MySecondBrain`. Cowork: `$HOME/mnt/MySecondBrain` via `device_bash`.
  - Project note: `40-Projects/science-of-everyday-things.md`.
  - Research: `20-Research/`.
- **YouTube work folder (on the laptop):** Claude Code `C:\Users\jirap\Desktop\Personal\vdo\science-of-things`. Cowork: `$HOME/mnt/vdo/science-of-things`.
  - `CLAUDE.md` has the episode rules.
  - `product/<ep>/review/score-log.md` has predicted GRS scores plus real numbers.
- **Laptop unreachable** (no mounts in Cowork, `device_bash` fails): don't stop. Do the web research, then follow "Offline" at the end.

## Steps
1. **Learn what we know** (vault first, as the `research` skill does):
   - **Project note:**
     - `## Key decisions` (style rules, link policy: EP1-3 have no affiliate link)
     - the "First 10 episodes" list (the starting pool)
     - `## Posted episodes` (real numbers, if any)
     - `## Log`
   - **Research notes:** `shopee-thailand-top-products-for-shorts`, `thai-affiliate-options-short-video`, `youtube-channel-thailand-2026`, plus any `episode-candidates-*` notes (don't re-suggest rejected or done items without a new reason).
   - **On the laptop, if reachable:**
     - every `product/*/review/score-log.md`: which versions scored well and why
     - the "Current status" section of `CLAUDE.md`
2. **Audience data**, whatever exists:
   - **The user's own numbers.** If `## Posted episodes` is empty and no episode is marked posted, skip this question: there's nothing to ask about yet. Otherwise ask once with buttons: "Do you have new numbers to add?" Options: paste numbers / send screenshots / no new numbers. Read screenshots of YouTube Studio, TikTok or FB insights.
   - **YouTube API**, if the laptop is reachable and `YOUTUBE_API_KEY` is in `vdo\.env`. Run `python scripts/yt_stats.py --env <Youtube>/../.env <video ids>`. The video ids come from `## Posted episodes`. You get views, likes, comment count and the top comments.
   - Save new numbers to the project note's `## Posted episodes` table (create it if missing):
     `| EP | platform | url/id | posted | views | avg % viewed | viewed vs swiped | likes | comments | checked |`
   - When 4 or more episodes are posted on one platform, add each episode's views divided by that platform's median as a `x median` note. Compare episodes on this, not on raw views, since early episodes had fewer followers.
   - **Comments are topic gold.** Note which products, menus or questions people mention.
3. **Fresh research** (web, recent): Shopee Thailand best-sellers and campaigns (next double-date sale), seasonal needs (hot season, PM2.5, rainy season, school term, festivals), trending everyday-product questions in Thai. Prefer primary sources and note URLs.
   - **Outliers in the niche.** Find 3-5 Thai channels that explain everyday products or science in Shorts (vidIQ outliers or channel videos where the connector is there, otherwise the public channel page). Take at least 4 recent Shorts per channel, or skip that channel, because a usual number from 1-3 videos means nothing. For each Short, divide its views by that channel's median views. Keep the ones at 2x or more and note the product, the topic and how the first line opens. This says which ideas worked, not why: treat the hook shape as a guess.
4. **Build the pool:**
   - the not-yet-made items from the "First 10" list
   - new ideas from research and comments
   - drop anything already made, and beauty result-claims (mechanism explainers only)
5. **Score each idea 1-5** on the four things the user chose:
   - **Audience fit:** like what got the best numbers or comments. With no posted data yet, use the GRS lessons: strong myth-bust hooks scored well. An idea that matches a 2x-or-better outlier from step 3 (same product type or same question) can score one point higher, up to 5. Say which outlier.
   - **Shopee demand:** a top seller, decent price, commission potential. Links start at EP4, so for EP2-3 this is future value.
   - **Season / timing:** relevant within ~2-4 weeks of the likely post date.
   - **Animatable + myth-bust:** a clear "you think X, but actually Y" hook, and 2-3 inside "stations" that are easy to draw (moving parts, heat, air, light, electricity) without real footage.
   Total = sum. Prefer variety: not 3 kitchen appliances in a row.
6. **Write the top 5** to `20-Research/episode-candidates-YYYY-MM-DD.md` (`type: research`, `tags: [personal, youtube, episode-ideas]`, sources with dates). For each candidate:
   - Thai working title (the hook as a myth-bust, ≤ ~30 Thai chars)
   - product + Shopee category + price, sold count and commission %
   - **Shopee affiliate link** (`https://s.shopee.co.th/...`) — see step 6a
   - the science idea, plus 2-3 station ideas
   - why now
   - outlier evidence (channel, views, x median), or "none found"
   - score breakdown
   - risk (claims to fact-check, hard visuals)
   Add a "Not picked" line for strong ideas that missed the top 5. Link the note from the project note (`## Log` line).
6a. **Get the affiliate link for every top-5 product** (all 5, not only the pick). In the user's browser, on the Shopee Affiliate page `https://affiliate.shopee.co.th/offer/product_offer`: find the exact listing (search box "ค้นหาสินค้าช้อปปี้ทั้งหมด" if it isn't on the open tab), click its **เอา ลิงก์** button, read the short link from the dialog's text box (`s.shopee.co.th/...`, read it exactly — don't copy it from a screenshot), then close the dialog. Make sure the card you clicked is the listing you scored (same title, price, commission). Write each link into its candidate in the note, and give the price / commission as read that day. If the browser or the affiliate page isn't available, write `link: TODO` and add it to the user's to-do.
7. **Show the user** the 5 as buttons (AskUserQuestion: title + score + one-line why). The tool shows at most 4 options, so put #1-4 as buttons, name #5 in the question text ("type it in Other"), and include the note's path. Record the pick in the note (`picked:` line, with its affiliate link) and in the project note's episode list (with the link too, so write-episode and the link-in-bio page can use it).

## Offline (laptop unreachable)
Put everything in one artifact page for this session, titled "Pending sync - <date>":
- the full candidate note in Markdown, exactly as it would be saved
- a **To sync** checklist (target path, then what to write: new file / append line / table row)
- the user's pick
When the user later says the laptop is open (any session), write each item and tick it off in the artifact.
