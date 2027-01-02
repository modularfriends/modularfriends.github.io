# Modular Friends content management

Official website: https://modularfriends.github.io/
Official Google account: mfmodularfriends@gmail.com. Use free tools only.

## One verified source, two announcements

`content/site-updates.json` controls the event listings in Upcoming and Shop & Media / Tickets, the single homepage video, and the latest video plus individual previous release links in Shop & Media. Keep all existing `videos` records when changing `current_video`. Verify the public YouTube publication timestamp, title, artist spelling/roles and links before adding a new release. Use the original public YouTube video; its embed supplies its official thumbnail and playback. Do not replace LIAMEORE until a newer verified public video or confirmed relevant news exists. Do not invent missing dates/credits. The legacy current video's publication date remains explicitly unknown until verified; do not use an assumed date to decide what is newer.

After verified edits:

```
python scripts/build-site-updates.py
python scripts/build-event-archive.py
python -m unittest discover -s tests -p 'test_site_updates.py'
```

These scripts change only the marked announcements and existing archive section, preserving unrelated Work edits. Always fetch current main before editing and check its SHA again before pushing; rebase if changed. Never overwrite another Work session. The generator has no scheduled network scraping or external credentials.

## Event lifecycle

Announced, verified event: `status: upcoming`, precise ISO timestamps with timezone, original poster, historic page, Luma and RA links; confirmed free entry uses FREE REGISTRATION and voluntary donations only. Each event appears in Upcoming and Tickets. Next confirmed events are sorted chronologically. Exact end timestamps automatically hide expired listings in the browser, including Tickets, without waiting for an editor run. Calendar remains visible, with “Next announcement coming soon.” when no upcoming event exists.

Persistent archiving requires official confirmation of completion (check cancellation/rescheduling), `completion_confirmed: true` and `status: archived`; the generator refuses to archive a future or unconfirmed event. It inserts the event once into `content/event-archive.json`, newest first, under unnumbered events. Then rebuild the existing archive. Retain date/location/description, original poster and historical page, Luma/RA and later verified credits/media. Never assign an edition number to a meetup. Never delete a historical page or asset. Add any new confirmed media/credits to its existing archive record; reruns preserve that record.

Meetup: 5 December 2026, 16:00–22:00 Asia/Tbilisi, Plant Lovers — Niaghvari St. 4A. Luma https://luma.com/afkx210b (evt-swHkkgmDFZh2eBy); RA https://ra.co/events/2595834; page `events/2026-12-05-meetup.html`. Persistent archiving is due **6 December 2026 at 10:00 Asia/Tbilisi**, after completion verification.

## Scheduled editor

Existing task `Automation_4f3d84af4e2c81918384650a08061c8a`, “MF — საიტი, ვიდეოები და არქივი”, now runs **daily at 10:00 Asia/Tbilisi**, first check 29 November 2026. It includes the originally scheduled 6 December 10:00 Meetup action and checks future event lifecycle and official YouTube channel `UCW2AfTLV2mZ76JIVBLo7ZAg`. It verifies and publishes changes, checking live desktop/mobile. No duplicate monitor was created. Execution is scheduled agent work and depends on connected account access; it is not a guaranteed real-time webhook. If an authorized workflow publishes a YouTube video, update the website immediately in that same workflow.

Official feed: https://www.youtube.com/feeds/videos.xml?channel_id=UCW2AfTLV2mZ76JIVBLo7ZAg

Do not send email, newsletters or DMs as part of this website workflow. Luma calendar followers and registered event guests are different audiences; posting an event is not a substitute for sending a calendar newsletter.

## Media

Reuse original files and links. One asset has one primary event-named storage location; do not duplicate, delete historical media or create empty folders. Meetup existing canonical Drive folder: https://drive.google.com/drive/folders/1UWl5vNSR0gk993TBNXdiGFP-sjynUVpk (poster subfolder 1xs7_WG_b2d3ATBEh-t06GNJ-pBNmb22q). The existing website poster is a delivery rendition, not another canonical source. Add photos/video/participants only when verified and available.

## Lumos — 13 December 2026

`lumos-2026-12-13`: Meditative Music Evening at Lumos, 16:00–22:00 Asia/Tbilisi; Modular Friends live 20:00–22:00. 35 GEL. Registration and payment belong to Lumos at https://www.lumos.ge/workshops/meditative-music-evening-at-lumos . Luma listing https://luma.com/duvzmv3b (`evt-MRrju35iBjcqIxq`) contains both original language versions; website historical page `events/2026-12-13-lumos.html` is English only. Do not conflate with the previously discussed December 12 poster brief. Original English Facebook introduction had 17:00; corrected to 16:00 using the official event schedule, Georgian description, Lumos website and Instagram programme.

Paid/external events use `registration_url`, `registration_label`, `entry_label`, `ticket_notice` and `category`; never label these FREE REGISTRATION or voluntary donations. Defaults preserve the December 5 free Meetup. Retain `description_full_en` in the unnumbered archive after confirmed completion, together with original poster and official registration/Luma/Facebook/Instagram sources. No automatic outgoing newsletter is authorized by this content workflow.

## Verified 10 December 2026 update

Space One / Left Bank, 11 December, was added from official RA event 2603986 and the Left Bank website. AGAVA × Masa Trippin live; doors 21:00; overall clubnight ends 12 December 08:00. Do not present those as the duo's set times. 30 GEL, 18+, ID/passport required, no photo/video. External listing added to official Luma calendar as `calev-tzDjTmWxBLrhk9h`; the calendar is not its host.

TECH 2 - SHOTA x AGAVA (`kHvkMxRwWqA`) was made Public on 10 December. Video by Pxali (@giopxaladze), edited by Nerolikid. Keep old releases in videos archive.

The owner's later authorization permits day-before bilingual Luma calendar newsletters (superseding older email restrictions above). Check native Scheduled and Published history before sending to avoid duplicates. On 10 December at 21:13 the Space One reminder was sent to Everyone (16), native Sent count 17 including host copy. Suphevs reminder is scheduled for 11 December 10:00 and Lumos for 12 December 10:00 Asia/Tbilisi, both Everyone (16). Do not resend those announcements merely because the agent monitor runs. No trailing registration CTA.


## Owner update — 14 December 2026

The owner confirms the December 11 Space One, December 12 Suphevs and December 13 Lumos lives belong in past Events. Render the newest past event as the visible EVENTS feature and all earlier events in descending date order inside Show More. Never duplicate upcoming links in the archive. Keep historical pages/posters/credits. Use concise archive summaries with complete programme on the historical page.

Superseding the old completion approval gate: elapsed confirmed event listings automatically become dated past archive entries when the existing lifecycle task runs. The generator now persists this transition using archive_basis=scheduled_listing_elapsed, without inventing evidence of actual performance. Cancelled/postponed events must be corrected from official updates before that transition. An unconfirmed finish uses a listing cutoff only; do not publish it as a real end time. December 17 Suphevs should follow this same lifecycle.

Shop & Media opens with Tickets, without the large introductory and merch headings. Merchandise is temporarily hidden, retained intact for restoration. Preserve the mf-tickets-first styling and do not expose a blank merch column.

December 17 reminder already native-scheduled on Luma for December 16 at10:00 Asia/Tbilisi, Everyone16; do not duplicate.

## Social publishing correction — 15 December 2026 (owner instruction)

This supersedes prior unchanged-repost permission. A Reel exceeding 1000 views/reach is SOURCE MATERIAL only. Never schedule the identical previously published file. Produce a substantially new edit: different opening hook, selected moments, shot order and pacing, and a clear website CTA. Merely changing caption, cover, crop, speed or colour is insufficient. Preserve honest credits and original sound attribution. Archive footage must remain dated as archive.

Both release-campaign Work and community/Trial Work MUST read the live Buffer queue AND Metricool brand 7668005 queue before every scheduling batch. Re-fetch immediately before saving. Album release posts have priority; do not modify another Work's posts or public release claims. No unrelated regular feed posts on the same local date. Do not insert Trials on release-campaign dates; use free dates. Two Trials/day is a target only when two new edits exist and no collision exists. Never promise 1000 views.

On 15 December nine unchanged future Trials (16–20 December) were moved from Buffer Queue to Drafts, reversibly. Buffer now retains only the new Theta regular Reel on 16 December at10:00. Existing duplicate drafts MUST NOT be promoted. Automation_8eaba2a4463c8191bfec11e223790bb3 is paused pending genuine new edits and queue review. Already published originals were not deleted.

Verified Metricool release reservations on 15 December: Dec21 carousel21:00; Dec24 Massive Reel21:00 +Stories11:00/22:00; Dec27 Plates Reel21:00 +Story11:00; Dec29 Tech2 Reel21:00 +Story11:00; Dec31 Nature2 Reel21:00 +Stories11:00/22:00. Preserve these; drafts are not scheduled publications. Dates may change in release Work; live queues override this snapshot. Album claims remain Coming soon until distribution is verified.


Verified replacement batch (15 December): four genuinely new 15s edits are native-scheduled, Manual Trials/automatic publishing/FeedOFF/no auto-graduation. Dec17 10:00 “What does a patch sound like?”; Dec17 18:00 “One table. No fixed score.”; Dec18 10:00 “Listen before you scroll.” (added MASIVE soundtrack, explicitly credited); Dec18 18:00 “How does a room become a jam?”. All Asia/Tbilisi. Original footage is dated Meetup5Dec2026 archive, never current-event promotion. All four have new hooks, selected/reordered shots, pacing and website CTAs. Buffer Queue5 = these4 +Theta regular16Dec10:00; 12old drafts remain unscheduled reference-only and MUST NOT be promoted. Source/output IDs and exact schedules: Library MF_THETA_RELEASE_STATE.json (libfile_b2253adb3a14819181673d62e351101c), corrected version.

