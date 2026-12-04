# ShowAllEntityData — What's new

What changed for you in each published release, newest first: new pages, new features and fixes, in plain words. The technical details of every single version are in the [full development log](ShowAllEntityData_CHANGELOG.md).

Releases up to 9.99.746 have no notes of their own here; the development log has them.

---

## 9.99.1708 — 4 December 2026

*Changes since 9.99.1167.*

This is a big one: about two months of work and over 530 changes to
SAED, short for ShowAllEntityData, the script that turns MusicBrainz's paged
lists into one table you can filter and sort.

### The highlights

* **The ☰ SAED menu**: everything the script adds to a page heading is now one button with one menu.
* **Release pages, done properly**: a MusicBrainz release page gets its cover art, its live-concert checks, its credits as tables and work suggestions. The same layout now serves detail pages on the other sites too: a Discogs release, an archive.org recording, a setlist.fm setlist.
* **A preview for almost every link**: rest the pointer on a link for a card, press Space for a window you can browse in.
* **The script on other sites**: **Discogs**, **setlist.fm** and the **Internet Archive** (archive.org), which many MusicBrainz editors use every day, and for die-hard Bruce Springsteen fans springsteenlyrics.com, Brucebase, jungleland.it and brucespringsteen.it.
* **Discogs keeps working**: Discogs began requiring a login for its data in December 2026; the script now signs its own requests with its own Discogs application, so Discogs cards, images and tables load with no setup from you.
* **Pictures everywhere**: a full-screen artwork viewer, and cover art, scans and photos with cards and galleries on every supported page.
* **Working with majkinetor's userscripts** (String Theory, Event Horizon, ISRC Scout and more): a shared MusicBrainz request budget, and no more clashing keys or players.
* **The sidebar, reorganised**: remembered sections, links grouped by kind, and the sidebar's facts next to the page's data.
* **Relationships as tables**: lists of relationships become tables you can filter and sort, on almost every kind of page.
* **⚠️ WARNING / ❌ ERROR menus**: the page tells you what is wrong with its data, and one click shows only those rows.
* **YouTube in place**: videos play where they are listed.
* **Editing history in a window**: an entity's or editor's edits, open edits and ready-made edit searches, without leaving the page.
* **The tables or the original page**: switch back to MusicBrainz's own page and return to your tables, as often as you like, without a reload.

### Your settings and this update

**You don't have to do anything.** This release adds 285 settings, all
arriving at their defaults, and removes 6. ⚙️ Settings gains fifteen
sections: ⚠️ FINDINGS, 🎫 EVENT PAGE, 🔗 RELATIONSHIP SECTIONS, 🎼 RECORDING OF
COLUMN, three for the previews (🔎 LINK PREVIEWS ON MUSICBRAINZ, 🔎 EXTERNAL
LINK PREVIEWS, 🔎 EVERY PREVIEW), 🔤 TITLES ON THE OTHER SITES, and one for
each other site.

Six defaults changed, all of them colours that go with the new "Liner notes"
look of the script's tooltips. **These reach you automatically, unless you set
them yourself.** If you picked one of these colours, you keep yours.

