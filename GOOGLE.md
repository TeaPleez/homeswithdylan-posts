# Posting to Dylan's Google Business Profile (proven method, Dec 10 2026)

Profile: "Dylan Jones - eXp Realty" (verified, service-area business). Managed by dylan@homeswithdylan.ca.
Browser: the Claude desktop app's built-in browser pane (mcp__remote-devices__Claude_Browser__*), signed in as dylan@homeswithdylan.ca.
Images come straight from GitHub Pages (https://teapleez.github.io/homeswithdylan-posts/...). Google's composer can fetch them directly, so no relay is needed.

Only post what Dylan approved (the same approval that covers the Instagram post). Never post anything else.

## What goes to Google
| Source job | Google type | Image | When |
|---|---|---|---|
| Open house carousel (weekly) | Event | posts/<Thu>-openhouse/slide-01.jpg (cover) | Post now (right after the carousel is scheduled) |
| Monthly market update | Update | posts/<date>-market-update/slide-02.jpg ("All property types") | Schedule for the same date/time as the Instagram post |
| Wednesday local post (content batch) | Update | posts/<Wed date>/slide-01.jpg (cover) | Schedule for Wednesday 6:00 pm |
Mon tips and Fri myth-busters do NOT go to Google.

## Text rules (Google is not Instagram)
- No hashtags, no @handles, no "Hosted by / Properties listed by" lines, no "link in bio".
- Plain sentences, at most ~900 characters. End with "Dylan Jones | eXp Realty".
- Keep every fact exactly as in the approved Instagram caption (addresses, times, figures, sources). Don't add claims.
- Open house Event: title "<N> Open Houses This <Saturday|Sunday|Weekend>" (≤58 chars); description = one intro line, one bullet per home "• <address>, <start> – <end>" (grouped by day if both days), then "Stop by one or a few, and try the mini-putt challenge while you're there. Questions or want a private showing? Call or text 250-884-6873." then the sign-off. Event start = first open house start, end = last open house end (Sat–Sun if both days).
- Market update: first line "Victoria real estate market update, <Month YYYY>"; 3–5 short lines with the approved headline figures (copy exactly); the source line "Source: Victoria Real Estate Board, <Month YYYY>."; sign-off.
- Wednesday local: first line = the post's cover title; 2–4 short lines summarising the approved caption (keep neighbourhood and place names); sign-off.
- Button: "Call now" (uses 250-884-6873) on every post.

## Steps
1. Navigate the pane to https://business.google.com/n/13759055799273149462/profile?fid=2151077409439809987 (it redirects to Google Search with the management panel). Wait ~5 s. If it shows a sign-in page, stop and report NEEDS ATTENTION (sign in to Google as dylan@homeswithdylan.ca in the browser pane).
2. Duplicate guard: get_page_text and look at "What's new from Dylan Jones - eXp Realty" / posts. If a post with the same title or first line already exists (live, pending or scheduled), do not post again.
3. find "Add update" and left_click it by ref. Wait ~5 s. The composer is a same-origin iframe whose src contains "/promote/updates/add".
4. Post type: click "Update" or "Event" (chips at the top; take a screenshot for coordinates).
5. Attach the image (javascript_exec in the top page):
   const fr=[...document.querySelectorAll('iframe')].find(f=>f.src.includes('/promote/updates/add')); const w=fr.contentWindow,d=fr.contentDocument;
   const res=await w.fetch('https://teapleez.github.io/homeswithdylan-posts/<PATH>?v='+Date.now()); const buf=await res.arrayBuffer();
   const inp=d.querySelector('input[type=file]'); const dt=new w.DataTransfer(); dt.items.add(new w.File([buf],'<name>.jpg',{type:'image/jpeg'}));
   inp.files=dt.files; inp.dispatchEvent(new w.Event('input',{bubbles:true})); inp.dispatchEvent(new w.Event('change',{bubbles:true}));
   Wait ~6 s and screenshot: the image preview must show (with "Add photos / Edit photos" above it). If the fetch 404s, Pages hasn't redeployed: wait 60 s and retry (up to ~8 min).
6. Event only: click the Title field and type the title.
7. Click the Description field and type the text (computer type; line breaks are fine).
8. Event only: scroll down. Click Start date, type MM/DD/YYYY (End date fills itself; change it for a two-day event). Click Start time, type e.g. "10:30 AM", press Return. Click End time, type e.g. "4:30 PM", press Return.
9. Scheduled posts (market update, Wednesday local): turn on "Schedule this post", then set Date (MM/DD/YYYY) and Time (type e.g. "6:00 PM", Return). Events are posted now (leave the switch off).
10. "+ Button" → "Add a button (optional)" dropdown → "Call now". The phone number fills itself as (250) 884-6873.
11. Screenshot and check every field, then click the blue "Post" button ONCE. Expect "Post submitted for review" and the post listed under "All posts" as Pending or Scheduled. Never click Post twice; if unsure, reload step 1 and use the duplicate guard.
12. Google reviews posts before showing them (minutes to hours). A rejection shows on the post: report it as NEEDS ATTENTION with Google's reason; don't repost automatically.