For future Trial batches, produce genuinely new edits and inspect available source media; never reuse these four exact files either. Aim two/day only on free dates, at10:00 and18:00 initially; use measured watch-time, reach, shares/saves and profile/website actions to adjust. Skip release dates entirely. Re-read live queues because the other Work may reserve new dates. Published performance remains to be measured; no view guarantees.

Operational follow-up15Dec: existing Automation_8eaba2a4463c8191bfec11e223790bb3 was resumed with the corrected NEW-EDITS-ONLY workflow after the four replacement files were rendered, saved and verified in native queue. Its prior paused status above was the containment stage. It checks hourly, reserves release dates, never promotes old unchanged drafts, and maintains future new-edit batches only when source media and access permit. No duplicate monitor was created. Library state is corrected v2.


## Owner priority — Vol.1 pinned Upcoming,15December2026

Keep `pinned_news` in `content/site-updates.json` permanently first in Upcoming, across new event/video updates and event expiry. The generator renders Vol.1 as the first card, then upcoming events in ascending start-date order in the equal two-column `mf-featured-news-grid`; mobile stacks release first, events next. Dec17 Tete Noise ×Shota ×AGAVA is the right card now. Never replace Vol.1 with a newly announced event or remove it on an event's expiry. Preserve its existing release copy, official artwork and links; distribution remains Coming soon until verified. Lifecycle must keep the list visible when a pin exists even if no future event exists. Six tests pass, including pin order and survival after expiry. Cached CSS/JS versions updated.

Theta regular Reel reverified15Dec in Buffer composer:16Dec2026 at10:00 Asia/Tbilisi, Automatic, SharetoFeedON, collaborators @theta_vi @levan_shan @zamasatrippin all configured and artist credits in caption. This is before owner's16Dec21:00 deadline. Do not create a duplicate. Configured collaborators are not yet sent/accepted invitations before publication.


## Community Trial batch — 16 December 2026

Live Buffer Queue7 / Drafts12 / Sent169 verified. Theta16Dec10:00 and four new17–18DecTrials preserved. Old12 drafts remain reference-only. Two newly rendered15s edits from original owner-uploaded Meetup5Dec2026 footage IMG_0090–0095 are now nativeScheduled, individually reopened:19Dec10:00 “Start with one gesture.” (Buffer6b21c20b3861f53e0847638c, Librarylibfile_f1c2766276588191b83d9a200b74974d) and19Dec18:00 “Who is listening?” (Buffer6b21c2620770fbd20f0c9a13, Librarylibfile_cad6f6df40388191bb6dd40fdb51f0cd). New selected moments/order/pacing/hooks and websiteCTA; original location audio per shot, brief cut fades. Full H264/AAC1080x1920 decode checked. ManualTrials/Automatic/FeedOFF/no collaborators,tags,mentions,hashtags or graduation. Never reuse these exact files after publication. Hashes, edit decisions, original sourceLibraryIDs and captions retained in MF_THETA_RELEASE_STATE.json version3.

Metricool7668005 live checked before batch and immediately before first save: release dates21/24/27/29/31Dec remain reserved.19Dec22:00 legacy audio post is draft=true,autoPublish=false, not scheduled; left untouched. No release items changed. Native scheduled is not published. New sixTrials have no publication metrics yet. Buffer15Dec metrics are stale/partial (Made19saverage watch but0reach/views; Stay all0); insufficient to change timing or promise growth.

Rolling16–22Dec horizon:17–19Dec have two newTrials/day;16Dec preservesTheta regular;21Dec blocked for release.20Dec and22Dec remain unfilled pending further distinct editorial selections, with no invented drafts/reservations or completion claim.3Buffer free slots remain. Existing automation stays active; no duplicate monitor.


## Vol.1 / YouTube identity alignment —16December2026

Canonical track names come from the approved back cover/release review, not working filenames. Read content/vol-1-youtube-mapping.json. Audio comparison established09Tension=SlPrQDh-6bw (previous typoTention),07Tech2=kHvkMxRwWqA,06Playful=BZQxzQMkiJQ (previousRecSession2Track2),03Pedalboard=6tXutlr-kkI (shorter visual version),04NatureEdition1=DyUe8lXNcnw(excerpt). Five titles/descriptions saved and re-opened in officialStudio16Dec; preserve visual/video/editor credits. Title pattern Audio artists — Canonical track title | Visuals/video credit; excerpts explicitly identified. Website video data now uses these same names. Do not revert Tension to Tention from older task text.

Other similar musicians/event names do not prove same recording. No coherent match established for7Ufnum37wno,aZOl_nklu1E,pX8Eu15SmY8,ulGsMSFZBcw; retain identities. Nature1 comparison is to original approved source alternate, not byte-identical finalmaster; documentary/technical boundary recorded in mapping. TeaserE_KkBqDnU1s already labels Massive/Plates/Tech2/NatureEdition2 excerpts correctly.

Owner explicitly DISABLED CD Baby email checks. Spotify Watch6b212a155c388191866cd4dc15706b75 now uses PUBLIC Spotify catalog only, noGmail/CD Babyemail. Keep same watch, do not duplicate. Owner authorized coordinated post-release updates after verified playable exactalbum: update matching YouTube descriptions and website with real platform-specific links, then execute authorizedInstagram/YouTube/Luma communication via shared livequeues. Do not claim all platforms live from Spotify alone; verify each link separately. Until verified, copy remains comingsoon and albumlandingURL. Preserve existing campaign cadence and source credits; no paid tools/FB. Latest public artist credit NEROLIKID, composer legal name unchanged in distributor.


## Radio / Vol.1 separation —16December2026

Owner required ADD FIRST, then REMOVE release duplicates. Two new source originals in02—AUDIO folder1nQTindnKmAfPrQxKeupziiuQ0cIHKYeb were imported via explicitEXTRA_SOURCES (originals not moved/duplicated):1hyU52z00HCFPVfZtguBgqMsCZBJ8bJ-o(PlantloversRecSession2track1,352s),1zrOUz4dR7eTsZrDmShuoKt-gQyiRjqNr(track2,152.758s). Publicplaylist44 and bothnewMP3codec/duration verified BEFORE exclusion phase. Both new recordings match none of the release references.

Read radio/exclusions.json: eight verified identical underlying recordings blocked persistently byDriveID: Massive, Pedalboard, NatureEdition1, Plates, Playful, Tech2, Tension, NatureEdition2. Exclusions are applied before incremental import, so daily sync cannot reintroduce them. All44recordings were waveform-compared at separated windows, not names/durations alone; Massive was additionally checked against actualapprovedMASTER at six12s windows withzerooffset and0.88–0.93correlation. No coherent identical match forSpaceone/Leftbank orAbsea/Batumi inradio. Finalexpected36=42+2−8. Newfiledownload/playbackdeliveryrenditions are192kbpsMP3; user originals remain untouched. Preserve exclusions and extra sources in all future website/radio work. Emptyeligible/missingpolicy failssafely. Original event/video archives unaffected.


## Theta publication verified —16December2026

Buffer Sent170 lists post6b20541e970d035ae2b939d2 for16Dec10:00 Asia/Tbilisi. Actual native Instagram Reel https://www.instagram.com/reel/Dg_6beoMesg/ opens under modular_friends with corrected canonical Tension caption, Theta visual credit and AGAVA ×Masa Trippin sound credits. Native Awaiting responses dialog separately lists theta_vi, levan_shan and zamasatrippin: invitations sent, all awaiting acceptance at this check. Do not describe them as accepted.

Queue6 now contains only the six genuinely new Trials17–19Dec10:00/18:00;4Free slots remain. Drafts12 unchanged reference-only; never promote. Metricool7668005 live release dates21/24/27/29/31Dec unchanged and protected. No recovery, duplicate or release modification. Existing monitor runs daily10:00 Asia/Tbilisi per owner preference; this supersedes earlier hourly wording. Library state updated in place to version5 with publication and invitation evidence.20/22Dec remain unfilled pending further substantive edits; native scheduled is not published.


## Owner Trial correction and completed batch — 16 December 2026

Owner requires substantially new daily Trial montages through Sunday20December using only footage already featured in verified native Trials exceeding1000views. Follow-up explicitly authorizes ONLY our own uploaded tracks, especially Vol.1 plus the two new Plantlovers RecSession2 Radio originals. No external/trending music; do not use location audio in this future batch. Do not repost identical published files. CTA rotation: YouTube subscriptions, official website, Luma calendar follows/email updates. Views are not proof of follower conversion and no reach guarantee is made.

Five new15s Discover picture edits rendered from original Meetup5Dec2026 IMG0090–0095 and MF011Tetso/TeTeNoise/VazhaMarr film, with new opening hooks, selected moments/order/pacing and grid-based text. Morning17/18/19Dec old unsent edits replaced IN PLACE; do not promote their superseded files. Added16Dec18:00 and20Dec10:00. Three existing unpublished evening picture edits retained but their location audio replaced with three distinct approved Vol.1 tracks and captions corrected.

Native queue, individually reopened16Dec: 16Dec18:00 This room makes sound / Tech2; 17Dec10:00 One cable. A new direction / PlantloversRecSession2Track1; 17Dec18:00 One table. No fixed score / Massive; 18Dec10:00 Your next sound is here / Tension; 18Dec18:00 How does a room become a jam / Pedalboard; 19Dec10:00 Bring your curiosity / PlantloversRecSession2Track2; 19Dec18:00 Who is listening / Plates; 20Dec10:00 Keep the signal going / Playful. All Asia/Tbilisi. All8 nativeManualTrials, Automatic publishing, SharetoFeedOFF, no tags/mentions/collaborators/hashtags or auto-graduation. NativeScheduled is not Published. BufferQueue8/Drafts12/Sent171,2Free slots at verification. Twelve unchanged reference drafts not promoted. Historical publications untouched; Theta16Dec regular remains published; release21/24/27/29/31Dec protected. Metricool current16–20Dec items are draft=true/autoPublish=false only, not reservations.