| Setting (as it appears in ⚙️ Settings)       | Section                 | Old                    | New                         |
|----------------------------------------------|-------------------------|------------------------|-----------------------------|
| Row-count tooltip — background color         | 💬 TOOLTIPS             | dark (#1e1e2e)         | **cream (#fbf8f1)**         |
| Row-count tooltip — foreground (text) color  | 💬 TOOLTIPS             | light (#cdd6f4)        | **dark (#2b2622)**          |
| Relationships rich tooltip: background color | 🔗 RELATIONSHIPS COLUMN | white (#ffffff)        | **cream (#fbf8f1)**         |
| Relationships rich tooltip: text color       | 🔗 RELATIONSHIPS COLUMN | black (#000000)        | **dark (#2b2622)**          |
| Main performer role colour                   | 🎨 ARTIST ROLE COLOURS  | bright green (#57ff5a) | **darker green (#2e7d32)**  |
| Guest performer role colour                  | 🎨 ARTIST ROLE COLOURS  | orange (#e07000)       | **darker orange (#b35900)** |

**Six colour settings are gone**, because their buttons are now rows of the
☰ SAED menu: "Stop button colors", "Settings ⚙️ button colors", "Help ❓
button colors", "Button divider style", "Save button colors" and "Load button
colors". If you had picked your own colours there, they are lost. "Toolbar
menu button colors" is now called "SAED button colors".

**Switched on by default, in case you'd rather not have them**, each one
checkbox away: the link previews (🔎 sections; "Show every preview on a plain
hover (without Ctrl)" turns plain-hover cards off), the ⚠️ WARNING / ❌ ERROR
menus and their cell tints (⚠️ FINDINGS), Sticky Page Headers and Sticky
Filter Bars (📌 TABLE STICKINESS), the sidebar additions and "Entity pictures
from its links" (⭲ COLLABSABLE SIDEBAR), "Re-check older kept relationships in
the background" (🔗 RELATIONSHIPS COLUMN), YouTube in place and its still
frames and "Reuse a Discogs token from majkinetor's scripts" (🔎 EXTERNAL LINK
PREVIEWS), "Read the Brucebase feed on MusicBrainz too
(events and works)" (📚 BRUCEBASE), and **every other site**. The other sites'
switches act only on those sites: nothing changes on MusicBrainz either way.
Phones and tablets have their own switches ("… on touch devices"), which are
off.

**About requests and privacy**: previews ask MusicBrainz (or the linked site)
for data, at MusicBrainz's pace of about one request a second, and keep the
answers in your browser. A site never contacted before is asked only when you
press Space or a button, never on a mere hover. Three of them are new kinds
of request worth knowing about:

* the Relationships column re-checks answers it has kept for more than a week, in the background, at most 100 a page and one a second;
* an area's window asks Wikidata for its map, flag and coat of arms, and on the other sites a window's country flags come from flagcdn.com;
* the Brucebase checks read one small file from GitHub (the "Brucebase feed"), at most once a day, when you press a button on Brucebase or on a MusicBrainz event or work list or page.

Requests to other sites are sent without your cookies, with three exceptions,
each made only when you open a window: a Discogs release's image editor is
read with your Discogs login, a MusicBrainz page's history opened from another
site with your MusicBrainz login, and setlist.fm's search pages with your
setlist.fm cookies.

**Two optional keys worth storing**, both in ⚙️ Settings → 🔎 EXTERNAL LINK
PREVIEWS. Each is free and takes a minute to get:

* **"Discogs personal access token (optional)"** --- Discogs links now work with no token at all, because the script signs its requests with its own Discogs application. A personal token (discogs.com → Settings → Developers → "Generate new token") gives you a private budget of 60 requests a minute instead of sharing the script's, which helps most on long Discogs loads. If you also run majkinetor's "Musicbrainz Toolset" and set a Discogs token there, the script reuses it when your own is empty, so you only set it up once (a switch in the same section turns that off). A long Discogs load says first how many requests it takes, and the 🖼 gallery also how long it would take.
* **"setlist.fm API key"** --- get one at setlist.fm → Settings → API. With it, a setlist, an artist's or a venue's setlist.fm link gets a full card and window: the songs by set, the encore, covers with their original artist linked to MusicBrainz, guests, songs from tape, the show's notes and set times, and an artist's or venue's setlists 20 at a time or all at once. Without it, only setlist.fm's tour, search and festival links have such a card. A key allows 1,440 requests a day, and the window counts them for you.

Both are sent only to their own site (api.discogs.com, api.setlist.fm), shown
as dots in the dialog, never written to a saved configuration file, and left
as they are when you load one.

**The library comes along.** Settings with a fixed set of choices are now rows
of buttons, and the new 🧾 Activity log has its own window; both come from the
current VZ_MBLibrary, published together with this release. With an older
copy, those settings show as text boxes, as before, and the Activity log is
simply not in the menu; everything else works the same.

### New: the ☰ SAED menu

* **One button in the page heading**: the page's fetch buttons, 📀 Discography, and ☰ SAED ▾ with everything else: Save and Load from Disk, Export, Density, Statistics, 💾 Browser cache, Keyboard Shortcuts, Settings, Help and What's new (both now open on GitHub). The ❌ / ⚠️ problem counts sit in a small bar right after it.
* **A fetch runs inside its button**: it fills blue page by page, reads "■ Stop · 3 / 40", and a click stops it. Pages that failed leave a red "🔄 N" with "Load the N missing pages".
[SCREENSHOT: V1 — the SAED button with ☰ SAED open]

### New: release pages, done properly

* **Cover art above the tracklist**: every image of the release, with type chips, Grid / By type / Spreads (a gatefold opened as a pair) and Table layouts, and medium images as thumbnails in each medium's heading.
* **Which concert is each track from?** A medium that mixes concerts says "🎪 N events"; tracks from another show than the main one get a chip (E1, E2, …), and the cards on the "#" cell show the event and its release group.
* **Credits as tables**, one per kind of related entity, and the sidebar's facts as cards below them.
* **A 💡 work suggestion** in every empty "Recording of work" cell: a click proposes the artist's work with the closest title, with a link to relate it.
* **The same layout on other sites**: a Discogs release or master ("Tracks": a table per disc, credits as columns), an archive.org recording, a setlist.fm setlist, a springsteenlyrics.com item or song, a Brucebase show.
[SCREENSHOT: V2 — a live release with the Cover art section, E1/E2 chips and the 🎪 badge]

### New: a preview for almost every link

* **Rest on a link, get a card**: a release (cover, format, label, first tracks), an artist, a work, an event, an editor, an edit, a tag, a collection, a genre, a documentation page, and links to other sites with their status ("page gone", "moved"). Wikipedia, Wikidata, Discogs, setlist.fm and archive.org get their own rich cards.
* **Press Space to pin it into a window** you can move and resize: whole lists with "Load more" (a work's recordings, an artist's release groups, a tag's entities), each with a filter, chips and sorting. A link inside opens in the same window, the title bar shows the path, and Back goes back.
* **Pictures in the windows**: an area's window shows its map with its flag, its coat of arms and seal; an instrument's shows MusicBrainz's own drawing of it; a series' its picture. An area's window names its whole line ("Long Branch, New Jersey, United States").
* **Fast, even when it is old**: a card you saw yesterday shows at once, marked "checking…", while MusicBrainz is asked again in the background, and repaints only if something changed.
[SCREENSHOT: V3 — a pinned window after following links from a release group to a release]

### New: Discogs, setlist.fm, the Internet Archive — and the Springsteen sites

The same tables, filters, sorting and previews now work on other sites. Each
site has its own section in ⚙️ Settings. After a press only the table shows;
☰ SAED → View → "📄 Show the original page" brings the site's own page back.

* **Discogs**: a master's versions, an artist's discography, a label's releases, a search's results, a user's collection, wantlist and submissions, a seller's shop, all as tables, and a release or master in a MusicBrainz-style "Tracks" view. With murdos' ["Import Discogs releases to MusicBrainz"](https://raw.githubusercontent.com/murdos/musicbrainz-userscripts/master/discogs_importer.user.js) installed, a MusicBrainz column shows which rows are already in MusicBrainz, and 🔎 looks for the others by their barcode, offering a matching MusicBrainz release as a candidate (≈) you can check and link yourself. Discogs now requires a login for its data, and the script works with no setup by signing its requests with its own Discogs application; your own token (see *Two optional keys* above) gives you a private request budget.
[SCREENSHOT: V4a — a Discogs master in its Tracks view]
* **setlist.fm**: a venue's or an artist's setlists, a search, a festival as one table with dates, tours, set times and songs; a setlist page as tables per set. No key is needed for these tables; store your free setlist.fm API key (see *Two optional keys* above) and every setlist link in them, and on MusicBrainz, gets a full card and window.
[SCREENSHOT: V4b — a setlist.fm venue's setlists as one table]
* **Internet Archive**: a search becomes one table of items (date, venue, source, views, collections), and an item page gets "Tracks", a table per disc with ▶ to play each song in archive.org's own player.
[SCREENSHOT: V4c — an archive.org item in its Tracks view]
* **For Bruce Springsteen fans**: springsteenlyrics.com's collection, bootleg and lyrics lists, item and song pages (lyrics compared with the album version); Brucebase's song list, year pages (with each show's MusicBrainz event), and its show, song, venue, person, release, bootleg and statistics pages; jungleland.it's artwork list and brucespringsteen.it's record database. Titles are written the MusicBrainz way ("Born in the U.S.A."), with a switch to keep the sites' own spelling.
* **Brucebase, checked**: the checks BruceParser runs over the whole wiki now show on the pages themselves --- a year page's entries against their own event pages (names, anchors, venues, setlists), a page's tags against what the page calls for, and, from BruceParser's daily feed, the problems only a full read of the wiki can see. On MusicBrainz, the same feed marks events and works whose Brucebase link is doubtful, with the likely right entry in the card.
[SCREENSHOT: V4e — a Brucebase year page as one table, with its ❌ marks]

### New: the artwork viewer, and pictures everywhere

* **A full-screen viewer** behind every picture: ← → step through the images (and on into the next row), zoom with the wheel, rotate (R), mirror (H, V), adjust brightness and contrast (A), compare two (C), a loupe (L), download (D), ? for every key. Space on a hovered picture opens it too.
* **Cards and galleries**: the CAA/EAA column shows tiles and type chips, the 🖼 button next to a table's row count opens every image of its rows, and on the other sites every cover, scan and photo has a card and opens in the viewer.
* **Pictures beside the name**: an artist's, label's, place's or series' pictures from the links MusicBrainz holds (Wikimedia Commons, logos) appear beside its name.
[SCREENSHOT: V5 — the artwork viewer with the info panel open]

### New: working with majkinetor's userscripts

* **One request budget** with String Theory, Event Horizon and ISRC Scout: when MusicBrainz says "slow down" to one of them, all of them wait, and with String Theory installed this script's requests show in its Network log (Ctrl+Alt+N) beside his.
* **No clashing keys, no player under the table**: while a table is shown, Event Horizon leaves its keys alone (only its on/off switch stays), and its player stops instead of playing on under the table. Its ⋯ menu gets "Open in ShowAllEntityData" and one entry per button of the page. String Theory's corner launchers step aside, and ISRC Scout's columns stay filterable.
* **Event Horizon's pictures**: with Event Horizon installed, an artist's or label's window also shows the pictures it finds (Discogs, Deezer, Apple Music, Bandcamp, …), marked "via Event Horizon".
* **One Discogs setup**: set a Discogs token in his "Musicbrainz Toolset" and this script reuses it when your own is empty, so you set it once. Your own token still wins, and a switch turns the sharing off.
* **Rules borrowed with credit**: several of the new checks below (duplicate recordings, remixers, pressing plants, ℗ notices) and the global filter's query syntax come from his scripts.

### New: the sidebar, reorganised

* **It remembers what you opened**, shows a count per section, and groups external links by kind (Official, Social, Streaming, Lyrics, Databases, Stores, …).
* **The sidebar's facts next to the page's data**: after a button has rendered, a "Sidebar" section shows its information, labels, links and tags as small cards.

### New: relationships as tables

* **A "Relationships" button** on event, place, area, instrument, genre and URL pages, and beside the main button on series, work, release group, recording, artist and label pages ("Credits" on a release): one table per kind of related entity, with dates, positions and credits in their own columns.
[SCREENSHOT: V8 — an event page's relationships and setlist as tables]

### New: ⚠️ WARNING / ❌ ERROR menus

* **The page tells you what's wrong with its data**: length mismatches, recordings without a work, invalid ISRCs and barcodes, live titles with an impossible date, track ≠ recording names and more, each with a count. Click one and every table narrows to those rows; "All errors" / "All warnings" at the top shows every row with a problem of that kind. The hover card shows what differs, down to a single letter or an apostrophe.
* **More checks on releases**: an all-zero barcode, a label without a catalog number, a release with neither date nor country, a track with no length, an artist credit ending in a stray "feat." or comma, a title naming a remixer nobody is credited as, a medley with fewer works than parts, a pressing plant on a digital-only release, and a "℗ 1973 CBS, Inc." line in the annotation that no relationship backs.
* **Possible duplicate recordings** (👯) on an artist's recordings and a release tracklist: the same ISRC, or the same title and artists with nearly the same length, never a live version beside a studio one.
* **Relationships**: the same page linked twice in different forms (Apple Music's /us/ and /gb/ address of one album, a Discogs release with and without its title).
* **Check title style**: the Aa button next to the filters checks every title against the MusicBrainz guidelines ("Prayer For The Weary" → "Prayer for the Weary", "..." → "…").
[SCREENSHOT: V9 — the ⚠️ WARNING menu and the Aa panel]

### New: YouTube in place

* **Play here**: a YouTube link gets a tile that plays the video where it is listed (in the relationships, the sidebar, an annotation, a preview window, Discogs' Videos), in YouTube's privacy-enhanced player. Nothing is asked from YouTube's player before you click. archive.org recordings play the same way.
[SCREENSHOT: V10 — a "Play here" tile playing under a relationship]

### New: editing history in a window

* **✎ Editing history** (or H) in any preview window shows the entity's or editor's edits, 50 at a time, with type pills and chips; click an edit to see old and new side by side, then its notes.
* **Ready-made edit views**: All edits, Own edits, Edits by others, Open edits, jesus2099's searches and the Annotation history, in ☰ SAED → Editing history and behind the window's ▾. An entity's Open edits page gets a "Show all Open Edits" table.
* **Other sites too**: a Discogs release, master, artist or label's history with each change's diff, and a Brucebase page's revisions with the changed lines marked.
[SCREENSHOT: V11 — the editing history window with one edit opened]

### New: the tables or the original page

* **Back and forth without a reload**: after a press, ☰ SAED → View → "📄 Show the original page" (or Ctrl+M, then P) shows MusicBrainz's own page as it was just before; "▦ Back to the tables" (or Ctrl+M P again) brings your tables back with the same rows, filter, sort and scroll position. No request: the original is a copy taken at the press, so MusicBrainz's own buttons on it may not respond, and a note says so.
[SCREENSHOT: V12 — switching from a filtered table to the original page and back]

### Also new

* **Cc / Rx / Ex switches on every column filter** (case-sensitive, regular expression, exclude): "CDs, but no live albums" is `CD` in Format plus `live` with Ex in Release.
* **A query mode for the global filter**: tick Q and type `year:1975-1985 -live` or `format:cd -(live OR demo)`; a card under the field says what your query means as you type. With Rx, the same card explains your regular expression piece by piece, or points at the mistake.
[SCREENSHOT: V13 — the global filter in query mode with its card]
* **"Recording of" columns** on recording lists: the work each recording performs, loaded only when you ask.
* **🧾 Activity log** (☰ SAED → Help): what the script did on this page, one line per step, with ⧉ Copy as Markdown, ready to paste into a bug report here.
* **Which site credential is in use**: the ☰ SAED card and the 🧾 Activity log name the credential each external site is using --- your Discogs token, a token shared from majkinetor's scripts, or the script's own application; your setlist.fm key, or none --- never the value itself.
[SCREENSHOT: V14 — the ☰ SAED card's credential rows (Discogs, setlist.fm), and the matching lines in the 🧾 Activity log]
* **A progress card** for background jobs, and **💾 Browser cache**, which shows what the script keeps in your browser and deletes what you no longer need.
* **The 📊 dropdown** is grouped by topic and resizable, and **typing a filter no longer freezes a big table** (on a 4,000-row page the slowest key fell from about 1.7 s to under 0.5 s).
* **Faster page starts**: the changelog (1.75 MB) is no longer downloaded and read on every page.

### Fixes

* When MusicBrainz answered a page of a long list with its "Verifying your browser" check, that page's rows went silently missing and the list called itself complete. The script now lets MusicBrainz verify the browser and asks again; if that fails, the list says INCOMPLETE and "Load the missing pages" carries on.
* A release tracklist's "Recording of work" column showed only the first work of a recording that links several; it now lists every work.
* After "↻ Load remaining pages", columns could be renamed "Title 4", which broke filters, sorting and column visibility.
* Tag pages whose first section is Artists put every header from the second column on over the wrong column.
* An editor's collections page with collaborative collections put every value from the Privacy column on under the wrong heading.
* Search pages whose address does not start with the query got no buttons.
* Typing no longer jumps into the global filter when a slow table finishes loading, and pressing ✕ or sorting while a big table is still filtering no longer redraws it twice.
* Ctrl+A then Backspace in a filter box clears the filter again.
* The 👁️ column menu lists "Barcode" instead of "▌█Barcode", and headers with an emoji from other userscripts are no longer mangled.
* MusicBrainz's own header menus are no longer drawn behind the page's title bar.
* A jump of the computer's clock no longer holds back the Relationships column and the other lookups.

---

## 9.99.1167 — 27 September 2026

*Changes since 9.99.746.*

### Your settings and this update --- read this first (60 seconds)

**Short version: you don't have to do anything.** Updating the script never
touches your saved settings. The 49 settings this release adds all arrive
switched to their defaults, and the 4 that were removed simply stop appearing.

Two things are still worth a minute of your time.

**1. Take a backup --- it costs one click.** Open ⚙️ Settings and press
**💾 Save configuration** (bottom left). That writes a small JSON file
containing every setting. **📂 Load configuration** puts it all back later, on
this browser or another one.

**2. Seven defaults changed --- and a changed default does *not* reach you
automatically.**

This is the one thing that genuinely needs your attention, and it is easy to
miss. The first time you ever press **SAVE** in the settings dialog, the script
writes down *every* setting at its current value --- not just the ones you
edited. From then on your copy is pinned: if a later release changes what a
setting's default *is*, you keep the old value, forever, because as far as the
script can tell you chose it.

So if you have ever pressed SAVE --- even once, even without changing
anything --- these seven are still on their old values:

| Setting (as it appears in ⚙️ Settings)    | Section                        | Old          | New                           |
|-------------------------------------------+--------------------------------+--------------+-------------------------------|
| Start with sidebar collapsed              | ⭲ COLLABSABLE SIDEBAR         | off          | **on**                        |
| Show Flag Icons In Unique-Values Dropdown | #₁ UNIQUE COLUMN VALUES …      | off          | **on**                        |
| Auto-resize columns on load               | ↔️ COLUMN RESIZE FEATURE       | off          | **on**                        |
| Auto-expand native “Annotation” section   | 📖 ANNOTATION SECTION          | off          | **on**                        |
| Metadata (JSON) cache TTL (days)          | 🗄️ ART ARCHIVE INDEXEDDB CACHE | 7            | **30**                        |
| Help ❓ button colors                     | 🖌️ ELEMENT UI STYLES           | darker slate | **matches the new ⚙️❓ pill** |
| Settings ⚙️ button colors                 | 🖌️ ELEMENT UI STYLES           | darker slate | **matches the new ⚙️❓ pill** |

The cache TTL is the one I'd actually recommend changing by hand. Cover-art
metadata is now cached for 30 days instead of 7, which noticeably cuts how
often big discography pages re-query the Cover Art Archive. It was only safe
to raise once a separate bug was fixed (a temporary archive outage used to be
remembered as "this release has no cover art"), which is why it waited until
now. The two button-colour rows are purely cosmetic, tied to the toolbar
redesign further down --- there's nothing to "fix" there unless you'd rather
keep the old colours.

**How to check whether any of this applies to you:** open ⚙️ Settings and look
at the greyed-out **Default** column on the right of each row. It always shows
what the setting's default *currently* is. If the widget on the left disagrees
with it and you don't remember making that choice, you're sitting on an old
default --- just set it yourself and press SAVE.

**Please don't use RESET for this.** RESET is all-or-nothing: it returns *every*
setting to its default and your customisations go with it. Change the individual
settings you care about instead. (If you do want a clean slate, press
💾 Save configuration first so you can pick values back out of the file.)

### Enhancements: the settings dialog itself

* **Saving no longer freezes your whole profile on old defaults** --- this is
  the reason the "changed defaults" table above matters at all. Pressing SAVE
  used to write down *every* setting, not just the ones you'd actually
  changed, silently pinning your profile against ever receiving a future
  default change. SAVE now stores only what you've actually changed; a
  one-time repair pass un-freezes any profile already affected by the old
  behaviour (with an Undo, if you'd rather keep your frozen values).

* **💾/📂 now also cover your workspace, not just settings** --- your pinned
  filter list, per-page-type (and per-sub-table) hidden columns, filter
  history, dialog sizes/positions, and which 📊 dropdown sections you keep
  collapsed now travel with Save/Load configuration too, instead of being
  silently left behind when you set up a new browser or profile.

* **See what you've changed, at a glance** --- changed settings get a visual
  highlight and a live count badge per section, a "● Changed only" button
  filters the whole dialog down to just your customisations, and every
  setting now has a tooltip naming its underlying storage key (handy if you
  ever hand-edit a saved configuration file).

### New: consolidated Release tracklists

* **Every track on a release, in one table** --- a new button on any release page pulls every disc/medium's tracklist into a single view you can filter and sort, instead of scrolling through separate native tables per medium. Configurable in settings (on by default).
[SCREENSHOT: the new "Show all Tracks for Release" button and the resulting consolidated tracklist table]

* **No more manual "Load all tracks" clicks** --- MusicBrainz hides a medium's tracklist beyond the first 100 tracks behind its own "Load all tracks..." link; the script now clicks that automatically and waits for every remaining track to arrive (showing a progress bar as it goes) before building the table, so a medium with hundreds of tracks --- e.g. https://musicbrainz.org/release/d288983e-d83c-435a-999f-c48172ad8d0b --- always ends up complete instead of silently cut off at 100.

* **Who recorded it, where, and when** --- the underlying work, recording date, and the event or place a track was recorded (or mixed) at now get their own columns, pulled out of the wall of relationship text MusicBrainz normally buries them in.

* **The recorded work's own credits, too** --- alongside the recording's own credits, a track's underlying work now gets its own set of columns (publisher, composer, lyricist, arranger, and anything else MusicBrainz records against the work), each prefixed "Work" so it's never confused with the recording-level column of the same name. A credit naming several roles at once ("lyricist and composer") splits into each of its own columns automatically, and a work crediting more than one entity ("is based on") lists each on its own row.

* **Engineers, producers, mixers and performers, each in their own column** --- recording engineer, producer, mixer, performer, and copyright/label credits are split out individually, with qualifiers like "additional" or "assistant" shown right next to the name. Those qualifier words now render in italic, coloured text so they stand out from the plain name/role text around them.

* **Instruments and vocals, sorted out** --- who played what and who sang what now show in their own columns instead of being buried in one long credits list. Vocal-range credits like "alto vocals" or "guest baritone vocals" land in the same "Vocals" column as every other vocal credit instead of spawning their own one-off columns.
[SCREENSHOT: release tracklist showing the credit/instrument/vocals columns]

* **Catches live-recording date mix-ups** --- for a track marked "live", a small warning or error icon flags any credit whose date doesn't match the track's own recording date --- handy for spotting data-entry mistakes at a glance.

* **Optional AcoustID/ISRC columns and streaming links** --- turn on dedicated columns for AcoustID fingerprints and ISRC codes if you need them (requires jesus2099's ["mb. INLINE STUFF"](https://github.com/jesus2099/konami-command/raw/master/mb_INLINE-STUFF.user.js) userscript), and see streaming/download links per track when the "MB: Inline per-recording streaming & download links" companion script is installed.

* Added support for **individual ISRC pages** --- an /isrc/<code> page (listing every recording sharing that code) now loads and filters like everything else.

* **A tidier tracklist out of the box** --- the catch-all "ARs" column (which repeats every relationship already broken out into its own column above) is now hidden by default, since its info is duplicated elsewhere --- one click in the column-visibility menu brings it back if you want it. You can now also pre-hide any column, for any page type, the same way (see COLUMN MANAGEMENT below).

* **Multi-recording credits, each on their own line** --- a relationship crediting several different source recordings at once (e.g. a DJ-mix referencing multiple originals) now lists each one on its own row instead of silently merging them together.

* **Multiple credited series on one track, each on its own line** --- a track crediting more than one series at once ("Part of series") now lists each one separately instead of gluing them into one row, and its own 📊 filter dropdown lets you filter by a credited series' own name, comment or numeric position individually.

### New: millisecond-precision track lengths

* **See track lengths down to the millisecond** --- MusicBrainz stores every track length far more precisely than it displays it. A new ⏱ toggle at the left of any "Length" column heading reveals that full precision ("4:50" becomes "4:50.160") and switches back just as easily. On a release page this costs nothing at all --- the numbers are already sitting in the page. On dozens of other pages that list recordings (an artist's or work's recordings, ISRC pages, search results, and more) it's fetched on demand instead, batched into as few requests as the page allows, and remembered afterwards --- both for the rest of your session and, cached locally for up to 30 days, the next time you see that same recording on a *different* page --- so you rarely pay for it twice. If a batch partly fails, the rows that came back are shown right away and the toggle stays retryable for just what's missing.
[SCREENSHOT: the ⏱ toggle and a Length column showing millisecond precision]

* **A second "Recording length" column on release tracklists** --- sitting right next to the release's own "Length", this shows what MusicBrainz has on record for the underlying recording itself, whenever it disagrees with this particular release's own track length, which happens more often than you'd expect (six of eight tracks on *Born to Run*, for instance). Where the two always agree, no extra column is added at all.

* **Flags a track/recording length mismatch automatically** --- when a track's length and its underlying recording's length differ by more than a threshold (configurable in settings), both cells get a ⚠️, or a ❌ past a larger threshold, together with a tooltip spelling out which one is longer and by how much --- handy for catching data-entry mistakes at a glance. New "(N) LENGTH ⚠️"/"(N) LENGTH ❌" buttons in the filter bar jump straight to the flagged tracks.
[SCREENSHOT: a release tracklist with a flagged Length/Recording length pair]

### New: catching bad ISRCs, ISWCs and barcodes

* **ISRC and ISWC codes get checked, not just displayed** --- any ISRC (on a track, a recording, or the individual `/isrc/<code>` page) is now always shown in its proper hyphenated form (`US-S1Z-99-00001`) regardless of how the page itself renders it, and a code that doesn't fit the real ISRC shape gets a ⚠️ right on the cell. Barcodes get the equivalent check-digit validation (EAN-8/UPC-A/EAN-13/GTIN-14), and the same treatment now covers ISWCs, including a new individual `/iswc/<code>` page listing every work sharing that code.
[SCREENSHOT: an ISRC cell with its ⚠️ validity warning]

* **Filter by validity, format, or matching barcodes** --- the 📊 dropdown for any ISRC/ISWC/Barcode column now offers its own breakdown: valid vs. invalid, the code's country/registrant/year/designation segments (for ISRC), and --- for barcodes --- which releases share what MusicBrainz considers the "same" barcode once you allow for a redundant check digit or leading zero.

### New: recovering from MusicBrainz hiccups instead of failing silently

* **A page that fails partway through no longer just looks broken** --- if MusicBrainz's server has a bad moment (a 503, a timeout) three pages into a forty-page fetch, the script used to quietly stop and show you an incomplete table with no indication anything was wrong. It now retries the failed page automatically, and if it still can't get through, says so plainly ("⚠️ Loaded 3 of 40 pages --- INCOMPLETE") instead of pretending the listing is complete. A new "↻ Load remaining pages" button picks up exactly where it left off, rather than re-fetching everything from the start.

* **Cover art and Relationships data recover from a bad request instead of remembering it as "nothing there"** --- a temporary failure fetching artwork or relationship data used to be cached the same way as a genuine "this release has no cover art" or "this entity has no relationships" --- so one bad moment on MusicBrainz's end could leave a column looking permanently empty. Transient failures are no longer cached at all, dedicated "retry only what failed" buttons (⚠⟳) let you recover just the failures instead of re-fetching an entire table, and a conservative automatic retry runs quietly in the background a little while after a page settles.
[SCREENSHOT: the ⚠⟳ retry-failed button next to a Relationships column]

* **A quick artwork summary, per table** --- a new 📊-style panel next to any artwork-carrying table's heading tallies what's there --- how many covers found, their types, how many are the archive's chosen "front"/"back", approval status --- without any extra requests to the Cover Art Archive, since it's built entirely from data the script already fetched.

### New: consolidated Annotation history pages

* **A whole entity's Annotation history in one table** --- every entity type with an Annotation-history page (artist, label, release, release group, recording, work, area, place, series, event, instrument) now gets a "Show Annotation History" button that pulls every past revision into the same filterable/sortable view as everything else, instead of MusicBrainz's own plain listing.
[SCREENSHOT: the new "Show Annotation History" button and consolidated table]

* **More to see about who edited it** --- the Editor column now also shows (and lets you filter by) whether an editor's account has since been deleted, how long they've been an active editor, and their historically-recorded name when it differs from their current one.

* **"Compare versions" made easier** --- the button moved up into the page header for quicker access, opens the comparison in a new tab by default (so you don't lose your place), and any two revisions can now be compared with each other, not just against the newest one.

### Enhancements: a smarter filter dropdown

* **Column filter dropdown reorganised into collapsible sections** --- the little 📊 dropdown's extra filter options (structure, flags, credit details, names, roles, relationship icons, cover-art details, and more added since) are now grouped under clickable, collapsible headings instead of one long undifferentiated list, and the quick-search box searches across all of them at once. The "names" section was later split further into its own collapsible group per entity type (artist, event, place, ...).
[SCREENSHOT: the reorganised unique-values dropdown with its collapsible sections]

--> https://musicbrainz.org/release/6d19588c-0305-4fb0-b687-d4b75a75c3fd -> DVD Video "Recording artist" column -> uvd menu open


* **Smarter name/role/credit filters** --- ready-made filters for individual artist/place/work names, artist roles, and credit details (like "additional", a specific instrument, or a date range) show up wherever they're relevant, without you having to type them out. Later additions cover how several people are joined together in one credit ("&", "with", "feat.", ...) and names a companion script has flagged as differing from an entity's real/canonical name. A newer addition lets you filter by a single credited role even inside a combined credit --- e.g. matching "composer" also matches someone credited as "composer, lyricist" together.

* **New structural filters for release and media details** --- distinct disc formats and sizes, release country/date/weekday, catalog-number prefixes, per-medium track counts, tag-vote counts, and the "(cancelled)" event marker are now each their own filterable, checkable entries where relevant. A newer addition adds a quick High / Low / Not marked filter for MusicBrainz's own release data-quality rating, wherever a Release column --- or a relationship listing's "Title" column pointing at a release --- appears.
[SCREENSHOT: the reorganised 📊 dropdown showing the new Format/Release events/Catalog sections]

* **Multi-select relationship-icon filtering** --- relationship icons in the filter dropdown can now be checked and unchecked like any other filter option, instead of only letting you pick one at a time.

* **Cover-art filter details** --- cover-art and event-art columns get their own filter section for image type and image comment.

* **Country flags show up more consistently** in the filter dropdown for country/area columns when the ["MusicBrainz: More Flags Everywhere"](https://github.com/Lotheric/metabrainz-userscripts/raw/refs/heads/main/MusicBrainz_More_Flags_Everywhere.user.js) userscript (@Lotheric) is installed.

* **Configurable filter dropdown height** --- how many entries show before the dropdown list scrolls is now adjustable in settings.

* **Smoother keyboard/mouse use** --- hovering an entry with the mouse and moving the keyboard cursor no longer show two different highlighted rows at once, and closing the dropdown returns your typing cursor to the filter box you were in.

* **Collapse or expand every filter section at once** --- Ctrl+Click any section heading in the 📊 dropdown to fold or unfold all of them together, instead of one at a time --- handy now that there are quite a few sections.

* **A "Date info" section on every date column** --- any column showing a date (Release date, Begin/End, Recording date, Revision date, election dates, and more) now offers the same rich breakdown: whether it's a complete date, a partial one, or a range; and open lists letting you filter by decade, calendar month, year, or day of the week.
[SCREENSHOT: the new Date info section in a 📊 dropdown]

* **Length columns get their own info section** --- bucket recordings by how long they run (in one-minute bands), by how far they deviate from the page's own average length (live/extended versions are excluded from that average so they don't skew it), or simply by whether they're flagged as a live recording at all.

* **Filter by pending MusicBrainz edits** --- MusicBrainz already highlights an entity that currently has open/pending edits; a new ⏳ toggle in the filter bar narrows the table down to just those rows (on a multi-section page, each section gets its own toggle plus a combined master button), and the 📊 dropdown gains matching "Pending edits" sections so you can filter to one specific in-edit entity by name as well.

* **Two entities that happen to share a name are no longer conflated** --- e.g. two different areas both called "New York" (the city and the state) now get their own separate, independently filterable entries instead of one entry silently matching both.

* **More columns get their own dedicated filter sections** --- an alias's Locale (language + primary flag), instrument-list comments/descriptions, catalog-number prefixes (now recognised in many more real-world formats, and split into individually filterable words), AcoustID link status, CD stub "Added"/"Modified" ages, and native recording-attribute words (live, cover, partial, ...) each now have their own section, the same way names, roles and credit details already did.

* **Editor-detail filtering extended to Elections** --- the same "has this editor account been deleted / how long have they been active / recorded name" breakdown already available on Annotation-history pages now also works for the Candidate/Proposer/Seconder columns on the Elections pages.

### Enhancements: other

* **"Show single-table" button** (on by default) --- on pages that split results across several category sub-tables (relationship listings, place performances, an artist's release groups, a release group's releases), any sub-table that MusicBrainz itself doesn't already paginate behind its own "see all" link gets this button: click it to open that sub-table's already-rendered rows as a plain, single, unified table in a new tab, instead of the usual split-by-category layout.
[SCREENSHOT: the "Show single-table" button next to a relationship category]

* **Friendlier multi-value lists** --- a cell listing several people or tags now reads naturally, e.g. "Jon Landau, Chuck Plotkin and Bruce Springsteen", instead of a plain comma-separated run.

* **Sensible defaults for new installs** --- several settings now default to more useful values out of the box: flag icons in the filter dropdown, more visible dropdown rows, and auto-resizing columns on load are all now on by default. Anyone who already changed one of these keeps their own choice.

* **Pick which columns start hidden, per page type** --- a new settings table lets you decide which columns should start hidden the very first time a given page type's table renders, instead of hiding them by hand every time via the column-visibility menu.

* **Relationships column now loads on demand, and a lot faster when it does** (now also available on an artist's Works listing) --- on a big catalogue (a prolific artist's releases, say) the Relationships column used to quietly fetch data for every single row in the background the moment the page opened, which could take the better part of an hour on the largest pages. It now starts collapsed on any table over a configurable size (200 distinct entities by default), with a ▶🔗/▼🔗 button in the header that tells you up front how many lookups it will cost before you commit to them; small tables keep loading automatically as before, and once loaded the data stays cached so re-expanding it again is instant. On seven of the most common listing types it now fetches up to 100 rows in a single request instead of one request per row, so expanding a large table is dramatically faster than it used to be.
[SCREENSHOT: the collapsed Relationships column with its cost estimate]

* **Load, or reload, just one row** --- each Relationships cell now shows its own tiny load-state glyph (loading / no data / failed / not yet loaded), and clicking a single cell loads just that row --- even in an otherwise-collapsed column. Hovering a loaded cell offers ⟳ to refresh it by hand, and the header toggle shows live progress ("340/2301") while a table is loading. The 📊 dropdown also gains a "Load state" section so you can filter straight to rows that failed or haven't loaded yet.

* **The Picard tagger column also starts collapsed**, for the same reason --- building all those "send to Picard" buttons costs time even when you're not tagging anything. A per-table ▶♪/▼♪ toggle (and a page-wide "Show all Picard" button) reveals them on demand.

* **Multi-release recording search results no longer look broken** --- MusicBrainz's own search results page lists a second, third, etc. release credited to one recording as an unlabeled, misaligned row; those now merge cleanly into that recording's own row as extra list entries, with the same collapse/expand, filtering and inline cover-art support as any other multi-value cell.

* **Cover art no longer flickers and "reloads" on every sort or filter** --- artwork icons, inline thumbnails and the big-picture strips were all being torn down and rebuilt on every table refresh even when nothing about them had actually changed, which made large pages feel like they were constantly re-downloading images. They're now left alone whenever nothing changed, so only genuinely new artwork is ever fetched or repainted.

* **Sorting one section of a multi-section page no longer touches any other section** --- reordering a single sub-table (one artist discography category, one relationship-type group, ...) used to silently rebuild every other sub-table on the page as well; now only the one you sorted is touched, which is both noticeably faster on a big page and leaves everything else exactly as you left it.

* **The unique-values dropdown reopens instantly** --- reopening the same column's 📊 panel with nothing having changed since used to redo several full passes over the table every time; it's now served from a cache instead and typically opens dozens of times faster.

* **Column header buttons are easier to see and use** --- the small ▶🖼/▶⏱/▶♪/▶🔗 toggles, the multi-row-collapse ▶N▤ toggle, the Release-events retry indicator, and the 📊 filter-count badge all now sit on their own light, legible pill regardless of the column's own background colour (a few of them were nearly invisible before), the multi-row and filter-count numbers are noticeably bigger, and the sort arrows are drawn as one connected control instead of three loose glyphs.

* **A tidier toolbar** --- the row of up to 13 buttons above the table is now two pull-down menus, 📦 Data ▾ and 🛠 View ▾, plus a pinned ⚙️❓ pair for Settings and Help. Every keyboard shortcut still does exactly what it always did --- only the buttons themselves moved.
[SCREENSHOT: the new 📦 Data ▾ / 🛠 View ▾ menus]

* **❓ Help now opens as a proper page on GitHub** --- with a table of contents and working section links, instead of the old plain-text dialog. Shift-click ❓ (or press `H`) if you'd rather keep using the in-page version.

* **Shorter, tidier action buttons, with the full text still one hover away** --- the page-load buttons above the table used to spell out "Show all Events for Artist", "Tags for Artist", "Relationships for Label (complete)" every time; they now read "Events", "Tags", "Relationships (complete)", dropping the generic "Show all"/"Show" prefix and anything that just repeated the page's own subject. Hovering any button (or a report page's "Unfiltered"/"Subscribed Only" buttons) shows a small tooltip with the full original description plus its Ctrl-M keyboard shortcut, so nothing is actually lost --- it's one hover away instead of always on screen. Three pages (subscriptions, an artist's release groups, an artist's releases) also gain a bold entity-name prefix ahead of their now-shorter buttons, e.g. "Bruce Springsteen | Releases: Artists / Various Artists".

### Enhancements: report pages

* **More report pages get clean name/comment/alias columns** --- the same clean name/comment/primary-alias splitting other report pages already had now works generically across the whole `/report/...` catalogue, recognising ten different entity-column types (release, release group, recording, label, artist, event, place, series, work, collaborator) wherever they show up --- covering well over a dozen additional reports, not just a fixed list of them.
* **Grouped report rows keep their shared label** --- reports that group several rows under one shared identifier (e.g. "Amazon URLs linked to multiple releases") now correctly carry that identifier down onto every row in the group, instead of leaving it blank or turning it into a stray empty row.
* **Reports Statistics companion script now feeds two new columns** --- when the third-party ["MusicBrainz: Reports Statistics"](https://github.com/chaban-mb/userscripts/raw/main/src/MusicBrainz%20Reports%20Statistics.user.js) (@chaban) script is installed, the Reports index page gets its own "Delta" and "When" columns pulled straight out of that script's own change indicators.

### Enhancements: aliases pages

* **Locale split into language + primary flag** --- an artist's Aliases page now shows the locale's language and whether it's marked primary as two separate, filterable columns.
* **All 11 "Aliases" pages tidied up and unified** --- artist, release, recording, work, label and the rest of the aliases pages now share one consistent, more reliable implementation, fixing a long-standing issue where a row's later columns could silently shift left by one.

### Fixes

* 📂 Load configuration no longer discards hand-edited rows in the five table-type settings (Default Hidden Columns, the three Relationships icon tables, the Unicode Character Picker) when importing a saved configuration file.
* Numeric settings documented as "0 to disable" --- including the Relationships auto-collapse threshold --- now actually honour `0`, and no longer silently revert to their built-in default the moment you've pressed SAVE once.
* Country/state columns correctly tell flagged US/Canada states apart from flagged cities, instead of occasionally mixing the two up.
* The unique-values filter dropdown's flag icons and multi-word entries now space and align correctly.
* Minor: the Series page's Artists listing works again after a regression.
* Fixed several pages (`/instruments`, `/genres`, edit-related pages, and every entity's sub-pages) not loading the script at all when the URL had a trailing slash.
* Added the missing "Show all Tags" button on an Event's tags page --- the one taggable entity type that didn't have it yet.
* Fixed a report (`PlacesWithoutCoordinates`) always showing empty locality/region/country cells.
* Fixed the "Actions" (Edit/Remove) column lingering as an empty header on alias pages after its content was already being hidden.
* Renamed the "MB-Primary alias" column to plain "Primary alias" everywhere, matching MusicBrainz's own wording.
* The video icon column now also appears for the Recordings list on tag/user-tag pages, matching other pages that already had it.
* Recording "Comment" parsing (the Event-Type/Date/Venue/City/Country columns on Work-Recordings/Artist-Recordings-style pages) no longer mixes up the venue, city, and country when the trailing note itself contains a comma, and now correctly understands MusicBrainz's "day A or day B, exact day unclear" date notation instead of losing it.
* The "Join phrases" filter entries (like "&" or "and") no longer disappear from the dropdown after closing and reopening it on an already-filtered column.
* Fixed a couple of places where picking a second filter value on a credit/role column could silently corrupt the data being matched.
* Sub-table filters (the small filter box above one category's own mini-table): fixed the "clear filters" button sometimes not appearing while one of these was active, fixed clearing one after sorting a column leaving the table permanently stuck on the old filtered rows, and fixed cover-art counts/images getting out of sync after a sort with one of these active.
* The "show/hide all sections" toggle on multi-section pages (and the four Discography-view buttons on artist pages) could get out of sync with what was actually visible on screen, and clicking it could then reveal sections that belonged to a different, currently-hidden view. Sorting a column and then switching between Discography views no longer loses the sort highlighting either.
* Cleaned up leftover clutter that a different, unrelated userscript (a tag-aggregation tool) could sometimes leave behind on the page after this script finished rendering.
* Fixed a rare crash triggered by certain other browser extensions/scripts sending unusual keyboard events.
* A few small positioning fixes on the new Annotation history page's relocated "Compare versions" button.
* Several more cases where a filter match narrowed the table correctly but wasn't visually highlighted (a match spanning a name/comment boundary, a chain of linked areas separated by commas, or CAA/EAA image type/comment text) now highlight properly.
* A column hidden via the 👁️ Column Visibility toggle no longer silently reappears, fully populated, after the next filter or sort.
* Fixed several places where a page listing recordings or relationships dropped a credited name --- or the whole cell --- whenever the underlying entity currently has a pending MusicBrainz edit (its own orange highlight), instead of showing it normally.
* Cleaned up more residue left behind by jesus2099's companion userscripts (styling/attributes bleeding into the Length column and its header, and stray millisecond values appearing on pages that don't otherwise support that feature yet), so it never leaks into the consolidated table.
* Sorting by "Length" no longer treats an unknown ("?:??") duration as zero --- unknown-length rows now always sort to the end instead of floating to the top.
* Fixed the CAA/EAA artwork column never actually sorting by artwork presence, and typing "no"/"yes" into its own filter box no longer accidentally doubles as an artwork-presence filter.
* Fixed the "Release events"/"Relationships" columns occasionally swapping their data, and the Relationships column occasionally duplicating its icons, after opening a sub-table's "Show single-table" view.
* Fixed the release data-quality filter section missing on relationship "Title" columns, and the "Recording date" column missing its date-breakdown filter sections, on release tracklists.
* Fixed a handful of third-party userscript interop issues: a stray leftover container from an unrelated script surviving on Series/Events pages, and two different flag-icon userscripts occasionally showing the wrong icon, showing it twice, or showing it in an inconsistent order/position.
* Fixed duplicate and corrupted rows on the "Top CD stubs" listing.
* Fixed the "Recorded at place"/"Mixed at place" columns sometimes repeating one place's date onto every other place credited on the same track.
* Fixed the "Artists with collaboration relationships" report's main column rendering empty.
* Minor: the video icon is centered in its cell again.

---

*Generated from FORUM.org by scripts/build-changelog-pages.py — do not edit by hand.*