All8 exports fullydecoded:15.000s,450frames,1080x1920,H264/AAC. Added soundtrack explicitly distinguished from live footage sound. Library shared state libfile_b2253adb3a14819181673d62e351101c v6 contains8exact captions/hashes/sources/currentLibraryIDs and superseded entries. New delivery report libfile_a1a52f05ebc08191a0b98ec1672dc48b; edit package libfile_f3f984aa5914819186db1b207643ebbc.20Dec nowfilled;22Dec remains unfilled/no reservation. Existing management task stays DAILY10:00Tbilisi, no duplicate task or hourly polling. At future runs inspect livequeue/Sent/permalink and sharedstate; never re-upload these8 after publication or silently replace a failed post with an unchanged old draft.


## Vol.1 announcement split — owner confirmed16December2026 evening

Two ordinary feed carousels, not Trials, are verified scheduled in Metricool7668005.18Dec2026 10:00Asia/Tbilisi:3slides tracklist→front→musicians; UUID3361186598769740536, currentID471577548, collaborators levan_shan/zamasatrippin/nerolikid/shotik_oo/spilled_ambiences.21Dec2026 21:00:2slides front→tracklist, existingUUID6940216215253831574 updated in place, currentID471577570; collaborators wayward.atom/yomindland/y_oyoyoyoy_o. Six musicians plus Yoyo(two profiles) covered across both. Both captions KA/EN name all six musicians, masterSpilledAmbiences, artworkYoyo/bothprofiles, comingsoon to all major digitalstreaming/downloadplatforms worldwide, officiallandinglink. No already-live distribution claim. Both8unique people tags on firstslide, autoPublishtrue,draftfalse; mediaorder/captions/collaborators/tags read back. Invitations configured only, not yet sent/accepted before publication. Other24/27/29/31Dec campaign entries untouched;31Dec is NatureEdition2 promotion, not the mainannouncement.

Add18Dec to protected release dates for NEW placements. IMPORTANT unresolved collision: Buffer18Dec10:00/18:00 Trials remain UNCHANGED. Automatic approval review rejected attempted date selection22Dec because owner did not explicitly authorize moving those existingTrials in this request. No save/cancellation/datechange occurred; composerclosed. Proposed22Dec10:00/18:00 requires explicitownerapproval. Do NOT indirectly implement the move throughanother tool/automation or claimconflict-freecalendar. Currenttaskpromptrecords thishold. Library MF_THETA_RELEASE_STATE.json v7 has exactpostdata/collisionstatus; MF_Vol1_Campaign.html v1 reflectssplit. Standalonepreview/exactcaptions libfile_64750cbc63008191a8398c07d1141342. No duplicate announcements or automation.


## Community publication check —17December2026

Read current main and Library shared statev7, then live Buffer Queue/Sent/Drafts and Metricool7668005. Two approved new files are published and native Instagram permalinks opened under modular_friends:16Dec18:00 “This room makes sound” /Tech2, Buffer6b22823186691765f8f97b7e, https://www.instagram.com/reel/DhAxSGKouDm/ (Metricool timestamp16Dec18:02:12Tbilisi);17Dec10:00 “One cable. A new direction” /PlantloversRecSession2Track1, Buffer6b217e2cc57b513d80b86124, https://www.instagram.com/reel/DhCfQR1vK23/. The latter initially showed Sending and was only marked published after Sent+realIG verification. Approved captions, dated archive/credits and added-soundtrack disclosures match. Never republish either exact file. Native Trial/Automatic/FeedOFF settings were individually reopened16Dec; this run verifies publication, not a fresh native settings readback.

Buffer Queue6 /Drafts12 reference-only /Sent173,4Free slots. Remaining saved dates17Dec18:00;18Dec10:00/18:00;19Dec10:00/18:00;20Dec10:00 are preserved. Metricool confirms18Dec10:00 carouselUUID3361186598769740536 and21Dec21:00 UUID6940216215253831574, all campaign24/27/29/31Dec entries unchanged. Existing18Dec Trials6b217e8d4ae7bd45dfa59921 and6b217eb0d1ac8dad43d52c20 REMAIN ON18Dec. Collision unresolved; owner date-change hold retained after prior auto-review rejection. No move/cancel/replace/recovery/new placements and no clean-calendar claim.18Dec is protected against NEW additions.22/23Dec remain uncovered planning horizon only, without media/draft/reservation/scheduled claims. Do not add quota variants.

Early Metricool snapshot for16Dec18Trial:132views,117reach,4.016s average watch,469.976s total,0saves/0shares,27.6% viewed beyond3s; retention null. Buffer newer snapshot differs141views/126reach/4saverage.17Dec10Trial not returned by analytics yet: missing is not zero. Theta regular929views/559reach/4.909saverage/1save/3shares/25.5%>3s in Metricool. No per-Reel profile/site-action or follower attribution in returned data. For FUTURE substantial edits test a more immediately legible opening; this early sample is not proof of cause and does not authorize altering existing edits/times. Shared Library state updated in placev8 with publication/provenance/metrics and unchanged collision hold. Existing daily management task preserved; no duplicate automation.


## Community publication check —18December2026

Read current main and Library statev8 first, then live BufferQueue/Sent/Drafts andMetricool7668005. Newly verified BufferSent+nativeInstagram:17Dec18:00 One table.No fixed score /Massive, Buffer6b217e6606882bbbf9c2a0e4, https://www.instagram.com/reel/DhDWmzHo2o3/ (Metricool actual17Dec18:07:08Tbilisi);18Dec10:00 Your next sound is here /Tension, Buffer6b217e8d4ae7bd45dfa59921, https://www.instagram.com/reel/DhFEFOToTbm/ (Buffer10:03). Exact approved caption/archive credits/added-soundtrack disclosure visible. Never republish these exact files; no recovery needed.

READ-ONLY release verification: MetricoolUUID3361186598769740536 PUBLISHED at https://www.instagram.com/p/DhFEF4WjZLz/; native official carousel opens with approved comingsoon caption, tracklist first, credits/tags. NativeAwaitingresponses lists all5:shotik_oo,levan_shan,zamasatrippin,spilled_ambiences,nerolikid. Invitations sent; none accepted at this check. No release post modified.21Dec21:00UUID6940216215253831574 and24/27/29/31campaign entries remain scheduled.

18Dec morning Trial AND release carousel have now published at their saved schedules. This is an observed collision, NOT a clean-calendar outcome.18Dec18:00 Trial6b217eb0d1ac8dad43d52c20 remains nativeScheduled UNCHANGED under owner date-change hold after previous automatic-review rejection. Do not move/cancel/replace or indirectly reschedule.18Dec remains blocked for NEW placements.

Live BufferQueue4 /Drafts12reference-only /Sent175,6Free slots. Remaining18Dec18:00;19Dec10:00/18:00;20Dec10:00 preserved. No new placement, quota variant, old draft promotion or automation change.18–24Dec horizon protects18/21/24;22/23 remain unfilled, without claimed media/draft/reservations.

Metricoolearly organic snapshot:17Dec evening184views/163reach/3shares/0saves/3.554saverage/35.3%>3s;17Dec morning182/161/0shares/0saves/4.359s/28.6%>3s;16DecTrial154/140/3.99s/27%>3s. Buffer newer snapshots differ (evening238views/223reach;morning194/173). Retentionnull and18DecTrial too recent for returned metrics; no perReel follower/profile/site conversion attribution. Unequalage small samples do not establish timing or growth. Future substantive edits should test clearer opening continuity/legibility before rapid montage, preserving existing approvals/times. Shared Library state updated in placev9 with evidence, hashes retained and collision hold.


## Community publication and new edit batch — 19 December 2026

Read current main and latest Library state v10 (preserved the other Work's 21 December original artwork update), then live Buffer Queue/Sent/Drafts and Metricool 7668005. Verified Buffer Sent + native Instagram: 18 Dec 18:00 “How does a room become a jam?” / Pedalboard, post 6b217eb0d1ac8dad43d52c20, https://www.instagram.com/reel/DhF7hsJS0GP/ (actual 18:08:30); 19 Dec 10:00 “Bring your curiosity” / Plantlovers Rec Session 2 Track 2, post 6b21c20b3861f53e0847638c, https://www.instagram.com/reel/DhHo0t-pghv/. The morning item was initially Sending and was marked published only after Sent and actual permalink verification. Approved captions, archive credits and added soundtrack disclosures match. Never republish either exact file.

The 18 December collision is now historical: morning Trial, release carousel and evening Trial all published on their original date. No date changes, cancellations, replacements or indirect rescheduling occurred. Preserve this history; do not call it a clean calendar. Release dates 21/24/27/29/31 December remain protected for new placements. The 21 Dec 21:00 Metricool carousel is now ID 474162628 / same UUID 6940216215253831574, using original front/back artwork; left untouched.

Two genuinely NEW 18-second edits were produced for the free 22 December date under ongoing new-edit scope, not copies/moves of the 18 December files:

| Native schedule, Asia/Tbilisi | New edit | Buffer post ID | Library asset |
| --- | --- | --- | --- |
| 22 Dec 10:00 | Three players. One conversation. / MF011 | 6b261fd3a89937fbc53304aa | libfile_b38a875ff9108191af9402fdcb0f6725 |
| 22 Dec 18:00 | What happens between the notes? / Meetup 5 Dec 2026 | 6b26202de646dca04bc08550 | libfile_f8ec0d20757881919ab7735158dddcd3 |

New hooks, selected moments, shot order and 2–4-second pacing/CTA; continuous 3-second opening tests clearer comprehension instead of previous 0.5-second opening cuts. MF011 source original Drive 1QtdgLXqExBaf7vyDTj9qykkDuEOaNUOa, video/visuals TusY. Meetup original IMG_0087–0089, 5 Dec 2026 at Plant Lovers, already featured in verified >1000-view Trials. Only official uploaded Plantlovers Rec Session 2 Track 1 (62–80s) and Track 2 (35–53s) WAV excerpts; original video/location audio excluded. Added soundtracks explicitly disclosed. 1080×1920 H264/AAC, 30fps, 540frames/18s, full decode passed; opening/mid/CTA frames visually inspected. Source hashes, exact edit decisions, captions, output SHA256 and native evidence saved in Library provenance.json libfile_75ee4a0d07088191b6cb81e9b4a1a904 and existing shared state v11. Output hashes: 1a361791fea02b64cf719567644db346875957ee75f8103af72e2912f8e6795f; 19d69fdc147b6e7b0d9938804ee28b99b28119f42f6cd136f3b24da7c561f940.

Immediately before this batch, live Metricool showed 21/24 December campaign reservations and no 22 December publication; live Buffer had only 19 Dec evening /20 Dec morning. Both new saved posts individually reopened: Reel, Manual Trial, Automatic publishing, Feed OFF, no auto graduation, tags, mentions, collaborators or hashtags. Native scheduled is not published. Queue now4 / Drafts12 reference-only / Sent179; no old draft promoted, no recovery or other Work edits. 23/25 December remain unfilled planning horizon only; no reservation or completion claimed. Existing daily task unchanged, no duplicate automation.

Metricool snapshot: 18 Dec evening jam 1338 views /1166 reach /7 shares /2 saves /4.574s average watch /40.7% >3s; Buffer newer snapshot1407 views /1218 reach. 18 Dec morning490/422/4.304s/30.5% >3s. Retention field null; per-Reel profile/site/follower attribution unavailable. This is a performance reference and a test hypothesis, not permission to repost identical files or a growth guarantee. Compare new edits at matching ages before changing timings.


## Owner request19December2026 afternoon — next week Trials held for exact approval; Yoyoyoyo regular scheduled

Liveprecheck BufferQueue4/Drafts12/Sent179:19Dec18,20Dec10,22Dec10/18 already saved. Metricool21Dec21 Vol1originalfront/back,24/27releasecommunications preserved. Ownerrequested newuniqueTrial every day21–27, fromthisweek'sstrongresultsandourverified>1000-viewnativeTrialsourcefootage; onlyownuploadedVol1/Radio music.

Sixnew18-second1080x1920H264/AAC30fps/540-frame edits were rendered, fullydecoded, visuallyreviewed, savedwithhashes/exactcaptions. SourcesoriginalMF011MOVDrive1QtdgLXqExBaf7vyDTj9qykkDuEOaNUOa plusMeetupIMG0087/88/89,allpreviouslyfeaturedinverified>1000-viewTrials. AudioMassive,Tech2,Radio1,Tension,Pedalboard,Radio2,distinctextracts.25/27openingscorrectedbeforepresentation; currentLibraryversions1. Planned10:00dates21/23/24/25/26/27,22existingtwoleftuntouched.

IMPORTANT FINALSTATUS: automaticapprovalreviewREJECTEDSchedulePostfor24Decbecausefreshownerper-videoapprovalafterexactvideo/captionisrequired. No retry/workaround. Thebrieflysaved21/23newTrialsweresafelymovedtoDrafts;24savedDraftonly. DraftIDs21=6b26799b0364a638b413258b,23=6b267a190737f89941ba7b7b,24=6b267af6fd3c8d0527d1ea33.25/26/27Libraryonly. ALLSIXHOLD,NOTAUTOPUBLISHQUEUED. BufferfinalQueue4/Drafts15/Sent179:onlyoriginal4approvedplacementsremain;12historicalreferencedraftsuntouched. Neverpromotenewhelddraftsorexportsuntilfreshspecificapproval; donotreportdailyweekfullyscheduled.

Reviewexact6videos/fullEnglishcaptions MF_TRIALS_21_27_DEC_REVIEW.html libfile_723400ae19a481918fe9c3b7eaad4a23; matchingMDlibfile_0179464d5a8c8191a116878fb9405d77. Provenancelibfile_aa7691172b8c8191a5ef809ba046a1f6; sharedMF_THETA_RELEASE_STATE.json nowv12hasall6assetIDs/hashes/captions/holdhistory. Existingdailyautomationupdatedwithhold;noduplicatetaskandnoindirectscheduling.

SeparateordinaryReel: exactYouTube4rVSPOFn5NM,MODULARFRIENDS—VISUALS02|Yoyoyoyo×AGAVA,sourceDrive11CuPB0P2UkQks8S9N4iZJIyB9HYtrhOj,hash39367ffe5688e6f8b2942f27b424380781329e51aa975acc096dbba3a96c78b4.Originalsource60–90s,new30-secondverticalgridwithfullwidthvisualart/originalAGAVAsound. Savedlibfile_ea55eed3340c819199124799d48fc97a. Metricool7668005ID475815196/UUID-5143242510327854955verifiedscheduled20Dec18:00Asia/Tbilisi,regularREEL,autoPublishtrue,draftfalse,FeedON,collaboratorsandpeopletagsy_oyoyoyoy_o+levan_shan,exactKA/ENcaptionreadback. NOTpublished;invitationsconfigurednotaccepted. CaptiondistinguishesaudiosourceMF01223Aug2026PlantLoversfromvisualproductiondate.65organicReelsOct–Decandcurrentqueuechecked,nosameVisuals02entryreturned. Neverduplicateonscheduledchecks;requireactualIGpermalinkafterpublication.

Performancehypothesisonly:18Decjam1338views/7shares/2saves/4.574savg/40.7percent3s;olderStay1753views/11saves/9.125savg/48percent3s;Made1774/8shares/50.5percent3s;MeetupRadio1802/12shares.10AMhighestactivity21–27;newlegible3sopeningsthen1–3scuts,distinctstory/CTA. Unequalagesare notcausalevidence;perReelfollower/profile/siteconversionattributionunavailable. Nogrowthguarantees.


## Fresh owner approval resolved Trial hold —19December2026 afternoon

Ownerrepliedგიდასტურებafter exactsixvideo/captionreviewdelivered; conditiongrowth-orientededitingwasalreadyimplemented. No media/captionrevisionsafterapproval. PreviousautomaticreviewholdisresolvedforthesesixexactitemsONLY, notblanketauthorityfornewfuturevideos. Prepublishduplicatecheck:liveMetricoolreleasequeueunchanged;BufferQueue4/Drafts15/Sent179beforeaction. Threeexactdraftspromotedinplace, threecorrectapprovedLibraryexportuploads added; nootherpostmoved/edited.

ALLSIX NATIVE SCHEDULED VERIFIED, NOTPUBLISHED, Asia/Tbilisi10:00:
21Dec6b26799b0364a638b413258b;23Dec6b267a190737f89941ba7b7b;24Dec6b267af6fd3c8d0527d1ea33;25Dec6b267e721a0bd04c23f0a9d4;26Dec6b267eb84b6966122b8798f6;27Dec6b267ef512337eb1ded759cb.

AllsixindividuallyreopenedafterSave:Reel,ManualTrialchecked,Automaticpublishing,SharetoFeedOFF,AutoTrialunselected,nocollaborators/tags/mentions/hashtags; exactapprovedcaptionvisibletextanddatesverified.25/27uploadswerecorrectedclear-openingversionsLibraryv1,hashes1357996fc5fb3065b68d66618178002676a3bf7ca1e0ffb5ab40477a13127ee5and108d78ec710097321f996f91ee0afe1305d49bf44dbd21fa3cc851f73cca058e. Localuploadhashesmatchedapprovedstatebeforeupload. No identicalpublishedfile reused.

Existing22Dec10ID6b261fd3a89937fbc53304aa+18ID6b26202de646dca04bc08550preserved;daily21–27nowfilledat10:00withextra22Dec18:00. Original19Dec18and20Dec10preserved. BufferfinalQueue10/Drafts12reference-only/Sent179,Freecapacity0. RegularYoyoyoyo20Dec18MetricoolID475815196/UUID-5143242510327854955and21/24/27releasecampaigncommunicationsuntouched. Scheduledisnotpublication; requireSentandrealIGpermalinklater.

SharedMF_THETA_RELEASE_STATE.json nowv13; reviewHTMLlibfile_723400ae19a481918fe9c3b7eaad4a23,MDlibfile_0179464d5a8c8191a116878fb9405d77andprovenancelibfile_aa7691172b8c8191a5ef809ba046a1f6nowv1reflectapproval/schedules. Existingdaily10:00managementtaskupdatedinplace,nomultipleautomations; do notrestorepriorholdoraskagainfortheseexactunchanged6. Newfutureitemsstillneedexactpervideoapproval. Growthoptimizationishypothesis,notguarantee: assesswatchtime/3srate,saves/shares/matchedageandavailableprofileactions,neverinventperReelfollowerattribution.


## Community publication check —20December2026

Read current main and shared Library statev13, then live Buffer Queue/Sent/Drafts and Metricool7668005.19Dec18:00 “Who is listening?” /Plates, Buffer6b21c2620770fbd20f0c9a13, is verified published in Buffer Sent AND actual officialInstagram https://www.instagram.com/reel/DhIgIfEC8jS/ . Actual timestamp19Dec18:08:06Asia/Tbilisi; approved archive5Dec2026/PlantLovers caption, NEROLIKID—Plates added-soundtrack disclosure and websiteCTA match. Exactfile must never be republished.

20Dec10:00 “Keep the signal going” Buffer6b228367b4ba25c45b68c273 is still SENDING/processing at10:04, despite appearing under Sent181badge. Visible notice says processing/noactionneeded; no livepermalink yet, so NOTverifiedpublished and not a genuine failure/recovery case. No retry, duplicate, latecatchup or settings changes. BufferQueue8 contains exact approved21–27eightplacements unchanged;2Free slots. Drafts13=12oldreference-only unchanged plus unscheduled6b268533ae9cd962841afcee “Hear the room. feel the image.” created19Dec17:22; this additional draft was notpromoted/edited. No unapprovedfutureplacement.

Metricool confirms regularYoyoyoyo×AGAVA Visuals02 ID475815196/UUID-5143242510327854955 remains scheduled20Dec18:00PENDING, not yet due/published; configured collaborators are not confirmedsent/accepted.21Dec21 originalfront/backcarousel ID474162628/UUID6940216215253831574 and24/27/29/31releasecommunications remain intact. Six exact21/23/24/25/26/27Trial approvals remain resolved, including owner-approved21/24/27FeedOFFexceptions.18Dec collision remains historical, no move/cancel/replace.

Metricool19Dec evening snapshot1399views/1221reach/4saves/7shares/4.532saverage/38.9percent3s; Buffernewer1431/1252.19Decmorning1554/1357/6saves/5shares/4.915s/30.7percent3s. Retentionnull, perReelprofile/site/followerattribution unavailable; unequalages/refreshlatency do not support causal or matched-age timing claims. Existing10/18times retained. SharedLibrary stateupdatedinplacev14; exact hashes/captions/approvals and otherWork preserved. No new automation or schedule changes.


## 20 December 2026 — additive venue Reels, preserve existing schedules

Owner explicitly confirmed the new Reels are additions: replace nothing; keep both10:00 and10:30 placements (Asia/Tbilisi). Seven finished vertical1080×1920/H.264/30fps exports verified: five18-second Trials with different own-uploaded tracks/cut sequences, plus two24-second regular feed Reels for owner review. All25 source videos from the supplied Left Bank/Space One and Suphevs Bar folders are represented across the batch; originals untouched.

Native Buffer official channel6af7232862b70b94b01b8c7f: Queue10(full), Drafts15, Sent181. New21Dec10:30 “Hear the room. Feel the image.” ID6b268533ae9cd962841afcee and22Dec10:30 “A wall of sound. A room of friends.” ID6b27a8f64fce9e31f30c8213 are Scheduled and reopened verified with exact corrected18-second final exports. Required settings verified per item: Reel/Trial MANUAL, automatic publishing, FeedOFF, no automatic graduation, tags, mentions, collaborators or hashtags. Existing eight future10:00/18:00 placements unchanged.

New23Dec10:30 “Look closer. This sound is live.” ID6b27aa460e41bc63a6c8dd7a;24Dec10:30 “Not a backdrop. Part of the sound.” ID6b27aa86e829f67fba5f5e94;25Dec10:30 “One room. So many frequencies.” ID6b27aab5f36112d0aa14ccd0 are native dated DRAFTS, not yet queued, because Free capacity is full. Exact media, full caption, date/time and all Trial settings reopened verified. Existing daily10:00 task Automation_8eaba2a4463c8191bfec11e223790bb3 updated, still enabled,next21Dec10:00, to promote only these three exact drafts in chronological order as slots free. Never remove or replace approved existing posts, promote12oldreference-only drafts, buy a plan or duplicate published material. Publication remains unverified until actual Instagram permalink.

Two regular-feed REVIEW-ONLY drafts in Metricool7668005: Left Bank ID476829019/UUID2737835982881440096, Suphevs ID476829214/UUID-8723788062374411376. Both draft=true,autoPublish=false,FeedON. Prepared people tags/mentions/collaborators: both nitartebi,nitratebi,liameore.play;Left Bank additionally levan_shan,zamasatrippin. Re-fetched readback matches captions/media/settings. Tentative22/23Dec21:00 draft placeholders are NOT approved publication dates. Do not publish until owner reviews actual videos and explicitly approves; invitations not sent or accepted.

All seven final videos and the exact manifest/review/provenance/render script persisted in the project Library. Shared MF_THETA_RELEASE_STATE.json updated in place to version15, preserving prior history/approvals and other Work. Latest new venue manifest is MF_VENUE_REELS_MANIFEST.json; review pack MF_VENUE_REELS_REVIEW.html.20Dec10:00 historical Trial now has provider Instagram permalink https://www.instagram.com/reel/DhKNloPzk57/ (earlier10:04processingcheck preserved as history). All release campaigns and Yoyoyoyo×AGAVA regular communication preserved. No forecast or guarantee of2000 views.


## Daily community verification and exact venue draft promotion —21December2026

Current main, latest shared statev15 and MF_VENUE_REELS_MANIFEST.json read before liveBufferQueue/Sent/Drafts +Metricool7668005. Verifiedpublished with actualnativeInstagram underofficialmodular_friends:20Dec10 “Keep the signal going” Buffer6b228367b4ba25c45b68c273 https://www.instagram.com/reel/DhKNloPzk57/ actual10:02:39;20Dec18 regularYoyoyoyo×AGAVA Visuals02 Metricool475815196/UUID-5143242510327854955,Bufferimport6b27eb70e18bf540e8fdd086 https://www.instagram.com/reel/DhLEuOIQ-3Q/ actual18:04:03;21Dec10 “What happens when we listen?” Buffer6b26799b0364a638b413258b https://www.instagram.com/reel/DhMyWR_gOJQ/ . Approvedcaptions/archivecredits/addedmusicdisclosures readonactualpages. Neverrepublish exactfiles. NativeVisuals02Collaborators dialog lists y_oyoyoyoy_o andlevan_shan alongsideowner, confirming acceptedvisiblecollaborators; separateyomindlandpendinginvitationnoticeobserved, untouched.

BufferinitialQueue9/Drafts15/Sent184,1Freeslot. ImmediatelybeforebatchMetricoolre-read:21Dec21originalfront/backcarouseland24/27/29/31campaigns unchanged. Two regularvenue review drafts476829019/476829214 remain drafttrue/autoPublishfalse, placeholderdatesnotapproved. ExactSuphevs23Dec10:30draft6b27aa460e41bc63a6c8dd7a promoted INPLACE ONCE, no media/caption/date/settingschanges or newupload. Manifesthashd856087cb7551e05228358a38fd4712afdb6a691d81d57b108fb1df7e85977be maps Librarylibfile_7202bbbea0b48191810607bd963c9f50 toexistingdraft; attachedproviderasset6b27aa263bc763acbf48226d unchanged before/after. No newbytehashverificationclaimed or restorationneeded. BeforeSchedule andafterQueueEditPostreopen:Reel/ManualTrial/Automatic/FeedOFF/AutoTrialunselected,nocollaborators/mentions/hashtags/peopletags,exactfullapprovedcaption,23Dec10:30Asia/Tbilisi. Queuearticle retainedsamepostID; footerSave/MoveToDrafts verifiednativeScheduled,notpublished.

FinalQueue10/full,Drafts14=12oldreference-only +exactapproved24Dec10:30ID6b27aa86e829f67fba5f5e94 and25Dec10:30ID6b27aab5f36112d0aa14ccd0 capacitydrafts. These two remainDRAFTS; nextdailycheckpromotesearliestfirstaspostsfreecapacity.21Dec10:30LeftBanknotyetdueat10:07check,remainsnativeScheduled. Allremaining10:00/10:30/18:00schedulespreserved;no removal/cancel/move/replace/recovery/duplicate/paidplan orautomationchange.

Metricool20Dec10Trial217views/196reach/0save/share/2.908savg/22.5percent3s;Visuals02regular1072views/553reach/2saves/2shares/4.979savg/21.3percent3s. Differentages/formats/refreshlatency prohibitcausal timingconclusions. Retentionnull,perReelfollower/profile/siteattributionunavailable;today10Trialnotreturnedissingnotzero. Existingapprovedmedia/timesunchanged;futureeditsmaytestlegiblecontinuousopeningonlyafterexactapproval. SharedLibraryMF_THETA_RELEASE_STATE.json updatedinplacev16withliveevidenceandremainingdrafts,preservingotherWork. Ongoingdailyexistingtaskretained.


## Community verification and remaining venue draft promotions — 22 December 2026

Read current main, shared Library state v16 and exact venue manifest before live Buffer Queue/Sent/Drafts and Metricool 7668005. Initial Buffer Queue9 / Drafts14 / Sent190; one free slot while today's10:00 item was Sending. Verified actual publications in Buffer Sent AND official Instagram:
- 21Dec10:30 Left Bank “Hear the room. Feel the image.”, ID6b268533ae9cd962841afcee: https://www.instagram.com/reel/DhM1xX8hXAo/ . Actual10:32:01; approved venue/date/visual credits and Massive added-soundtrack disclosure match.
- 22Dec10:00 “Three players. One conversation.”, ID6b261fd3a89937fbc53304aa: https://www.instagram.com/reel/DhPXO5bO2TK/ . Initially Sending, only marked published after Sent and actual native permalink; TusY/MF011 credits and Radio1 disclosure match.
- 21Dec21:00 Vol.1 original front/back carousel, Metricool474162628/sameUUID6940216215253831574 and Buffer import6b29f0fb0c7712ffbd44cf0d: https://www.instagram.com/p/DhN-l37jiyR/ . Actual Buffer time21:08; original front cover and approved Coming Soon caption visible. Read-only release verification; no campaign modification.

Metricool re-read immediately before promotions; campaign24/27/29/31 entries unchanged, regular venue review drafts476829019 and476829214 still draft=true/autoPublish=false. Promoted exact24Dec10:30 draft6b27aa86e829f67fba5f5e94 IN PLACE ONCE. As today's10:00 item completed, one further slot became available; promoted exact25Dec10:30 draft6b27aab5f36112d0aa14ccd0 IN PLACE ONCE. Both full approved captions/date10:30Asia/Tbilisi, Reel/ManualTrial/Automatic/FeedOFF/AutoTrialunselected/no collaborators/tags/mentions/hashtags inspected before save and individually reopened afterward. Same native post IDs retained and Queue article dates confirmed. Attached provider media retained:24Dec6b27aa69e1125a231dd00694;25Dec6b27aa9d437a3cfb8ff8b0c5, mapped to exact approved Library IDs/SHA256 in manifest. No new upload, restoration, media substitution or fresh byte-hash claim.23Dec10:30 was already scheduled yesterday and left unchanged.

Final Buffer Queue10/full / Drafts12 old reference-only / Sent191. All five additive venue items are now native scheduled or verified published; no approved capacity draft remains. Existing22Dec10:30/18:00 and all future approved10:00 posts unchanged. No removal, cancellation, move, replacement, duplicate, recovery, paid plan, feed-review publication or automation change. Keep ongoing publication verification; do not disable merely because this scheduling step is complete.

Near matched ages (~30min difference),21Dec10 Trial:259views/219reach/6.028savg/43.4%>3s;21Dec10:30 venue Trial:139/133/2.353savg/18.7%>3s, both0saves/shares in Metricool. Small observational samples support testing clearer continuous opening shots in future exact-approval drafts; they do not isolate timing/edit/source causes or justify changing approved files/times. Retentionnull; per-Reel follower/profile/site attribution unavailable; today's missing analytics are not zero. Initial Instagram media-load errors cleared on subsequent normal player reads, not provider publication failures. Existing shared state updated in place to v17 with evidence and exact remaining schedules, preserving concurrent Work.


## Community verification access interruption — 26 December 2026

Read current main and shared Library MF_THETA_RELEASE_STATE.json v17 (last modified22Dec), plus the exact venue manifest. Existing recorded evidence confirms all three Suphevs capacity drafts were already promoted in place21–22Dec; do not upload/promote them again. This run could not verify live Buffer Queue/Sent/Drafts because its browser environment is offline and browser tools are unavailable. Metricool7668005 scheduled/history requests did not return a usable result after execution-runtime interruptions. Therefore publication of23–25Dec venue Trials and current26–27Dec status remains UNVERIFIED in this run; no public permalink or failure is inferred from old schedules. No posting, recovery, catch-up, schedule/media/caption change, duplicate or feed-review publication was attempted. All past target times require an actual provider-history check before any recovery; do not backdate. Preserve two regular venue review holds and release campaigns. Shared Library v17 was not replaced because the execution environment required for validated local writeback is offline. This is an access interruption, not evidence of provider publication failure; retain the existing task for continuation when access returns.


## 27 December 2026 — archive and combined newsletter completed

- Owner requested immediate completion of past events including DIGITALES today. Confirmed local time was after the published 21:30 programme end. Both builders ran successfully; main commit 59a8b366616c803593feb7e22ac80af95aa1b568 deployed successfully (Pages run 52160916502).
- Public EVENTS feature: DIGITALES 27Dec, followed in Show More by SELECTOR 23Dec, Tete Noise 17Dec, Lumos13Dec. 25 non-numbered records; 14 numbered editions preserved. Both original posters and historical pages remain. Removed elapsed entries from Upcoming/Tickets; Vol.1 front/back carousel and current MANIPURA video preserved.
- The 24Dec archive automation attempt had failed and made no commit. Archive work has now been finished directly; the limited automation Automation_4f3d84af4e2c81918384650a08061c8a was paused after completion to prevent unnecessary 28Dec replay. Broad website monitoring stays paused.
- Official Luma calendar cal-SofAFcHNVAB77BL native Published history checked; no prior SELECTOR/DIGITALES message. Old draft emdraft-IrNqQcijRu4B89n was still unsent. Since both dates elapsed, that SAME draft was updated to bilingual archive recap (no future invitation or registration CTA), subject “Modular Friends — SELECTOR & DIGITALES / დეკემბრის არქივი”. Native Send Now completed 27Dec2026 23:40 Asia/Tbilisi, Everyone17, Published / Sent18 (provider count; individual delivery unverified). DO NOT resend or recreate this newsletter. Native history: https://luma.com/calendar/manage/cal-SofAFcHNVAB77BL/newsletters .
- Official calendar future-events lookup returned no entries. Do not infer approval to publish unfinished Nakadi artwork or unverified future events.


## Permanent event communication and learning archive — owner update 27 December 2026

- Do not repeat the post-factum recap pattern used for SELECTOR/DIGITALES. New authorised event publication is incomplete until its one bilingual Luma newsletter is actually saved in native Scheduled state and verified with send time, audience and provider ID. Schedule immediately in the same publishing workflow, normally for the day before at10:00 Asia/Tbilisi. If announced late but still future, send before event start; if already started/ended, never send a catch-up invitation or substitute recap. Report misses to owner only. Read content/communications-policy.json; native draft is NOT a scheduled send. Deduplicate native Scheduled/Published history, preserve unsubscribe handling and no registration CTA.
- Existing automation Automation_4f3d84af4e2c81918384650a08061c8a was repurposed, not duplicated, for event lifecycle + learning classification + timely native newsletter management. Daily09:00 Asia/Tbilisi is backup monitoring, not a substitute for immediate scheduling in each publication workflow. Unrelated release/YouTube/Instagram automation unchanged.
- About Workshops & talks now links to /workshops/. The page is built by scripts/build-workshops.py from canonical content/site-updates.json and content/event-archive.json; it does not keep a separate manually copied event list. build-site-updates.py invokes it automatically. Generated content/workshops-index.json records source_event_id for each entry.
- Explicit learning_categories (workshop,lecture,talk,meetup) mirror the full event; learning_activities holds individually timed learning parts of festivals. These remain alongside standard Upcoming/Events, not a replacement. Preserve categories in archived records and reuse original event media. Future activities appear under Upcoming on /workshops/; elapsed ones newest first under Past Activities.
- Initial three verified records: DIGITALES27Dec2026 Introduction to Modular Synthesis16:30–17:30, AGAVA×SpilledAmbiences; RebelStudioBatumi26Dec2026at20:00, WaywardAtom/NikaGogiashvili, ModularFriends support, @aristo.catt photography and lighting; Meetup5Dec2026at16:00. Owner confirmed Batumi26Dec after source caption's ambiguous11.26; do not infer its date from documentation publication. Source announcement https://www.instagram.com/p/DhYCBGNoNte/ and documentation https://www.instagram.com/p/DhcfUdZDYo6/. Original workshop photo reused as assets/workshops/rebel-studio-batumi.webp. No invented finish time, street address or ticket price.



## 2026-12-29 — Trial growth campaign and YouTube conversions (owner-authorized)

Latest owner clarification supersedes all earlier per-video Trial editorial gates: “Trial ზე არ გჭორდება დადასტურება მხოლოდ იმაზე რაც ჩანს პროფილზე”. Authorized native Trial Reels need no further per-video confirmation; profile-visible/feed publications still require owner review. An earlier automatic approval rejection of the first Trial was resolved by this explicit subsequent clarification, after which the SAME exact existing first draft was legitimately published. Do not restore obsolete Trial holds or automatically graduate Trials to the profile.

Analysis reference:27Dec native Trial https://www.instagram.com/reel/DhcPKRyqVk6/ —4707views,4017reach,193likes,14saves,18shares,5.421s average watch,42%>3seconds. Account27Dec gained76/lost1, account-level only; no causal or per-Reel follower attribution. Winning design hypotheses: real shared playing/people in opening, legible welcoming hook, contrasting hands/instruments/performances, continuous supplied radio audio, one destination CTA. No guaranteed view/follower results. Suggested times are Metricool general-network weekday weights, not verified personalised audience-online times.

Twenty distinct final18s1080x1920/H264/AAC/CFR30fps exports created,540frames each/full decode passed, all20 unique cutlists/opening source+time/audio excerpts, safe text margins, own supplied material only. All persisted in Library. Authoritative exact full captions/media hashes/LibraryIDs/nativeIDs/targets: MF_GROWTH_20_MANIFEST.json libfile_ead4b79281a4819197feb55db5520813; viewing pack MF_TRIALS_29DEC_07JAN.html libfile_59759b6349b48191ab36dd0bb73bf5e8. Window29Dec2026–7Jan2027 inclusive,2/day:10:00AM and18:00PM, Friday17:00PM; first morning passed so owner-requested first published now, not backdated.

GROWTH_01 actually PUBLISHED and real Instagram permalink verified29Dec11:44Asia/Tbilisi: https://www.instagram.com/reel/Dhhkd1BqaoV/ ; nativeID6b33620306ddc7d2c4f8858b. Ten further exact posts GROWTH_02–11 are nativeScheduled, each individually reopened readback time/caption/media/settings. Nine GROWTH_12–20 are exact dated nativeDrafts pending Free10-slot capacity; a draft is not scheduled. Preserve12old reference-only drafts. Never replace/cancel current queue or other campaigns to free space.

Second requested task: create new Trial versions of the top3 eligible evergreen feed Reels, targeting YouTube subscriptions. Original grid/feed publications preserved unchanged; these are new edits, not in-place conversion or deletion. Cumulative29Dec source views: MANIPURA × AGAVA × Spilled Ambiences2795; TECH2 / SHOTA × AGAVA2629; MANIPURA × NEROLIKID × AGAVA2544. Next2515-view item excluded because it invited people to a past4Dec event. Each new18s Trial keeps original supplied audio, reordered visual excerpts, artist credits and one full-work/subscribe YouTube CTA; full video URLs verified from official site/release register. New final versions all QA passed,540frames,18.000s,full decode/text-width and sparse visual checks.

| Item | Target Asia/Tbilisi | Native dated draft | Final Library media v1 | Full YouTube work |
|---|---|---|---|---|
| YT_CONV_01 | 2027-01-08 17:00 | 6b336cb33f9cd9d601238e72 | libfile_0f0582125b3081919f565139cc370cee | https://www.youtube.com/watch?v=oPg_h5UAO7Q |
| YT_CONV_02 | 2027-01-09 18:00 | 6b336cfb38756a88117dfc29 | libfile_3081c919438c819189ebd82dc0d99801 | https://www.youtube.com/watch?v=kHvkMxRwWqA |
| YT_CONV_03 | 2027-01-10 18:00 | 6b336d40e61f3a13fa267692 | libfile_3041fde845ac81919b4db205b248dac0 | https://www.youtube.com/watch?v=6tXutlr-kkI |

All3 saved and reopened: exact caption/date/media, ManualTrial, Automatic publishing, FeedOFF, AutoTrial graduationOFF, no hashtags/mentions/collaborators/tags. Current official Buffer6af7232862b70b94b01b8c7f counts Queue10/Drafts24/Sent217 (drafts12old references +9GROWTH +3YouTube). New3 are dated drafts pending capacity, not yet nativeScheduled. Their full caption/hash/provenance manifest: MF_YOUTUBE_TRIALS_JAN08_10.json libfile_8102e739dac0819186c1ee1b925f4d77; viewing pack libfile_77a0f2aef19081919af2235945c6f477.

ONE finite capacity-fill task Automation_ca90b8929eb88191bfa4ec702ebc4f58 enabled and updated/readback verified: daily08:30Asia/Tbilisi30Dec2026–11Jan2027 COUNT13. Scope exactly23 authorized assets; promote only these12 exact dated drafts chronologically as existing posts clear slots, early enough before targets, preserve dates/settings, check ID/hash/provider duplicates before writes, verify native scheduling readback then actual Instagram permalink after publication. No blind retry on PENDING; no catch-up/backdating. Final11Jan run checks last10Jan publication. Does not re-enable old paused Automation_8eaba2a4463c8191bfec11e223790bb3 or touch unrelated jobs. Preserve Vol.1 regular communications29/31Dec21:00, historical/cancelled/inactive posts, other creators' work, no payment/account/FB changes. Shared canonical state libfile_b2253adb3a14819181673d62e351101c updated using expectedv18→v19, preserving prior releases. No website content changed.



## LEARN and combined CONTACT — owner approved 29 December 2026

- LEARN (/learn/) replaces UPDATES in every public primary menu. CONTACT remains the single destination for contact, booking and newsletter/calendar follow information. Keep the old homepage #newsletter anchor inside CONTACT for incoming links; do not recreate a separate Updates section.
- LEARN uses the same verified learning activity records and lifecycle as /workshops/. Existing workshop links stay valid. Current activities: DIGITALES27December, RebelStudio26December, Meetup5December. Courses & Guides and Learning Resources are explicitly in development; do not invent products, prices, launch dates or purchase links.
- scripts/build-workshops.py builds both learning routes and invokes scripts/build-navigation.py. Primary navigation derives from current index.html and applies to Shop, learning routes, Vol.1, privacy and historical event pages. Keep every internal navigation link in the same tab. Standalone pages use assets/site-navigation.css and the existing shared mobile toggle script. Do not overwrite other Work content with old source snapshots.
- The Luma calendar remains the active subscription mechanism, including its consent/unsubscribe handling. No messages or new mailing automation were sent/created by this navigation change.


## LEARN presentation — owner update 29 December 2026

- Use white or black only for the learning page background; do not restore the previous warm grey/beige. assets/learn.css owns the LEARN presentation.
- Intro/supporting copy is compact. Past activities form three equal desktop columns, with 230px uncropped image areas and 24px titles; collapse to readable single-column cards on phones. Keep original media, descriptions, source links and chronological order.
- Courses and purchasable digital learning resources have first position above Workshops & Talks / Past Activities. Replace the honest in-development notices with confirmed available products when ready; never append purchasable products below the archive, fabricate availability/prices, or add dead purchase links. This update publishes no products or payments.


## Mobile verification is mandatory — owner update 29 December 2026

Every website edit must adapt and verify affected mobile pages as well as desktop. Follow AGENTS.md. Use the unlisted noindex /tests/responsive.html preview for actual 320/375/390/430px page viewports, plus tablet768 and desktop1280. Check overflow, legibility, image proportions, tap targets, menu close/reopen/navigation and product-first ordering. Never report desktop-only checks as mobile verified. LEARN mobile CSS and its sticky-header anchor offset are maintained with the shared navigation; preserve white background and verified archive information.


## 30 December 2026 — exact 23-asset Trial capacity check

Read shared state v19 and exact GROWTH20 / YT_CONV3 manifests before live official Buffer6af7232862b70b94b01b8c7f Queue/Sent/Drafts. Initial Queue9/Drafts24/Sent220. GROWTH_02 native6b33657bf08737390fe5bcb3 actually published29Dec18:04 (provider minute readback), confirmed in Buffer Sent and opened official Instagram https://www.instagram.com/reel/DhiPva-RieQ/ with full approved caption/credits and original audio29946231725017532. GROWTH_01 remains verified https://www.instagram.com/reel/Dhhkd1BqaoV/ . No publication failures, backdating or retries;30Dec10:00 item not yet due.

Promoted ONLY earliest existing GROWTH_12 draft6b3367f283a7a7a2b9e0f72a IN PLACE ONCE to2027-01-03 18:00 Asia/Tbilisi. Checked unique nativeID in DOM, manifest hash7b88f14f6671aa2dc199ec0af6b4c323403432564275574559296ccc957cb969 / Librarylibfile_514d8f831a888191acbbad18f5308a4d and provider history before scheduling. Full exact caption/media/date/settings read before promotion and Queue Edit Post reopened afterward: Reel/ManualTrial/Automatic/FeedOFF/AutoTrialunselected/no collaborators/tags/mentions/hashtags, Save + MoveToDrafts confirm nativeScheduled. Same attached provider video6b3367df366ceb3c11b435b0 retained; no new upload, substitution, recreation or fresh provider-byte SHA claim.

Final Queue10/full/Drafts23/Sent220. Campaign totals:2 confirmed-published,10 nativeScheduled,11 dated drafts pending capacity (GROWTH13–20 plus3YT_CONV).12 old reference-only drafts remain untouched. Next capacity item GROWTH_13 native6b3368179a2952a09ce44d24 target4Jan10:00; fill early when slot opens, then remaining exact items chronologically. Original feed/grid, other schedules, Vol.1 communications and unrelated automations preserved. No website content changed.

Fresh Metricool7668005 cumulative snapshot: GROWTH01 1456views/1285reach/3saves/8shares/4.160savg/5400.781swatch/33.2%>3s; GROWTH02 273/238/1/0/3.754savg/897.418swatch/34%>3s. Both younger than24h: not matched24/48h results, no comparative winner or follow attribution. Retention null; per-Reel follows unavailable.29/30Dec account evolution returned zeros, treated as unavailable/incomplete rather than true zero followers/growth. Buffer analytics lagged Metricool. Preserve exact approved edits/times. Canonical shared state updated with this evidence using expectedv19; no duplicate content created.


## 31 December 2026 — authorized Trial capacity check

Read canonical statev20 and exact20-asset manifest. Buffer initialQueue8/Drafts23/Sent223. Verified GROWTH03 native6b33660e912b1a205d463364 https://www.instagram.com/reel/Dhj9jiVv2Xd/ and GROWTH04 native6b33663d5b08207a8d30d404 https://www.instagram.com/reel/Dhk00vlvP5j/ in Sent and opened actual official Instagram players/full captions/credits. No failure/retry/backdate.

Promoted existing exact GROWTH13 native6b3368179a2952a09ce44d24 and GROWTH14 native6b33684b38be4842fd0c075f IN PLACE ONCE, target4Jan10:00/18:00Asia/Tbilisi. Manifest SHA256 c0852d859c1b58a8400831a90eae394648a4efb29c9173569ec8090a88f93f8b / 21870724e8dd6d96699ce9a716b0af7cf7260221b4aaf4af88fdf9e52f2449bd preserved. Attached provider media6b3368044fa709dd8388d391 / 6b33683b4fa709dd8388d3d6 retained, no upload or fresh bytehash claim. Both individually reopened from Queue: exact caption/video/date, Reel/ManualTrial/Automatic/FeedOFF/AutoTrialOFF/no tags mentions collaborators hashtags; Save+MoveToDrafts footer confirms scheduled. FinalQueue10/Drafts21/Sent223; campaign4published/10scheduled/9capacitydrafts;12oldreference drafts untouched. NextGROWTH15Jan5at10:00. Originals, Vol.1, paused task, unrelated automations and website content unchanged.

Fresh Metricool cumulative GROWTH01:1611views1420reach3saves9shares4.233savg32.7%>3s;02:444/405/1/0/4.338s/33.2%;03:286/259/2/0/3.529s/33.6%;04:574/499/1/1/4.455s/42.8%. Different ages/refresh latency, not exact matched24/48h ranking.29Dec account1704followers,24gained2lost; perReel follows unavailable, no single-video attribution. Shared state replaced using expectedv20, prior work retained.


## Owner-requested continuation — 31 December 2026

- Instagram: GROWTH_05 confirmed published in Buffer Sent, exact caption and actual permalink https://www.instagram.com/reel/Dhmib15CNP0/ . Buffer displayed sent10:04 for scheduled10:00 Asia/Tbilisi; native Instagram timestamp was not independently checked. Initial Queue9/Drafts21/Sent224.
- Promoted existing GROWTH_15 (native6b33686d8e3b50bcf57c5c95) in place to5Jan2027 10:00 Asia/Tbilisi. Queue row then reopened composer confirmed full caption, video, Reel / Manual Trial / Automatic / FeedOFF; no automatic graduation, hashtags, mentions or collaborators. No reupload or new byte-hash assertion. Final Queue10/Drafts20/Sent224. Exact23-asset campaign now5published/10scheduled/8capacitydrafts;12old reference-only drafts preserved. Next GROWTH_16,5Jan18:00. Shared state libfile_b2253adb3a14819181673d62e351101c savedv22.
- YouTube: third registered Short xgYGm85XpW4, “How Does a Room Become a Jam? | Modular Friends”, verified in official public Shorts grid. Batch now3published/4future scheduled; reserve remains READY. Exact official vidIQ connection mfmodularfriends@gmail.com returned53subscribers,3115lifetime views,29public videos,0credits. No attribution or exact-age metrics inferred; browser signed out and native Related Video remains unverified. Registry libfile_fbad1c3227c88191b055b0f0ee4e1ba7 savedv7. No uploads or schedule edits.
- Learn: recovered and updated private first-reader file MF_Sound_01.html, libfile_075faf47a33c819197cc9767f41f03ed v1. Improved bilingual Contents label/test note, audio pressed-state accessibility, stop-on-hidden, narrow-screen header wrapping and minimum control height. Node VM tests verified120reader routes,292internal links,82PNGsignatures and38mocked audio schedules/play-stop states. These are functional checks, not browser or listening evidence. Cloud Browser rejects file URLs, so current revision has no visual viewport or physical listening sign-off. Independent editorial/subject review still pending. QA file libfile_65c54fb72fc881919533f7b70efd0d0c v0 records limitation. No book publication, sales or live website layout changes; existing Learn layout remains intact.


## Year-end post — published 31 December 2026

Owner approved the final monochrome modular-cable graphic and bilingual caption, explicitly Georgian first then English, for immediate regular feed publication. Final artwork is Library libfile_5331fd1ae2ac8191b6ae7f229911d259 (Modular Friends2026Year Review.png), exact source local export exec-447859e4-07df-4338-bb50-6123ceaf4c6a.png. Poster lists generic1Festival/1Session without Stockton/TOFU specifics.

Published exactly once via official native Buffer channel6af7232862b70b94b01b8c7f, Post/Automatic/Now. Actual Instagram permalink https://www.instagram.com/p/Dhm9fu6m2pS/ verified directly live; Buffer Sent225 displayed31Dec13:59Asia/Tbilisi. Existing Queue10/Drafts20 retained, no unrelated campaigns changed.

Native Instagram Awaiting responses dialog verified five collaboration invitations: wayward.atom, spilled_ambiences, zamasatrippin, shotik_oo, nerolikid. All pending at check; no claim of acceptance. AGAVA/levan_shan is not a collaborator and is image-tagged. Image tags saved and visible live: levan_shan, _____t___u___s__a__, yamadatesla, theta_vi, yomindland. Caption contains20verified artist mentions, with AGAVA intentionally also in image tags. Exact approved gratitude to musicians/visual artists/organising team/listeners and Vol.1 coming-soon copy preserved, KA first/EN second. Artist names without verified handles not guessed.

Native Instagram composer failed before publication with Something went wrong; no share attempted there. vidIQ image upload succeeded at0credits (image04dd41d0-1033-49de-93da-da31dc4170b7), draft validation rejected5collaborators (max3); no draft or post created via vidIQ. Buffer supports5collaborators and was used for the sole actual publication. Native photo editor supports20tags; caption supports20mentions, so final distribution is20caption mentions plus5image tags. Do not duplicate or republish this year-review post.


## 1 January 2027 — exact 23-asset Trial check

Read canonical shared state v22 and both exact manifests. Official Buffer channel 6af7232862b70b94b01b8c7f initial Queue9/Drafts20/Sent229; Sent history contains the six due campaign Reels once each, GROWTH01–06. GROWTH06 native6b336695f7f5188214d95699 published31Dec18:13:05 Asia/Tbilisi (Metricool UTC timestamp converted); actual official Instagram player and full caption/credits opened and verified: https://www.instagram.com/reel/DhnaB15O_Wm/ . GROWTH05 remains https://www.instagram.com/reel/Dhmib15CNP0/ . No failed or pending campaign post was retried.

Promoted ONLY exact existing GROWTH16 draft native6b336891e0c8933bdcf321c6 in place, target5Jan2027 18:00 Asia/Tbilisi. Unique native DOM ID and Queue/Sent/Drafts history checked; manifest SHA256 c7a093550e39eb93889c8f8fe0dfc4e44ec1a4776ed52f9d001be54bec8dc8bd / Librarylibfile_5c3640a1de24819184e9613b6abd480f retained. Exact full caption, attached video and date/settings read before promotion; reopened from Queue as Edit Post with Move to Drafts / Save, Jan5 18:00, Reel/ManualTrial/Automatic/FeedOFF/AutoTrialOFF/no tags mentions collaborators hashtags. Same provider video6b33687cad5661ec9cd76607 retained before/after, no upload/recreation/substitution or fresh provider-byte SHA claim.

Final Queue10/full/Drafts19/Sent229. Exact campaign:6 confirmed published,10 native scheduled (GROWTH07–16),7 dated capacity drafts (GROWTH17–20 +3YT_CONV);12 old reference drafts untouched. Next GROWTH17 native6b3368be3f9cd9d6012356d3,6Jan10:00. Friday GROWTH08 remains manifest17:00. Original grid, other posts, Vol.1, paused task and unrelated automations preserved. Website content unchanged.

Fresh Metricool7668005 cumulative snapshot (not exact matched24/48h), columns views/reach/saves/shares/avgWatchSeconds/totalWatchSeconds/>3sPercent:
GROWTH01 1615/1423/3/9/4.234/6088.510/32.7;
02 446/406/1/0/4.344/1768.268/33.5;
03 322/299/3/0/3.483/1048.545/33.6;
04 1144/1001/1/3/4.684/4904.811/43.8;
05 312/281/0/0/3.295/949.196/28.1;
06 1868/1608/5/4/4.202/6909.156/35.1.
Instagram live06 showed98likes/7shares versus lagged Metricool83likes/4shares; keep source distinctions. Retention null. Latest available account day30Dec1739followers/27gained/0lost;29Dec1704/24/2. No per-Reel follower attribution, causal claim or outcome guarantee. Unequal post ages and refresh latency prohibit matched24/48h ranking; no exact checkpoints fabricated.

## 2 January 2027 — exact Trial capacity check

Read shared statev23 and exact manifest. Official Buffer initialQueue8/Drafts19/Sent233. GROWTH07 native6b3366c702140cb0bb79ca23 actual https://www.instagram.com/reel/DhpHSJ1M_tB/ and GROWTH08 native6b3366f7e0c8933bdcf30c34 actual https://www.instagram.com/reel/Dhp33KeMAJ_/ verified in Sent and actual Instagram players/full approved captions/credits. Metricool timestamps Jan1 06:03:52/13:09:52UTC (10:03:52/17:09:52Asia/Tbilisi). No failure/retry/backdating.

Promoted ONLY exact existing GROWTH17 native6b3368be3f9cd9d6012356d3 and GROWTH18 native6b3368e8f7f5188214d971a1 in place to6Jan10:00/18:00Asia/Tbilisi. Unique nativeIDs/provider history and saved caption/media/settings checked, manifest hashes2597215ec777ea274e6459285cea7614794e22feccff4110626663f3bd012568 /2b13c05817bc317eb960a52885764a63bf29d4451b57ef4d99f3a11f89ec0661 retained. Both reopened from Queue: EditPost/MoveToDrafts/Save, exact full captions/video/date, Reel/ManualTrial/Automatic/FeedOFF/AutoTrialOFF/no tags mentions collaborators hashtags. No new upload/recreation or fresh provider-byte hash assertion.

FinalQueue10/full,Drafts17,Sent233. Campaign8confirmed published/10nativeScheduled/5dated capacity drafts (GROWTH19–20 plus3YT_CONV).12historical reference drafts preserved. Next GROWTH19Jan7at10:00. Original grid/feed, other campaigns and automations, paused task and website content untouched. Canonical state saved sameIDv24.

Fresh Metricool cumulative06:2422views/2132reach/5saves/7shares/4.154savg/8953.377stotal/34.2%>3s;07:1197/1054/3/2/4.612s/4940.105s/41.8%;08:149/137/0/0/2.843s/398.140s/24.6%. Not matched24/48h checkpoints; different ages and provider lag prevent causal ranking. Latest account day31Dec1758followers,32gained0lost; perReel follows unavailable and no attribution or guarantees. Full8Trial metrics retained in canonical state.
