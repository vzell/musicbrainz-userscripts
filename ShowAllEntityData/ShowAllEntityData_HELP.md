# ShowAllEntityData — Help

**Consolidates a paginated MusicBrainz listing into one scrollable, filterable,
sortable table.** Forty-odd pages of an artist's events become one table you can
filter three ways, sort by any column, cut down to the columns you care about,
export, and save to disk to reopen later without touching the network again.

This page is the user guide. It is written to be read top to bottom the first
time and jumped into by anchor afterwards. Reference material that most people
will never need is folded into collapsible sections.

> **Where this page opens.** *❓ Help ↗* in the ☰ SAED menu, and the prefix
> key then **H**, open this file on GitHub in a new tab.
>
> **Licence.** GPL-3.0-or-later (the `LICENSE` file next to the script);
> versions up to 9.99.1581 were MIT.

---

## Contents

- [Getting started](#getting-started)
- [When a fetch does not finish](#when-a-fetch-does-not-finish)
- [The buttons](#the-buttons)
- [Filtering](#filtering)
- [The unique-values dropdown](#the-unique-values-dropdown)
- [Warnings and errors](#warnings-and-errors)
- [Sorting](#sorting)
- [Columns](#columns)
- [Collapsing and expanding](#collapsing-and-expanding)
- [The sidebar](#the-sidebar)
- [Cover art](#cover-art)
- [The Relationships column](#the-relationships-column)
- [The Recording of column](#the-recording-of-column)
- [Track lengths](#track-lengths)
- [Save and load](#save-and-load)
- [Export](#export)
- [Statistics](#statistics)
- [The browser cache](#the-browser-cache)
- [Script storage](#script-storage)
- [The activity log](#the-activity-log)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Settings](#settings)
- [Supported pages](#supported-pages)
- [Page-specific behaviour](#page-specific-behaviour)
- [On a phone or tablet](#on-a-phone-or-tablet)
- [Troubleshooting](#troubleshooting)

---

## Getting started

1. Open any supported MusicBrainz page — an artist's *Recordings* tab, a release
   group, a series, a tag listing. See [Supported pages](#supported-pages).
2. Press the action button beside the page heading. It is labelled for what it
   will fetch, for example **🧮¹ Events for Artist**. Pages that offer
   more than one listing get one button each, numbered `🧮¹ 🧮² 🧮³` so the
   keyboard can reach them.
3. The button you pressed shows the progress: it fills blue page by page and
   reads **■ Stop · 3 / 40**, and the line under the heading says which page,
   how many rows so far and about how long is left. **Click it to stop** (or
   `Ctrl+M` then `O`): the page under way finishes, and whatever has arrived is
   shown. The other fetch buttons wait meanwhile; while the rows are being
   built the button is striped.
4. When it finishes you get one table, a filter bar, sortable headers, and the
   controls described below.

Pressing the action button a second time reloads the page first. That is
deliberate — it is the cheapest way to get back to a clean state. After the
reload the button you pressed runs again by itself; a short note beside the
status line ("↻ Page reloaded — re-running …") says so, and fades.

---

## When a fetch does not finish

Fetching a large listing is one request per page, and MusicBrainz refuses
requests in bursts when it is busy. Two things follow.

**Refusals are retried.** A page that comes back `503 Service Unavailable` is
tried again after a pause, up to three times; if the server sends a
`Retry-After` header that wait is honoured, up to 30 seconds. Most bursts pass
without you noticing.

**MusicBrainz's browser check is passed for you.** Once a day, or when your
internet address changes, MusicBrainz answers with its "Verifying your browser"
page instead of the page asked for. The script notices, lets MusicBrainz verify
the browser in a hidden frame, and asks for the page again. If that does not
work, the page counts as failed (below): open any MusicBrainz page in another
tab, then load the missing pages.

**A fetch that still cannot finish says so, and stops at the page that failed.**
The status line turns orange:

```
⚠️ Loaded 3 of 40 pages (287 rows) — INCOMPLETE
```

The rows that did arrive are real and usable — the table is simply smaller than
the listing. A red **🔄 N ▾** part appears on the SAED button, N being the pages
missing: its list says which page failed and why, and **↻ Load the N missing
pages** carries on from that page, keeping what you have (nothing is fetched
twice). Press the action button again to start over instead.

<details>
<summary>The details worth knowing about an incomplete fetch</summary>

- **The count is of pages actually loaded**, not pages attempted. A run that
  failed on page 4 reports "3 of 40", not "4 of 40".
- **An unknown total says so**: when MusicBrainz's own pagination widget is
  ambiguous, the line reads "of an unknown total" rather than inventing a
  number. "1 of 1 pages" would read as a complete one-page listing.
- **Saving an incomplete fetch is allowed, and the file remembers.** Loading it
  later shows the same orange INCOMPLETE line. Files written before this marker
  existed carry no flag and load as complete, which is the only thing that can
  be assumed about them.
- **Not every warning means missing rows.** On artist release-group pages the
  Official/Non-Official split comes from a separate pre-fetch; if that part
  fails you get every row but no split, and the message says so with ⚠️ without
  calling the data incomplete.
- **Two dialogs can appear before a long fetch** — one when the page count is
  unknown, one when it is very large. Agreeing once is remembered for that run.

</details>

---

## The buttons

Everything the script adds beside the page heading is **one button with up to
four parts**, the SAED button. Each part does its own thing:

```
[ RGS 🧮¹ Artist | 🧮² Various Artists ‖ 📀 Discography: 📋 Complete ▾ ‖ ❌ 3 ▾ | ⚠️ 12 ▾ ‖ ☰ SAED ▾ ]
```

| Part                              | What it does                                                                                                                       |
|-----------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **🧮 …**                          | The page's fetch buttons, as before: each loads every page of its list into one table. While it loads, the one you pressed is the progress bar and the Stop button. |
| **📀 Discography: … ▾**           | Artist release-group pages only, once loaded: names the view you are in and switches it.                                          |
| **🔄 N ▾**                        | Only after a fetch that could not load every page: how many are missing, and a click offers to load them. See [When a fetch does not finish](#when-a-fetch-does-not-finish). |
| **❌ N ▾ · ⚠️ N ▾**               | Only when the page has errors or warnings, errors first: how many rows have one, and a click lists them. See [Warnings and errors](#warnings-and-errors). |
| **☰ SAED ▾**                      | The script's menu. Rest the pointer on it for its name, version and author.                                                       |

The **☰ SAED menu** has these groups, with a line between them:

| Group               | Rows                                                                          |
|---------------------|-------------------------------------------------------------------------------|
| **Needs attention** | the same lists as the 🔄, ❌ and ⚠️ parts on the bar                           |
| **Data**            | 💾 Save to Disk · 📂 Load from Disk · 📤 Export ▸ (CSV, JSON, Org-Mode, HTML) |
| **View**            | 📏 Density · 📊 Statistics · 💾 Browser cache · 🗄️ Script storage · 📄 Show the original page · 🎹 Keyboard Shortcuts |
| **Editing history** | ✎ Entity history ▸ · 📝 Annotation history (on a page about one entity, e.g. an artist); on discogs.com ✎ Edit history (a release, master, artist or label page) |
| **Help**            | ⚙️ Settings · ❓ Help ↗ (this page, on GitHub)                                 |
| **Changelog**       | 📜 What's new ↗ · 🗒 Full development log ↗ (both on GitHub)                   |

Before anything is loaded there is nothing to view, so View is left out and
Keyboard Shortcuts sits under Help. The installed version is at the menu's
foot. The menu's name is a setting (⚙️ Settings → 🖌️ ELEMENT UI STYLES →
"Name of the ☰ menu").

Each row shows its own keyboard shortcut on the right. Open a row with the
mouse or with that shortcut — pressing `Ctrl+D` opens the menu and then the
Density pull-down for you. Inside the menu, ↑/↓ move between rows, Home and
End jump to the ends, Enter activates, Escape closes. **Export ▸** opens its
formats beside the menu when the pointer rests on it, or with → or a click; ←
or Escape go back to the row, a second Escape closes the menu. Ticking a
warning or error in its list keeps the list open, so you can tick several. The
menu opens below the button, or above it when the button is near the bottom of
the window; one longer than the room available scrolls.

**On a narrow window** (520 px or less — on a phone that is every MusicBrainz
page) the fetch buttons leave the bar and head the menu as a "Load" group, so
the button stays on one line, and Export's formats open in place under their
row. While a fetch runs, the button you pressed comes back beside ☰ SAED as
**■ Stop · 3 / 40**, so you can stop it with one tap; its row in the menu says
the same, and the other Load rows wait.

**The Tampermonkey menu's 📜 ChangeLog** opens the SAED menu on its Changelog
group: *What's new* lists what changed for you in each published version, in
plain words; the *Full development log* has every version with its technical
details, one page per month.

**🎹 Keyboard Shortcuts has a resize handle in its lower-right corner** and
remembers its position and size — drag or resize it and it reopens exactly
where you left it, no reload needed. Its quick-filter input (**🔍 Filter
shortcuts…**) highlights every match as you type.

### Beside the table, not in the bar

Two controls act on one table, so they sit beside that table's heading, just
before the global filter box:

```
▼ Events (4174)   ↔️  👁️   🔍[ Global Filter… ]  ☐Cc ☐Rx ☐Ex
```

- **↔️** fits every column to its content; click again to restore. It is tinted
  green while resized, amber when only some sub-tables are.
- **👁️** shows and hides individual columns. `Alt+S` / `Alt+D` select and
  deselect all; navigate with ↑/↓, Tab and Shift-Tab.

Multi-table pages have carried exactly this pair on every sub-heading for a long
time. The page-level pair now reads identically.

### Switching to the original page

After a press, ☰ SAED → View → **📄 Show the original page** (or `Ctrl+M`
then `P`) shows the page as it was before the press. **▦ Back to the tables**
in the lower-right corner, or `Ctrl+M` then `P` again, brings the tables back
as you left them: filters, sorting, open sections and scroll position. Nothing
is fetched again, and every new render opens on the tables.

- **MusicBrainz**: a copy of the page from the moment of the press. The note on
  top says so: links work, MusicBrainz's own buttons may not; reload for the
  live page.
- **discogs.com, archive.org, setlist.fm**: the tables take the place of the
  site's page, which no longer shows under them (Discogs keeps its header).
  The switch shows the live page itself.
- **springsteenlyrics.com, jungleland.it, brucespringsteen.it, Brucebase**:
  the table view keeps only the site's header (springsteenlyrics.com its navbar
  and breadcrumb, Brucebase its header and side bar). The original is a copy
  from before the press, drawn in the site's own style: links work (and ask
  before leaving, as on the page), Brucebase's tabs switch, and the note on
  top names what does not work in that copy, such as searching or signing in.
  On a Brucebase event, song, venue, person, release, story or tag page it is
  the live wiki page instead, with everything on it working.

### Hover texts

Every hover text the script adds shows as a small cream card, like the insert
of a record sleeve, instead of the browser's plain grey box. That covers the
buttons, filter boxes, column headers, collapse toggles, flagged cells and 📊
dropdown entries. The first line is set as a bold title, and shortcuts appear
as keycaps (<kbd>Ctrl</kbd>+<kbd>M</kbd>, then <kbd>R</kbd>). The card appears
after a short pause, follows the pointer, and goes away when you click.

MusicBrainz's own hover texts are left alone: an artist link's sort name, the
rating stars, a country's full name. So are other userscripts' texts. The
cover-art card, the Relationships panel and the prefix-key overlay use the same
look. Turn the cards off, or change their delay, in ⚙️ Settings → 💬 TOOLTIPS.

### The progress card

A column that loads its data after the table appears — [Recording
of](#the-recording-of-column), [Relationships](#the-relationships-column) and
the ⏱ millisecond [track lengths](#track-lengths) — reports through one card in
the same look. When you start the job, it opens under the column's toggle.
Until you have started one, hovering the toggle shows its usual tooltip. The
card shows:

- what is being loaded, and a bar that also counts cache hits and failures;
- where the data comes from, and why that source was picked;
- how many requests went out and how many are left;
- the last few requests with their outcome, so an `HTTP 503` and its retry
  are visible without opening the console;
- a **💾 Cache** part: the browser store, how many records it holds, how
  long they are kept, and how this run split between memory, the browser
  cache and the network.

A **long sort** (more than half a second) opens the same card with its
progress. So does a long **filter while you type** on a table of more than
1,000 rows, in the global filter or in a column filter. The card shows what
you are filtering for (a column filter by its column, and on a page with
sub-tables by its sub-table too, e.g. “live” in Title (Album + Live)) and
which step the filter is on. First it compares rows: how many have been
compared and how many match so far. Then it prepares the matching rows for
drawing, with its own count. A column filter compares only its own sub-table,
so it spends most of its time preparing. Filtering pauses every few
milliseconds, so the page keeps responding to your keys; a key typed while it
runs starts a new pass, and the card's **Recent** list notes which one was
replaced. Hover the status line next to the filter box afterwards to see how
long the last sort and filter took: comparing, preparing and drawing the rows.
The 🔍 filter on a sub-table's heading still filters at once and does not
show the card.

<kbd>Esc</kbd> closes it, and the job keeps running. Hovering the toggle shows
it again, live; moving the pointer away closes it. You can move onto the card
to press its buttons, such as **Retry failed**. On a phone, a tap outside
closes it. Both switches are in ⚙️ Settings → 💬 TOOLTIPS.

---

## Filtering

Three independent levels, and they combine:

| Level         | Where                            | Scope                       |
|---------------|----------------------------------|-----------------------------|
| **Global**    | the big box at the top           | every column of every table |
| **Column**    | the filter row under each header | one column                  |
| **Sub-table** | above each sub-table             | that sub-table only         |

Every input takes plain text, and every input has three switches of its own:
**Cc** case-sensitive, **Rx** regular expression, and **Ex** exclude matches
(hide what matches instead of keeping it). A plain query is matched inside one
cell at a time, exactly like a regular expression, so it never matches the end
of one cell plus the start of the next. Highlighting works across inline
markup, so a phrase split by a link or a `<bdi>` still matches and still
highlights.

**Each level's switches apply to that level only**, and the levels still
combine — a row must pass every active filter:

| Switches                     | Apply to                                       |
|------------------------------|------------------------------------------------|
| next to the global box       | the global filter string                       |
| in a sub-table's 🔍 panel    | that sub-table's filter string                 |
| inside a column filter field | that column's filter text and its 📊 selection |

So "CDs, but no live albums" is `CD` in *Format* plus `live` with **Ex** in
*Release*; a global exclude no longer inverts a column filter.

**Column switches.** Inside each column filter field, left of its ✕, sit three
small chips. They stay faint until you hover or focus the field; one that is
switched on always shows, and **Ex** also puts a red stripe down the field's
left edge. A column narrower than 160 px shows one small mode button instead
(`Aa`, or the initials of what is on, e.g. `R·E`); click it for the same three
switches in a pop-up, plus **Apply these modes to every column in this table**.
Clearing a column (its ✕, Escape, or a *Clear* button) also switches its modes
off.

**Ctrl+Click** (Cmd+Click on a Mac) on a global or sub-table switch sets it on
every column filter it covers as well — every column of the page, or of that
sub-table.

In the 📊 panel of a column whose **Ex** is on, a red banner says that ticked
values are *hidden*; each count still says how many rows *have* the value.

Settings (🎨 TABLE FILTER CONFIGURATION): **Cc / Rx / Ex Switches On Every
Column Filter** (on by default) and **Column Filter Switches: Compact Below
(px)** (160; 0 = always the three chips). With the first one off, column
filters have no switches and follow the global switches on a single-table page
and the sub-table's on a multi-table page, as before.

A status line reports what is active and what survived, with the switches
that apply to each part in brackets:

```
✓ Filtered 55 rows [GLOBAL:"Bruce", SUB-TABLE:"vinyl"]
✓ Filtered 40 rows in 70ms [2 COLUMN FILTERS ['Release':(ex) "live", 'Format':"CD"]]
✓ Sorted by: "Year"▲ (133 rows)
```

### Query mode (Q)

The global filter has a fourth switch, **Q**. With it on, the global box reads
a small query language, the one majkinetor's Event Horizon uses in its filter
boxes:

| Type                            | Keeps the rows…                                                |
|---------------------------------|----------------------------------------------------------------|
| `born to run`                   | with that phrase in one cell (neighbouring words are a phrase) |
| `format:cd`                     | whose *Format* column contains "cd"                            |
| `form:cd`                       | the same: a key is the start of a column name                  |
| `catalog#:"9 25"`               | quotes keep a space inside a value                             |
| `-live`, `-(live OR demo)`      | without it                                                     |
| `cd OR vinyl`, `slash AND burn` | with either / both; `OR` and `AND` count in capitals only      |
| `date:1990-1995`, `date:2016-`  | whose *Date* (or *Year*) column shows a year in that range     |

Side by side means AND, and OR binds last: `type:album year:1975-1985 -live`
is albums of those years that are not live. A lower-case "and" stays part of a
phrase, so `rock and roll` is one phrase. Keys ignore case, spaces and
accents; values keep their accents, as in the plain filter. A key that is
exactly a column's name wins over one that only starts it (`country:` is
*Country*, not *Country/Date*), and a column's short label works too.

While you type, a card under the field says what the query means
("Format contains cd · Date 1990–1995 · not any column contains live"), what
is still missing ("Format: type a value"), and when a key names no column
("No column ‘foo’: matched as text"). Its **Syntax** button lists the rules
above. Esc closes the list, then the card; the next Esc clears the field.
Half-typed queries never fail: an open bracket closes itself at the end.

- **Ex** turns the whole query round; **Cc** applies to every term.
- **Q** and **Rx** cannot be on together; ticking one switches the other off.
- Only the matching terms are highlighted, not the ones after a `-`.
- On a page with sub-tables each sub-table uses its own columns: `area:` keeps
  nothing in a sub-table without an *Area* column.
- A pinned or recent filter remembers its Q (a **Q** badge in the history).
- Q is off on every new page, like Cc, Rx and Ex. With Q off, the same text is
  plain text again: `format:cd` then looks for "format:cd" in the cells.

### Regular expressions (Rx): the card

With **Rx** on, the same card opens under the global field and reads your
pattern:

- **Valid** (green): the pattern piece by piece. `^Born (to|in)` reads "the
  start of the cell · the text 'Born ' · group 1, holding: either 'to' or
  'in'". Repeats are said after their piece ("one or more times", "optional").
  Under it: each cell is tested on its own, so `^` and `$` are a cell's start
  and end, and whether case counts (Cc) and matching rows are hidden (Ex).
- **Invalid** (red): the faulty spot is marked, with the reason and the fix,
  for example "This ( has no closing ). Write \( for a bracket." Nothing is
  filtered until the pattern is fixed.
- **Examples**: nine patterns (a year from 1980 to 1999, an empty cell, two
  spaces in a row, …). A click puts one into the field; **↶ Back to …** brings
  back what you had typed, until your next key.

The filter's regular expressions have no Unicode flag, so `\p{L}` matches the
letters "p{L}"; the card says so. Esc closes the Examples list, then the card.

**Empty sub-tables disappear.** On a page with sub-tables, while the global
filter or a ⚠️ / ❌ list filter is active, a sub-table left with
no matching row is hidden: its heading line and the table go together. Widen or
clear the filter and it comes back exactly as it was, collapsed or expanded,
with its artwork strip as you left it. A sub-table with a filter of its own (a
column filter, its 🔍 sub-table filter or its ⏳ toggle) stays visible even when
it is empty, so you can still reach that filter and change it. When the filter
matches nothing at all, nothing is hidden: every sub-table stays on screen,
showing "(0 of N)", so the buttons in its column headers stay reachable (for
example ⏱, which can turn a length like "3:11" into the "3:11.666" you typed).
Hover the row
count in the page heading to see how many sub-tables are hidden. Setting (🎨
TABLE FILTER CONFIGURATION): **Hide Empty Sub-tables While Filtering** (on by
default).

<details>
<summary>Filter field states, focus indicators and history</summary>

**Three visual states per input** — idle (empty), active (has text), and error
(an invalid regular expression while **Rx** is on, which also writes
`⚠ Invalid regexp: …` into the status area). All three border colours are
configurable, separately for global and sub-table fields.

**Focus indicators.** A focused column filter gets a search-icon prefix
(default `🔍 `) and a light-yellow background. The prefix is decorative — it is
never part of the filter string, cannot be selected or deleted, and is removed
when the field loses focus. A field left with text keeps a persistent
"has a filter" background; a cleared one loses it entirely.

**History and pinned expressions.** Every expression typed into the global
filter or the load pre-filter is kept in an LRU history (default 50). The ▼
toggle opens a panel with two sections: **📌 Pinned**, a permanent list that
never ages out, and the recent history. Clicking an entry applies it; the ★
button pins it. Edit the pinned list from the panel (`Alt+E`) or from ⚙️
Settings.

**Hidden matches are signalled.** When a match is hidden inside a collapsed
multi-row cell, that cell's ▶ expander turns yellow with a red glyph, and so do
the sub-table and global collapse buttons. Expanding reveals the highlighted
content.

**The ⏳ pending-edits toggle** appears whenever a row credits an entity with
open edits on MusicBrainz. It filters to those rows and rings each pending
marker — a ring rather than a fill, because the thing being marked is already
MusicBrainz's own orange marker and painting over it would erase the signal you
pressed the button to find. On multi-table pages each sub-section gets its own
button and the one in the filter bar becomes a three-state master. (The
**Pending edits** row of the ⚠️ warnings list is a separate filter: it narrows
every sub-section, and those with no pending edits are then hidden, see "Empty
sub-tables disappear" above.)

**Both filter fields are resizable** via the ⋮ handle to their right.

</details>

**Useful keys:** `Ctrl+Shift+G` clears every filter. `Shift+Esc` clears only the
column filters. `Escape` clears the focused field, then removes focus.

---

## The unique-values dropdown

Every column header carries a **📊** button. It opens a panel listing every
distinct value currently visible in that column, each with a count badge, each
with a checkbox. Checking several ORs them together into one column filter.

**A checked value narrows text you already typed — it does not replace it.** If
the box already holds `bruce` and you check *» join phrase: with*, the field
shows both and the rows are the intersection. The count badge is computed
against what is currently visible, which is why it agrees with the result.

**The panel is resizable.** Drag the grip in its lower-right corner to make it
wider (for long values) or taller. The panel stays open when you let go, even
outside it. The size is remembered per page type and column, so a release
tracklist's *Title* column can be wide while its *Length* column stays narrow.
Double-click the grip to go back to the automatic size. Remembered sizes travel
with the 💾/📂 configuration file.

**Sections are grouped by topic.** Each topic (*Entity info*, *Date info*,
*Title info*, …) has one main header, and its sections sit under it as italic
sub-headings such as *» Artist name:*. Entries show only their value
(*Bruce Springsteen*, not *» artist name: Bruce Springsteen* on every line).
The quick filter still searches the full text, so typing `artist name` finds
those entries. A topic with only one section gets a single header line,
e.g. *Video info › Medium format*. Hover over a header for a description.

- **Click** a main header or a sub-heading to collapse or expand it.
- **Ctrl+Click** a main header to do the same to every main header.
- **Ctrl+Click** a sub-heading to do the same to every sub-section of its topic.

A sub-section with more entries than ⚙️ Settings → "Auto-Collapse Sub-Sections
Above" (default **15**, `0` turns it off) opens collapsed, with its entry count
on the heading. If you expand such a sub-section yourself, it stays expanded the
next time. A Ctrl+Click "expand all" is not remembered, so long lists collapse
again on the next open. Your collapse choices travel with the 💾/📂
configuration file. To get the previous flat list of "Topic - Section" headers
back, turn off ⚙️ Settings → "Group Sections By Topic".

<details>
<summary>What else is in that panel</summary>

**A quick-filter bar** at the top filters the list as you type, highlighting
matches. A collapsed section or topic auto-expands when it contains a match, a
topic without any match is hidden, and everything returns to its own state when
you clear the filter.

**Collapsible sections beyond the plain values**, generated from the cells
themselves:

- **🔠 Structure** — empty / single / collapsed / expanded multi-row cells.
- **🚩 Flags** — page-specific markers such as video, cancelled, title mismatch.
- **🖼️ Artwork presence** — "has artwork" / "no artwork", and separately
  "front-image available" for inline thumbnails. This is the only way to filter
  on artwork presence; typing `no` deliberately does not do it, because it would
  also match an image type containing the word.
- **👤 Entity info** — one sub-section per entity type, plus comments and
  aliases.
- **🔀 Join phrases** and **name variations** — the connective text between two
  credited entities.
- **🎚️ Credit details**, **🎭 Roles**, **📅 Release events**, **💿 Format
  info**, **🏷️ Catalog info**, **🔗 Relationship icons**, **⏳ Pending edits**,
  and a **Relationships — Load state** section on pages carrying that column.
  **🧩 Relationship icons - Site kind** counts the same site together whatever
  its country or subdomain (amazon.com, amazon.de and amazon.co.uk are one
  `amazon.*` entry); it appears when some site has two or more such hosts.
- **🔢 Tracks info** — a "Tracks" column's per-medium counts, a multi-medium
  flag, and the summed **Total** (the same number as the "Total Tracks" column:
  "5 + 5 + 5" is `5` under *Tracks* and `15` under *Total*).
- **⏱ Length info** — duration buckets, deviation from the page average, live
  status and, once the ⏱ toggle has put milliseconds on the page, a
  **Milliseconds** split: `≠ .000` (real sub-second precision), `= .000` (whole
  seconds only) and *no millisecond data*. The split is not offered until some
  cell has milliseconds, and it keeps working with ⏱ switched back off, because
  the cells still carry them. On a release tracklist that also has a
  **Recording length** column (see below), that column's own 📊 dropdown
  offers the exact same sections, computed from its own values — plus
  **Track vs recording**: the tracks whose two lengths are flagged, `❌ far
  apart from the other length` and `⚠️ apart beyond the threshold`, counted
  exactly like the **(N) LENGTH** buttons.
- **🎞️ Video info - Medium format** — on a release tracklist's **Video**
  column: `❌ video on a medium that cannot carry video` and `✅ video on a
  video-capable medium` (see "Release tracklists" under "Page-specific
  behaviour").
- **Title info** — on every **Title** column, following MusicBrainz's
  [title style guide](https://musicbrainz.org/doc/Style/Titles), and on the
  columns listed in ⚙️ Settings ("Title Info On These Columns Too", by default
  **Name, Recording, Release, Release group, Release groups, Work** — e.g. an
  artist's recordings, releases and works). Only a cell whose title links a
  recording, release, release group, work or track counts, so an artist or
  label name is never read as a title:
  - **🎶 Medley** — titles starting with `Medley:`, `Medley 2:` or `Medley;`.
    Ticking it marks the `Medley N` prefix.
  - **➗ Multiple titles**, **🔟 Number of titles** and **🎼 Single title** —
    titles joining several songs with a spaced slash
    (`Volare / On an Evening in Roma`): one flag, one entry per number of
    titles, and one entry per title in them (without the medley prefix or
    extra title information). A bare slash, as in `AC/DC`, does not split.
  - **🖋️ Work** — `🚫 no associated work` and `🖋️ has an associated work`, from
    the same row's **Recording of work** column. It only appears where that
    column exists (release tracklists), where the Title cells of the "no
    work" tracks are also tinted with a ⚠️ (see "Release tracklists" under
    "Page-specific behaviour").
  - **➕ Extra title information** (ETI) — a trailing `(…)` or `[…]` whose text
    starts lowercase, such as `(single version)` or `(live)`: one flag plus one
    entry per text. A capitalized group, like `Cecilia (Does Your Mother Know
    You're Out)`, is an alternative title and does not count. Neither does a
    group starting with a lowercase article, conjunction or preposition, like
    `Nancy (with the Laughing Face)`, because title case keeps those words
    lowercase inside a title. Two exceptions come from the keyword list in
    ⚙️ Settings → ⚠️ Findings (version, single, album, live, remix, mix, edit,
    …): a group that **ends** in a keyword written lowercase is ETI whatever it
    starts with (`(Moonitor remix)`, `(U.S. remix)`, `(7” version)`), and a
    group that **starts** with a keyword written capitalized (`(Version 1)`,
    `(Live)`) is ETI too, and is also flagged as a warning (see
    [Warnings and errors](#warnings-and-errors)), because the style guide
    writes ETI in lower case. In the cells themselves, the text of every
    group that counts as ETI is shown in green italics, like a credit
    attribute such as "background" in the Vocals column (switch: ⚙️ Settings
    → ⚠️ Findings → "Show extra title information in green italics").
  - Four more, each with its own switch in ⚙️ Settings: **🪧 Subtitle**
    (`Biography: The Greatest Hits`), **🔂 Series numbering** (`, Volume 1`,
    `, vol. 2`, `, Part 3`, `, Parts I–V`, `, Pt. II`, with one entry per
    number), **📼 Format designation** (`EP`, `LP`, `CD` or `Single` in the
    title) and **🧐 Style issues** (titles cut off with `…`, OC ReMix titles,
    ALL-UPPERCASE titles).
- **🎤 Live title info** — on the same columns as **Title info**, but only for
  titles that link a **release** or a **release group**. They are checked
  against MusicBrainz's
  [live bootleg convention](https://musicbrainz.org/doc/Style/Specific_types_of_releases/Live_bootlegs)
  `YYYY-MM-DD[, early show]: Venue, City, State, Country`, for example
  `2008‐12‐17, early show: Mellon Arena, Pittsburgh, PA, USA`. Titles that
  don't start with a date are ignored, so a studio album or `1984 Revisited`
  never counts. A trailing date part may be missing (`2008‐12`, `2008`), the
  year may be missing in front (`12‐07`), and an unknown part may be written
  `??`. A title may also name several dates, and each date is checked on its
  own: more days of one month (`1978‐08‐21/22/23: Madison Square Garden, …`),
  separate dates each with its own location (`1978‐08‐21: … / 1979‐01‐01:
  …`), or separate dates sharing one location (`1989‐07‐04 / 1990‐04‐22:
  Park West, Chicago, IL, USA`). Such a title is valid unless one of its
  dates is impossible. Switch the sections off with "Unique-Values Dropdown:
  Live Title Info" in ⚙️ Settings.
  - **Validity** — `✅ follows the live title convention` and `❌ impossible
    date` (month 13, day 42, 29 February in a non-leap year). On a release
    group's status sub-tables the status is added, e.g. `✅ follows the live
    title convention (Bootleg)`.
  - **❗ Near miss** — titles that start with a date but aren't in the live
    form: `05.02.1975: …`, `1975-2-5: …`, a missing `: ` after the date, or a
    location without `, `. These are usually data-entry errors.
  - **📅 Date completeness** — complete and incomplete dates, plus one entry
    per date shape (`YYYY-MM-DD`, `YYYY-MM`, `YYYY`, `MM-DD`, `??` for an
    unknown part).
  - **🕗 Additional date info** — one flag plus one entry per text before the
    colon (`early show`, `late show`, …).
  - **🗓️ Multiple dates** — titles with several days of one month, and titles
    with several separate dates.
  - **📍 Location completeness** — how many `, `-separated parts the location
    after the colon has: `2 parts (Venue, City)`, `3 parts (Venue, City,
    Country)`, `4 parts (Venue, City, State, Country)` or `5+ parts`. Only
    some countries have states, so three parts can be complete too. The
    script only counts parts; it cannot tell which one a short location
    lacks.
  - **Separator ‐ only / - only / mixed** — one section per way the date's
    parts are separated: only the Unicode hyphen `‐` (U+2010, the form
    MusicBrainz normalizes to), only a plain `-`, or both. Each section repeats
    the counts for live titles, valid, impossible date, incomplete date and
    additional date information. A year-only date has no separator, so it
    appears in none of the three.

  The title cells are marked too. **Light red with ❌** means an impossible
  date or a near miss. **Light yellow with ⚠️** means a plain `-` anywhere in
  the date. Red wins over yellow, and the cell's tooltip says what is wrong.
  Each tint has its own switch in ⚙️ Settings: "Live Titles: Flag Invalid Dates
  And Near Misses" and "Live Titles: Flag ASCII Date Separators".
- **🏷️ Event name info** — on every **Event** column (artist, place and area
  events, …), for names that link an event. Add more columns with
  "Unique-Values Dropdown: Event Name Info On These Columns Too", or switch
  the sections off with "Unique-Values Dropdown: Event Name Info" in ⚙️
  Settings. Each name is checked against two conventions: the live bootleg
  form `YYYY-MM-DD[, early show]: Venue, City, State, Country` above (for
  example `2026‐10‐03: Merriweather Post Pavilion, Columbia, MD, USA`), and
  the title forms of the [event style guide](https://musicbrainz.org/doc/Style/Event).
  - **Form** — which form a name follows: `📅 live form`, `🎤 "[artist] at
    [venue]"` (`KISS at Rod Laver Arena`), `🎪 "[festival] [N/YYYY]"`
    (`Hellfest 2023, Day 1: Mainstage 01`, `Wacken Open Air 33`), `🚌
    "[tour]: [city]"` (`End of the Road World Tour: Toronto`) or `✍️ free
    form`. The live form is tried first, then "at", then the festival edition,
    then the tour form, so `KISS at Lucca Summer Festival 2023` counts as "at".
    A number after Day, Week, Night, Part, … is not an edition.
  - **🧭 Style guide near miss** — names in none of the forms that almost are
    one, with one entry per reason: `@` or `AT` for `at`, ` - ` for `: `, a
    colon without exactly one space after it (`Tour:City`, `Tour : City`), an
    abbreviated year (`Hellfest '23`) or a year glued to the name
    (`Hellfest2024`). The check is by shape only, so a typo like `Tour ar
    Estadio …` counts as free form.
  - **🎪 Festival edition** — whether a festival name gives a year or a
    running number.
  - **Live form validity, near miss, date completeness, additional date info,
    location completeness and the three Separator sections** — the same
    entries as **Live title info**, for the event names in the live form.

  The Event cells are marked like live titles: **light red with ❌** for an
  impossible date or a live-form near miss, **light yellow with ⚠️** for a
  plain `-` in the date (same two switches as live titles), and **light
  yellow with ⚠️** for a style guide near miss ("Highlight event names that
  almost follow the style guide as WARNING" in ⚙️ Settings → ⚠️ Findings).
- **🏷️ Recording comment info** — a recording's disambiguation comment, on
  the columns that show it: a recording's **Name**/**Recording** cell (the
  Title-info columns above) and a release tracklist's **Disambiguation**
  column. The synthetic **Comment** column is left alone, so the counts appear
  once. A comment counts when it starts with an event type (`live`,
  `soundcheck`, `rehearsal`, `live rehearsal`, `interview`, `audition`,
  `studio`), in one of the forms of the
  [recording style guide](https://musicbrainz.org/doc/Style/Recording#Live_recordings),
  with an optional `; …` at the end:
  `live`, `live, 2002`, `live, Los Angeles, CA, USA`, or
  `live, 2004‐10‐02[, early show]: Gund Arena, Cleveland, OH, USA[; intro]`.
  An uncertain day may be written `2001‐12‐22/23`. Switch the sections off
  with "Unique-Values Dropdown: Recording Comment Info"; name more plain comment
  columns in "… Columns Holding A Recording Comment As Text".
  - **Form** and **Event type** — which of the forms above, and which type.
  - **❗ Near miss** — one entry per reason: a date not written YYYY-MM-DD, no
    `, ` after the type (`live 2004‐10‐02: …`), no `: ` before the location
    (`live, 2004‐10‐02, Gund Arena, …`), a type in capitals (`Live, …`), or a
    live date with no type in front.
  - **Validity, date completeness, additional date info, location
    completeness and the three Separator sections** — as in **Live title
    info**; location completeness also counts `live, City, State, Country`.
  - **❔ Uncertain day** and **📝 Additional info** (the `; …` text).

  The cells are marked like live titles (same two switches): **light red with
  ❌** for an impossible date or a near miss, **light yellow with ⚠️** for a
  plain `-` in the date. On a release tracklist the **Recording date** cell is
  compared with the comment's date: **light red with ❌** when they are
  different dates, **light yellow with ⚠️** when one is less precise
  (`2004-10` vs `2004-10-02`) or only one of them has a date ("Highlight
  recording dates that disagree with the comment" in ⚙️ Settings → ⚠️
  Findings).
- **🎤 Event info** — on the **Event-*** columns split from a recording comment
  (Event-Type, Event-Country, …): **Type** and **Country** list their values;
  **🔤 Country form** tells abbreviations (`USA`, `UK`) from full names
  (`United States`, `Denmark`), so mixed spellings stand out; **Detail** (the
  text between the date and the colon, e.g. `early show`) and **Additional
  info** (the `; …` text) show has / none — counting only comments with an
  event type — and one entry per value. An **Event-Country** of USA or Canada
  whose state is not a two-letter code is tinted **light yellow with ⚠️**
  ("Highlight a missing state for USA/Canada as WARNING"): the state is
  missing (`The Roxy, West Hollywood, USA` puts the city in its place) or
  written out. The style guide's colon-less form `live, Los Angeles, CA, USA`
  is split into City/State/Country like a location after a colon: two or more
  parts after the type with no date first are a location, a single part
  (`live, early show`) stays Event-Detail.
- **🌟 Rating info - Presence** — on every **Rating** column: `🌟 has a rating`
  and `☆ no rating`.
- **🌅 Time info** — a "Time" column's start time as a part of the day: morning
  (04:00-11:59), lunch (12:00-12:59), afternoon (13:00-17:59), evening
  (18:00-23:59) or night (00:00-03:59). An empty cell stays under "empty cells".
- **📛 Relationship types - Credited as** — the `(as “…”)` credit of a
  "Relationship types" item, prefixed with its type (`» instrument as: lead
  guitar`), beside the whole-value list. **Attributes - Identifier type** also
  lists the parts of a slash-joined type separately: a `BUMA/STEMRA ID` badge
  is offered as `BUMA/STEMRA ID`, `BUMA` and `STEMRA ID`.
- **ISRC info** — one sub-section per constituent (country, registrant, year,
  designation) plus a validity flag, on any "ISRCs" column and on ISRC
  Scout's "ISRC" column. An entry whose code
  sits only inside a **collapsed** list item carries a ▶ marker: it is still
  offered (ticking it shows the row and tints the cell's ▶ toggle), the marker
  just says why nothing on screen shows it until the cell is expanded. **ISWC info** — a
  validity flag on any "ISWC" column. See "ISRC/ISWC codes" below.
- **📡 Links info - Platform** — on ISRC Scout's "Links" column of a release
  tracklist: one entry per platform (Spotify, Deezer, …) with the number of
  rows linking to it and the platform's icon. Ticking one outlines its icons.
- **🌐 Links info - Site** and **🧩 Links info - Site kind** — on the link
  columns of the relationship tables (Credits / Relationships buttons), the
  event page's tables and the sidebar tables: "URL" (URLs), "Target" (Via
  release group, Via series) and "Link" (Sidebar: …). One entry per site with
  the number of rows linking to it and the same site icon the link shows;
  *Site kind* counts one site whatever its country or subdomain
  (`amazon.*`, `bandcamp.*`) and appears when some site has two or more such
  hosts. Ticking a site marks its address in the link text.
- **Barcode info** — on any "Barcode" column: a validity flag (✅/⚠️), which
  GS1 format (UPC-A/EAN-13/EAN-8/GTIN-14) a conforming entry matches, and a
  "Same As" list, one entry per group of rows sharing a barcode number
  across different textual representations (e.g. a UPC-A and its own
  zero-padded EAN-13 form), labeled with the actual values involved. See
  "Barcode validation" below.

**Keyboard**: ↑/↓/Home/End navigate, Enter or Space toggles, Escape clears the
quick filter and then closes. The panel closes on an outside click.

**Cosmetics worth knowing**: count badges use a uniform monospace width so the
numbers right-align; flag icons (and, with *Instrument Icons Everywhere*
installed, instrument icons) are on by default and can be switched off; the
visible row count before scrolling is configurable (default 30) and also drives
whether the panel flips upward.

</details>

---

## Warnings and errors

Cells with a data problem are tinted: **light yellow with ⚠️** for a warning,
**light red with ❌** for an error. Hover the cell for what is wrong.

Two buttons in a small bar of their own, right after the SAED button beside
the page heading — **❌ N ▾** for errors, then **⚠️ N ▾** for warnings, each
tinted to match — list every kind of problem the page has, with how many rows
have it. The bar is there only when the page has something to show. The same two lists are rows of the
☰ SAED menu's "Needs attention" group.

```
⚠️ 12 ▾
   ⚠️ All warnings                              10
   ⏱️ Track and recording length differ          3
   🚫 Recording has no associated work           2
   🔠 Title in ALL UPPERCASE                     1
   ⏳ Pending edits                              6
   ✗ Clear warning filters
```

**Click a row to show only the rows with that problem**, in every table and
every sub-table at once. Click it again to show everything. A ticked row is
bold with a ✓, and the list stays open so you can tick several. Rows combine
with each other and with any other filter you set: two problems in the same
column show rows with *either*, two in different columns show rows with
*both*. **✗ Clear warning filters** (or **✗ Clear error filters**) removes only
what that list set. A part is not shown at all while the page has nothing of
its kind (except that ⚠️ always offers "Check title style" on a MusicBrainz
page with titles, see below, and then shows without a number; an Aa button by
the filters offers it too), and the counts
always describe the whole page, not just the rows a filter leaves on screen.

Most rows work by ticking the matching entry in the column's 📊 dropdown — the
**Findings - Warning** / **Findings - Error** section — so you see it in that
column's filter box, and every way of clearing a column filter clears it too.
Problems that can sit in several different columns of one row (pending edits,
live credit dates) filter by row instead, and show a chip beside the global
filter with a ✕ to remove it.

**All warnings / All errors, the first row of each list, shows every row with
a problem of that kind in any column at once**: where two single rows in
different columns show only rows with both, this shows rows with either. Its
number counts rows, so a row with two warnings counts once. While it is on,
the single rows below it are greyed and do nothing; it shows a chip beside the
global filter, and its ✕, the row itself, **✗ Clear … filters** or *Clear ALL
filters* turn it off. All errors and All warnings together show rows with
both. Only what is known so far counts: rows whose data arrives later (a
Brucebase row ▶ Pages has not read, artwork still loading) join once it is in.

**A problem that compares two values shows them one under the other.** Rest
the pointer on the cell: the track name over the recording name, the comment's
venue over the place, the Recording date over the comment's date, the release
group title over the event, the track length over the recording length. Only
the part that differs is marked, down to a single letter or a hyphen ‐ against
-, and a line under them says in words what differs. Two lengths line up digit
by digit, with the gap in a small amber (⚠️) or red (❌) label.

A track name that differs from its recording name says first what kind of
difference it is, in a small label: **Case only** or **Punctuation and spacing
only** (green; "&" counts as "and"), **1–2 characters** (amber: a typo, a
plural, an accent) or **Different** (red: more words, another version). The
📊 menu of the Title column lists the same four kinds, indented under *≠
track/recording name*, so you can keep only, say, the real differences. A ≠
note that names only one of the titles has no kind, so the four can add up to
fewer than the flag.

Problems with a known MusicBrainz form show the title over that form: a live
title, event name or recording comment whose date uses "-" over the same text
with "‐" (only the date's hyphens marked — a hyphen in the venue stays), and
capitalized extra title information over the same title with its keywords in
lower case ("(Live in Asbury Park 2009)" → "(live in Asbury Park 2009)"). A
title ending in "…" shows in one row with the "…" marked: the full title is
not on the page, so nothing is proposed.

A live title, event name or recording comment that *almost* follows the live
form shows the text over the form it almost has, the difference marked: "live,
1993-4-21: Sony Music Studios, …" over "live, 1993‐04‐21: Sony Music Studios,
…", "Live, …" over "live, …", "live 2004‐10‐02: …" over "live, 2004‐10‐02: …",
"1975‐02‐05 The Main Point, …" over "1975‐02‐05: The Main Point, …". Only a fix
that cannot be read two ways is proposed, and only when the result is itself
in the live form. When there is no single answer ("05.02.1975": which part
is the day?), the text shows in one row with the part to rewrite marked.

### Check title style

On a MusicBrainz page with titles (release groups, releases, recordings,
works, a tracklist), an **Aa Check title style** button sits next to the
filters: in the filter bar after Cc / Rx / Ex on a page with one table, and in
every sub-table heading on a page with several. The ⚠️ warnings list starts
with the same **Aa Check title style (MB guidelines)** — even when the page has
no other warning. Click either to check every title on the page against the
MusicBrainz style guide. What it finds joins the menu as five more warnings:

| Warning                               | Example                           | MusicBrainz style                |
|---------------------------------------|-----------------------------------|----------------------------------|
| Aa Title not in MB title case         | Prayer For The Weary              | Prayer for the Weary             |
| ’ ASCII punctuation in title          | Don't Be Lonely                   | Don’t Be Lonely                  |
| , Series number without comma         | Broadcasts Vol. 5                 | Broadcasts, Vol. 5               |
| ft. Featured artist in title          | Song (feat. Somebody)             | the artist belongs in the credit |
| ( ) Extra title information to remove | Come Together [The Beatles Cover] | Come Together                    |

**Event names** (an artist's Events, and any page with an Event column) get
the same Aa button, and one warning of their own: **’ ASCII punctuation in
event name** — "Bruce Springsteen at Max's Kansas City" for "… Max’s Kansas
City", "Springsteen on Broadway..." for "…Broadway…", "2024-2025" for
"2024–2025". Only the punctuation: an event name is written as on the poster
(MusicBrainz's event guide: "reputation Stadium Tour: Seattle"), so its
capitalization is never checked. Two things are left to the event warnings
that already exist, so nothing is flagged twice: the date of a live-form name
("1975-08-13: …", flagged as a date with "-") and names that almost follow the
event guide ("KISS - Rod Laver Arena", "Hellfest '23"). On a page with only
events the button and panel count "names", and the panel lists only this one
warning; on a page with both, one click checks titles and event names.

Rest the pointer on a flagged cell to see the title over its MusicBrainz style,
with only the letters or marks that differ highlighted. Nothing is changed:
the check only points things out.

It flags only what the guideline is sure about. It never flags:

- titles that read as another language, or are written in sentence case
  ("Bolji nego ja"), and titles in Cyrillic, Greek or Armenian letters;
- live bootleg titles ("1977‐05‐13, late show: …");
- a capitalized short preposition that may belong to a verb ("Take On Me",
  "Stand By Me"), or "The" after "&" ("& The E Street Band");
- lower-case words inside "( … )" (descriptive extra title information);
- anything in "[ … ]" (file names, "[unknown]").

After the check each Aa button shows its own result: **Aa 4 titles off-style
▾** in amber for its table (or the page), or a green **✓ Style OK** when there
is nothing to fix. Click it, or rest the pointer on it, to open a small panel:

- how many titles were checked, how long it took, how many are off-style;
- the five warnings with their counts (for a sub-table: here / on the page).
  A warning found on the page is a white box with a checkbox and its count in
  an amber pill; one found nowhere is greyed out, with no checkbox and "—".
  Tick one to show only those rows — in every table, exactly like the same
  row of the ⚠️ list, which shows the tick too;
- the titles of that table, each struck through over its MusicBrainz style
  (or a note, for a featured artist). Click one to scroll to its row;
- **Check every page by itself**, the same switch as in ⚙️ Settings.

Esc closes the panel; a click outside closes it too.

The check is not run by itself, because it costs about 0.2 seconds per
10,000 different titles. After the click it stays on for the page until you
reload it, and the first row of the ⚠️ list then says how many titles it
checked and how long that took. To run it on every page by itself, turn on ⚙️
Settings → ⚠️ Findings → **Check title style automatically**. Each of the five
warnings has its own switch there, plus one for their yellow tint.

**The hint.** On a page whose titles are not checked, a short note appears
under the first Aa button a moment after the page renders: **Check now**,
**Always check** (turns on the automatic check, so the note is not needed any
more), or **Not now**. It closes by itself after 14 seconds, on Esc, or when
you click anywhere else (that counts as Not now). It
comes back on the next page until you tick **Don’t show this again** (⚙️
Settings → ⚠️ Findings → **Offer the title-style check in a hint** brings it
back).

<details>
<summary>What is checked</summary>

| Level | Problem                                                         | Where                                       |
|-------|-----------------------------------------------------------------|---------------------------------------------|
| ⚠️     | Track and recording length differ by more than the threshold    | Release tracklist: Length, Recording length |
| ⚠️     | Recording has no associated work                                | Release tracklist: Title                    |
| ⚠️     | Title names a remixer ("(X remix)"), no remixer credited        | Release tracklist: Title                    |
| ⚠️     | Medley title ("A / B") has more parts than linked works         | Release tracklist: Title                    |
| ⚠️     | Possible duplicate recording (Fusion's rules, see below)        | Recordings: Name; tracklist: Title          |
| ⚠️     | Release role does not fit its format (glass mastered on vinyl)  | Release Credits: Relationship               |
| ⚠️     | ℗ notice in the annotation that no relationship has             | Release page: Annotation                    |
| ⚠️     | Live title date uses a plain "-" instead of "‐" (U+2010)        | Release and release group titles            |
| ⚠️     | Event name date uses a plain "-" instead of "‐" (U+2010)        | Event columns                               |
| ⚠️     | Event name almost follows the event style guide                 | Event columns                               |
| ⚠️     | Recording comment date uses a plain "-" instead of "‐"          | Name / Recording / Disambiguation           |
| ⚠️     | Recording date and comment date differ in precision             | Release tracklist: Recording date           |
| ⚠️     | Main-event track differs from the release group title           | Release tracklist: event columns            |
| ⚠️     | No state code for a USA/Canada event location                   | Event-Country                               |
| ⚠️     | Setlist MBID written with uppercase letters                     | Event page: Song, Additional artists        |
| ⚠️     | Title in ALL UPPERCASE                                          | Title columns                               |
| ⚠️     | Title truncated with "…"                                        | Title columns                               |
| ⚠️     | Extra title information starts uppercase, e.g. "(Version 1)"    | Title columns                               |
| ⚠️     | Track name differs from recording name (jesus2099's "≠" marker) | Release tracklist: Title                    |
| ⚠️     | Title not in MB title case (after "Check title style")          | Title columns                               |
| ⚠️     | ASCII punctuation in title (after "Check title style")          | Title columns                               |
| ⚠️     | Series number without comma (after "Check title style")         | Title columns                               |
| ⚠️     | Featured artist in title (after "Check title style")            | Title columns                               |
| ⚠️     | Extra title information to remove (after "Check title style")   | Title columns                               |
| ⚠️     | ASCII punctuation in event name (after "Check title style")     | Event columns                               |
| ⚠️     | 🟠 Release has low data quality                                 | Release / Title columns                     |
| ⚠️     | Invalid ISRC / ISWC / barcode format                            | ISRCs, ISRC, ISWC, Barcode                  |
| ⚠️     | Release has no barcode entered (an empty cell, not "[none]")    | Release lists: Barcode                      |
| ⚠️     | Label without a catalog number ("[no label]" excepted)          | Release lists: Catalog#                     |
| ⚠️     | Release has no release event (no date, no country)              | Release lists: Date (or Country/Date)       |
| ⚠️     | Track has no length ("?:??")                                    | Release tracklist: Length                   |
| ⚠️     | Artist credit ends with a join phrase ("A, B,", "… feat.")      | Artist, Track artist, Recording artist      |
| ⚠️     | Artwork has no Front image (releases with artwork only)         | CAA                                         |
| ⚠️     | Physical release artwork has no Medium image                    | CAA (needs a Format column)                 |
| ⚠️     | Several links to one site in Relationships (once loaded)        | Relationships                               |
| ⚠️     | The same page linked twice in Relationships (once loaded)       | Relationships                               |
| ⚠️     | Old springsteenlyrics.com address in the annotation             | Annotation                                  |
| ⚠️     | MB-Event: no Brucebase link (once looked up)                    | Brucebase year: MB-Event                    |
| ⚠️     | Brucebase entry with a comma after its date                     | Brucebase detail pages: Date                |
| ⚠️     | Brucebase event page with an "Onstage" tab (once read)          | Brucebase year: Content                     |
| ⚠️     | Brucebase event page adds "(Early)", "(Late)", … (once read)    | Brucebase year: Event                       |
| ⚠️     | Brucebase anchor with another date than its entry               | Brucebase year: Event                       |
| ⚠️     | Brucebase anchor letter differs from the event page's address   | Brucebase year: Event                       |
| ⚠️     | Brucebase listing entry with a wrong link to the year page      | Brucebase year listing: Event               |
| ⚠️     | Brucebase event page names its venue differently (once read)    | Brucebase year: Venue                       |
| ⚠️     | Brucebase setlist: a song is written differently (once read)    | Brucebase year: Setlist                     |
| ⚠️     | Brucebase setlist: a set is named differently (once read)       | Brucebase year: Setlist                     |
| ⚠️     | Brucebase title with two blanks or a blank before a comma       | Brucebase year and year listing: Event      |
| ⚠️     | Brucebase tags: a tag that is not expected (once read)          | Brucebase year and year listing: Tags       |
| ⚠️     | Brucebase page without a parent page (Brucebase feed)           | Brucebase lists: Event, Title, Name, Page   |
| ⚠️     | Brucebase page without its first-letter tag (Brucebase feed)    | Brucebase lists: Event, Title, Name, Page   |
| ⚠️     | Brucebase page with a date tag that is not its date (Brucebase feed) | Brucebase lists: Event, Title, Name, Page   |
| ⚠️     | Brucebase page tagged "files" without a picture (Brucebase feed) | Brucebase lists: Event, Title, Name, Page   |
| ⚠️     | Brucebase page named differently from its show (Brucebase feed) | Brucebase lists: Event, Title, Name, Page   |
| ⚠️     | Two events link one Brucebase entry (Brucebase feed)            | Event lists: Event                          |
| ⚠️     | Brucebase link is no year-page anchor (Brucebase feed)          | Event lists: Event                          |
| ⚠️     | Brucebase entry has another date (Brucebase feed)               | Event lists: Event                          |
| ⚠️     | Two works link one Brucebase song (Brucebase feed)              | Works lists: Work                           |
| ⚠️     | Work title differs from its Brucebase song (Brucebase feed)     | Works lists: Work                           |
| ⚠️     | Pending edits                                                   | any column                                  |
| ⚠️     | Live credit without a date                                      | Release tracklist: credit columns           |
| ❌    | MB-Event: the Brucebase link differs (once looked up)           | Brucebase year: MB-Event                    |
| ❌    | Brucebase event page named differently from the year page (once read) | Brucebase year: Event                 |
| ❌    | Brucebase event page links another entry of the year page (once read) | Brucebase year: Event                 |
| ❌    | Brucebase anchor used by two entries of the year page                 | Brucebase year: Event                 |
| ❌    | Brucebase listing entry named differently from the year page          | Brucebase year listing: Event         |
| ❌    | Brucebase year entry missing from the year's listing (once read)      | Brucebase year: Event                 |
| ❌    | Brucebase setlist: songs differ from the event page (once read)       | Brucebase year: Setlist               |
| ❌    | Brucebase tags: an expected tag is missing (once read)                | Brucebase year and year listing: Tags |
| ❌    | Brucebase page titled differently from its show (Brucebase feed)      | Brucebase lists: Event, Title, Name, Page |
| ❌    | Brucebase page without any tag (Brucebase feed)                       | Brucebase lists: Event, Title, Name, Page |
| ❌    | Brucebase page without a date tag of its date (Brucebase feed)        | Brucebase lists: Event, Title, Name, Page |
| ❌    | Brucebase link reaches no entry (Brucebase feed)                      | Event lists: Event                        |
| ❌    | Brucebase link reaches nothing (Brucebase feed)                       | Works lists: Work                         |
| ❌    | Double-encoded text (springsteenlyrics.com)                     | springsteenlyrics.com: any column (the lyrics index: once the song's page was read) |
| ❌    | Track and recording length far apart                            | Release tracklist: Length, Recording length |
| ❌    | Video on a medium that cannot carry video                       | Release tracklist: Video                    |
| ❌    | Live title with an impossible date                              | Release and release group titles            |
| ❌    | Title starts with a date but is not a live title                | Release and release group titles            |
| ❌    | Event name with an impossible date                              | Event columns                               |
| ❌    | Event name starts with a date but is not in the live form       | Event columns                               |
| ❌    | Recording comment with an impossible date                       | Name / Recording / Disambiguation           |
| ❌    | Recording comment almost in the live form                       | Name / Recording / Disambiguation           |
| ❌    | Recording date differs from the comment date                    | Release tracklist: Recording date           |
| ❌    | Recorded at event differs from the comment                      | Release tracklist: Recorded at event        |
| ❌    | Recorded at place differs from the comment venue                | Release tracklist: Recorded at place        |
| ❌    | Live credit date differs from the recording date                | Release tracklist: credit columns           |
| ❌    | Barcode is all zeros (000000000000)                             | Release lists: Barcode                      |

A flagged cell's hover card names the problem and, where there is one, the
cell's own detail. *Live credit without a date* names the date the credit is
most likely from: the recording's own "live recording of" date, which the
credit was checked against ("probably 1988-04-27").

**One check is about the whole release, not a cell.** On a release page
(Tracklist or Credits), a line of the annotation that is a ℗ notice, as on a
sleeve ("℗ 1975 CBS Inc.", "(P) 1980 …", "Phonographic Copyright (p) – …"), is
tinted with a ⚠️ when neither the release nor any of its recordings has a
phonographic copyright relationship. Hover (or tap) the line for why; the
card shows the holder as read, which is not compared with anything. The ⚠️
list shows it first, under **This release**, and the table problems under
**In the tables**; clicking it opens the Annotation, scrolls to the line and
flashes it — there are no rows to filter. A ℗ on even one recording is enough,
© lines are not checked (a © is often the songs' publisher, which belongs on
the work), and nothing is flagged while some of a long release's tracks are not
on the page. It reads only what the page already has. The rule comes from
majkinetor's Group Therapy.

```
⚠️ 1 ▾
   THIS RELEASE
   ℗  ℗ notice with no relationship              1
      CBS, Inc. · click to show it in the annotation
   ─────────────
   IN THE TABLES
   No table findings on this release.
```

**Possible duplicate recordings.** On an artist's recordings and on a release
tracklist, a recording that looks like another one on the same page gets a ⚠️
👯 *Possible duplicate recording* on its title. The rules are those of
majkinetor's Fusion, taken over unchanged, so this script and Fusion agree on
what a duplicate is; Fusion does not need to be installed, and nothing is
looked up, only what the page shows is read. Two recordings count as the same
one when they share an ISRC (or an AcoustID, where the page has that column),
or, at the *normal* cutoff, when they have the same title and artists and
lengths within 5 seconds. Never put together: a video and an audio recording,
a live and a studio one, two different venues or dates (read from the
recording comment, "live, 1975‐11‐18: Hammersmith Odeon, …", and from the
Recorded at place / in area columns), lengths more than 30 seconds apart, two
ISRCs of one batch (same registrant and year, none shared), and a recording
with an open edit. Hover the title for the group: the other recordings with
their length, comment and ISRCs, what they share, Fusion's tier (strict /
normal / loose) and which other recordings were kept apart, and why. The 📊
of the title column has a section *Duplicate recordings - Group* with one
entry per group ("Thunder Road · ISRC"); ticking one shows that group's rows.
How close a match must be is set in ⚙️ Settings → ⚠️ Findings → *Possible
duplicate recordings: how close is a match*. *Auto* is strict (a shared ISRC
only) on an artist's recordings, where many live takes share a title and a
length, and normal on a release tracklist. Columns that load later (AcoustIDs,
Performance attributes, Recording of work) group the page again once they are
in.

The tint of each newly highlighted problem has its own switch in ⚙️ Settings →
⚠️ Findings; turning one off keeps the problem in the menu. The menus
themselves can be switched off there too. Length, video, no-work and live-title
flags keep their existing switches in 💿 Release tracklist and the live title
settings. One tint starts off: *Release has no barcode entered*. Most older
releases never had a barcode entered, so it would colour a large part of a long
list; the ⚠️ menu counts and filters those releases either way.

</details>

---

## Sorting

Click a column header to sort ascending, again for descending, a third time to
restore the original order. The indicator goes `⇅ → ▲ → ▼`.

- **Multi-column sort**: `Ctrl+Click` ▲ or ▼ adds a column to the chain. The
  header shows its position in the chain.
- **Durations sort as durations**, not as text, and `?:??` is pinned last in
  both directions.
- **Large tables** sort through a chunked asynchronous merge sort with a
  progress indicator, so the page stays responsive.
- **On a multi-table page, sorting one sub-table rebuilds only that one.**

---

## Columns

**👁️ Visible** hides and shows columns per table, remembered per page type.
**↔️ Resize** fits every column to its content; columns can also be dragged by
their right edge, and a column can never be dragged narrower than its own
header needs. The CAA and EAA columns are fitted to a fully loaded artwork
line from the start, so the image count and the type letters stay on one line
even while the artwork is still arriving.

**Hover a column header** to see what the column holds. The tooltip shows the
column's name in bold, then the explanation. Columns the script adds explain
where their data comes from, for example *Derived from 'Comment': the event
date …*. MusicBrainz's own columns (Artist, Catalog#, Country/Date, Type, …)
get a description of their own. Where a name means different things, the
description fits the page: on an artist's Events page, *Type* is the kind of
event. To turn the descriptions of MusicBrainz's columns off, use *Explain
MusicBrainz columns in header tooltips* (🎨 UI FEATURES). On other sites
(Discogs, the Springsteen sites) only the script's own columns have such a
tooltip.

**Scrolling down** keeps the page heading with the action buttons and the
status line ("Loaded … Fetching …") at the top of the window, from the moment
the page opens, and once the table is shown the section bar with the global
filter and the row count right under them, so you can see the counts and
filter at any point of a long table. In a window too small for all of that,
the heading scrolls away and the bars still stay. On a page with several sub-tables the bar of the
sub-table you are in (with its own filter) stays right under it, and the next
sub-table's bar takes its place as you scroll into it. The column headers stay
under the bars (*Enable Sticky Filter Bars* and *Enable Sticky Headers* in 📌
Table stickiness; with the first off, only the column headers stay). Sections
that come after the data in the page, which the script normally moves above it
(*Relocate trailing h2 sections before data table*), scroll under the bar if
that setting is off.

**Scrolling a wide table sideways** keeps the first (sticky) column and the page
around it in place: the MusicBrainz top header, the entity
header with its action bar, the tabs and every h2/h3 bar stay where they are
instead of scrolling off to the left, and so does everything else on the page
that is not a wide table: any section you have expanded, such as Credits, the
Annotation or the Wikipedia extract; the text and forms above the table, such
as an alias page's introduction or a search form; the "Loaded … Fetching …"
status line; and the big cover-art strips above a table, which wrap to the
window's width meanwhile
(*Enable Sticky Page Headers* in 📌 Table stickiness). The sticky column then
stops in line with the h2 or h3 bar above its table, not at the window's left
edge, and nothing scrolls into the strip to its left. A column in front of it,
such as "#" before "Title", stays at that line too, and the sticky column
slides over it. On the right, a wide table ends on the same line as the bars
above it, so no row shows beside a bar while the bars stay at the top. A table that fits in the window, such as an artist's
one-column "Artist credits" or a short sub-table next to wide ones, stays
completely in place while the page scrolls, like the bars.
This only engages while the page really is wider than the window.
It stays off while the sidebar is expanded and columns are not auto-resized,
because widening the page would push the sidebar off-screen. On a phone or
tablet it is off unless you also tick *Sticky Page Headers on touch devices*
(see [On a phone or tablet](#on-a-phone-or-tablet)).

<details>
<summary>Extracted, derived and injected columns</summary>

Several page types gain columns this script builds from what is already on the
page — dates split into year/month/day, locations split into venue, city,
region and country, artist credits split from their join phrases, and so on.
They are colour-coded in the header: **extracted** columns (greenish grey) come
from splitting an existing column, **derived** ones (sandy beige) are computed.
Both colours are configurable.

Some columns are fetched rather than derived — see
[The Relationships column](#the-relationships-column) and the Release events
column, both of which load after the table appears and can be filtered and
sorted while they do.

**Default hidden columns per page type** is a table setting in ⚙️ Settings: name
a page type and the columns to start hidden there.

**Numeric columns are aligned** on their digits, and durations on their colon,
so a column of times reads as a column rather than as ragged text.

</details>

---

## Collapsing and expanding

- Click an **h2** heading to collapse its whole section; `Ctrl+2` toggles them
  all. `Ctrl+3` does the same for **h3** sub-section headings.
- The sub-headings inside **Credits** (*Release*, *Release group*) and the
  headings inside an **Annotation** collapse on a click too. `Ctrl+Click` one
  of them to do the same to every sub-heading of that section; the other
  sections are left alone. Once an Annotation is fully shown, MusicBrainz's
  own *Show less…* link under it is removed: the Annotation heading already
  collapses it.
- A cell holding several items collapses to its first, with a **▶N▤** toggle
  showing how many are hidden. The column header carries a toggle that does the
  whole column.
- Long prose cells (annotations, edit notes) clamp to a few lines with a
  *more* / *less* toggle.
- `Ctrl+Click` a prose toggle, or a column header's toggle, to force-expand —
  including any wiki headings nested inside the cell.

---

## The sidebar

After a table is shown, the MusicBrainz sidebar's sections (*Artist
information*, *Tags*, *External links*, *Editing*, …) open and close with a
click on their heading, or with Enter or Space. `Ctrl+Click` one to open or
close every sidebar section; the headings of the main page are left alone.
**Open all** and **Close all** at the top of the sidebar do the same.

- **Remembered.** A section you open is open again the next time you show a
  table on the same kind of page (artist pages, label pages, …). A section you
  never opened starts closed. Turn this off with *Remember open sidebar
  sections*, or open everything every time with *Open every sidebar section*.
- **Counts.** Each heading shows how many entries its section holds.
- **Sub-sections.** *Genres* and *Other tags* under Tags, and the two lists
  under Collections, open and close on their own, and are remembered too.
- **External links by kind.** The links are grouped under Official, Social,
  Streaming, Concerts, Lyrics, Databases, Stores and Other, each group opening
  and closing on its own. *View all relationships* stays at the end. Turn the
  grouping off with *Group external links by kind*.
- **The handle** (*Collabsable sidebar*). The small ▶/◀ tab at the top-left
  corner of the sidebar closes the whole sidebar and opens it again; closed,
  the tab waits at the right edge of the window. On a page wider than the
  window the opened sidebar stays at the window's right edge, in sight at
  any horizontal scroll. The tab is there as soon as the page opens, before
  any button is pressed, with the sidebar open and the page laid out as
  MusicBrainz draws it; there it closes and opens without the slide. Once a
  button has rendered the table, *Start with sidebar collapsed* closes it
  (without the slide). *Sidebar handle before a button is pressed* switches
  the early tab off; *Start with sidebar collapsed before a button is
  pressed* closes the sidebar from the start.
- **Other scripts.** Whatever another userscript adds to the sidebar stays
  where it put it. Its headings open and close like the others; nothing of it
  is read or moved. There are two exceptions: the sidebar picture below, and
  the search links of jesus2099's *mb. ALL LINKS*, which the Sidebar cards
  and tables below show as one *Search* group.
- **The picture** (as soon as the page opens, no table needed). The photo or
  logo from Wikimedia Commons at the top of the sidebar shows the same card as
  an image in a *CAA*/*EAA* column when you point at it — the picture, where
  it comes from and its file name — and opens in the
  [artwork viewer](#cover-art) on a click, Enter or Space, with *Open on
  Commons* in its bar. A small copy appears at the start of the page heading,
  so it stays in sight with the sidebar closed. Nothing extra is loaded: it is
  the picture already shown. MusicBrainz has switched its own sidebar picture
  off, so on musicbrainz.org today that picture comes from another userscript
  you have installed; MusicBrainz's own works too, should it come back.
  An instrument's drawing (MusicBrainz shows one from the IROMBOOK on many
  instrument pages) works the same way on every tab of the instrument: card,
  viewer, and the copy at the start of the heading, there before and after
  you load the table. A drawing is shown whole in the copy, not cropped, and
  its viewer bar has no Commons link.
  On a release, release group or event page, the front cover (an event's
  event art) from the sidebar gets the copy at the start of the heading too.
  Pointing at the copy, or at the sidebar's own cover, shows the card of a
  *CAA*/*EAA* column: every image of the release (or event), the main front
  starred, Space for all of them, Shift for bigger ones. They are asked for
  on that first hover, not before. A click, Enter or Space on either opens
  them all in the viewer, starting at the front; a Ctrl-click on the
  sidebar's cover still opens MusicBrainz's own window.
  Switches: *Sidebar picture: hover card and viewer*, *Sidebar picture beside
  the name*.
- **Every picture of the entity's links.** An artist, label, place, series,
  instrument or area often links pictures MusicBrainz itself does not show: a
  label's logos, an artist's photo on Wikimedia Commons, a poster. The script
  shows them in the copy at the start of the heading: one picture, or several
  that fade from one to the next every 6 seconds (not while you point at it).
  Point at it for ‹ › (or press ← →) and the card of the one shown; a click
  opens all of them in the viewer. A picture link that does not load is left
  out. To find them the script asks MusicBrainz once for the entity's links,
  a few seconds after the page opens, and remembers the answer (the preview
  window uses the same one); with the *MusicBrainz Entity Images* userscript
  installed it uses that script's pictures and asks nothing. On an artist's
  or a label's page, the picture majkinetor's *Event Horizon* already knows
  (once it has looked the artist or label up) joins the turn last, its dot
  ringed in blue; nothing is asked for it. An area's page shows its map
  (with the flag on its corner), flag, coat of arms, seal and image only once
  a preview window asked Wikidata for them, and asks nothing itself. Switch:
  *Entity pictures from its links* (and *Also Event Horizon's pictures, when
  it is installed*).
- **The picture in previews.** The link previews of an artist, a label, a
  place or an area show its picture too, once you have pressed Space on one: see
  *Link previews on MusicBrainz* under [Page-specific
  behaviour](#page-specific-behaviour).
- **The sidebar under Credits / Relationships.** After the page's own button
  (*Tracks*, *Releases*, *Artist RGs*, …) has shown its table, a **Sidebar**
  heading comes right below the *Credits* or *Relationships* section (on a
  page without one, or where *Relationships* is the table itself, as on an
  event page: right above the table). Under it, the sidebar's
  information, labels, release events, external links and tags are small
  cards: facts as *name → value* lines in a column on the left, links as
  chips grouped by kind (Official, Social, Streaming, …) beside them, tags as
  pills with their votes. Pointing at a pill's number explains it: the tag's
  vote total on this entity (tagging or upvoting adds 1, a downvote takes 1
  away; MusicBrainz shows a tag only while its total is above 0). Pointing at
  the tag's name shows its link preview. In a narrow window the facts come first and the
  links below them. A link's chip shows only the link; a link listed under it
  (the Wikipedia article under a Wikidata link) is a small *› en* link after
  it. A link shows the same site icon in front of its name as in the real
  sidebar (none where the sidebar shows none). Pointing at a link shows its
  site and full address; with link previews on, that box sits above the
  preview card, as elsewhere.
  With jesus2099's *mb. ALL LINKS* installed, its *Search the web*, *Search in
  the whitelist* and *Search further* lists are one **Search** card (closed
  at first) between the link cards. It is an index: each section (*By genre*,
  *By area*, …) is a box of its own, with its groups' names in italics in a
  column on the left (*Rock*, *Japan*, …) and their sites beside them, each
  site in one piece with its icon. *Search the web* is one row. Variants of one site are one entry with small links, for example
  *Prog Archives (barcode, name)*. Sections with nothing for this kind of page
  are named once at the foot. The switch at the top (*All*, *Web*,
  *Whitelist*, *Further*) shows one list at a time, and the box finds a site
  by its name, variant, section or group; Esc empties it. Pointing at a
  search link names the site it searches, also when the script sends the
  search through its forwarding page.
  They are for reading: no filter, no sorting. The heading starts closed (a
  click opens it; *… start the 'Sidebar' section closed* off: it starts open)
  and opens and closes like any other. Inside, every card starts open except **Search**, which starts
  closed, marked with ▶. With *Information card* chosen instead, only the
  first information card (*Artist information*, *Release group information*,
  …) starts open, and after *Show all Tracks for Release* the release's
  *Additional details*, *Labels* and *Release events* too, next to *Release
  information*. A click on a card's title (or Enter) opens or closes it;
  **Ctrl+Click** (Cmd+Click on a Mac) opens or closes every card at once,
  following the one you clicked. Hovering a title shows what the card holds.
  It reads the page itself, so nothing is loaded. Switches: *Sidebar facts below
  Credits/Relationships*, *… start the 'Sidebar' section closed*, *… cards
  that start open* (No card / Information card / Every card but Search, the
  default / Every card), and *… on a
  release: also Additional details, Labels and Release events*.
- **The sidebar in the Credits / Relationships view.** After *Credits* (on a
  release) or *Relationships* (series, work, release group, recording; the
  place, area and instrument pages' own button), the sidebar's groups follow
  the relationship tables as tables of their own, named *Sidebar: Release
  information*, *Sidebar: Labels*, … They share the heading's filter, and you
  can sort them and use the 📊 dropdown on them like on the others. A sidebar
  link that is already a row of a relationship table is left out (a
  release's own URLs and its release group's are both there already); a
  links table with nothing left is left out with it. The search links of
  *mb. ALL LINKS* are one table, *Sidebar: Search*, with the list, section
  and group each link is under. Links show their site icons here too, and
  so do the URL rows of the relationship tables (a release's own links and
  its release group's), with the icon the sidebar shows for the same link.
  Switches: *Sidebar
  tables in the Credits/Relationships view*, *… skip links already in a
  relationship table*. *… include external links* and *… include tags*
  apply to both views.
- **🗂 Sidebar as tables** (off by default; turn it on with *'Sidebar as
  tables' button*). On artist, label, event, release group,
  recording, work, release, series, place, area and instrument pages this
  button shows the sidebar's information (*Sort name*, *Born*, *Area*, …),
  its external links (with their site and kind) and its tags (genre or tag,
  with votes) as tables. On a release you also get its additional details,
  its labels with their catalog numbers, its release events, and the release
  group's external links, each as its own table. You can filter, sort and use
  the 📊 dropdown on them like on any other table. It reads the page itself,
  so nothing is loaded, and the sidebar stays as it is. Pressing another
  button afterwards reloads the page first, as every second press does. A
  saved "Sidebar as tables" view loads back from disk as the same tables.
  Place, area and instrument pages keep the button with *Relationships as
  tables* switched off.

The switches are in ⚙️ Settings, next to *Collabsable sidebar*.

---

## Cover art

On pages that support it, the script pulls covers from the Cover Art Archive
(and event art from the Event Art Archive):

- a **small icon** in its own column,
- an **inline thumbnail** in the Release or Title column,
- a **big picture strip** under each sub-table heading.

<details>
<summary>How the artwork controls behave</summary>

**The big strips start collapsed** and load nothing until you press their
toggle. That is the default because a large discography is hundreds of
requests, and the archive has no bulk endpoint — it is one request per release.

**Per table and page-wide.** Each sub-table heading gets its own artwork
controls, plus a page-wide set: a toggle, a **⟳** reload, a **⚠⟳** that retries
only what failed, and a **📊** artwork summary panel for that table. They render
as one segmented control per source, so CAA and EAA never read as one group.

**The summary panel costs no requests** — it reports what has already been
fetched. While a load is still running it says so, including how deep the queue
is, because on a large listing the metadata lookups are deliberately queued
behind the images and can be a long way off.

**Failures are distinguished from absences.** "The archive has no artwork for
this release" and "the request failed" both render as no artwork, so the ⚠⟳
button's count is the only way to tell them apart. A transient failure is never
written to the cache.

**Cache-hint glyphs** (🟢/🟡/🔵/🗄️/⚠️) can be shown on icons, strip images and
inline thumbnails, reporting where each image came from. Images are cached in
IndexedDB with a configurable TTL and size.

**Sizes and concurrency** — small and big fetch sizes (250 / 500 / 1200), a
maximum display height, and a request concurrency limit — are all settings.

</details>

<details>
<summary>The CAA/EAA cell: tiles, type chips, cards and the viewer</summary>

**Type chips.** After the image count, each cell shows one small letter chip
per artwork type — **F**ront, **B**ack, **Sp**ine, **M**edium, **B**oo**k**let,
**T**ray by default: filled when the release has an image of that type (with a
small number when it has several), hollow when it has none, and ⏳ when an
image is waiting for approval. So a collapsed cell already tells "front, back
and medium, no booklet". EAA cells use the event types (Poster, Banner,
Schedule, Setlist, Ticket). The letters are not text: a filter for "B" never
matches them.

**Expanded cell layouts.** Expanding a cell (▶) shows its images as a
**grid** of tiles by default, with the types and comment on each tile and ★ on
the archive's main front. **Grouped** puts the tiles under each image's first
type ("Medium ×3"); **list** is the original one-line-per-image layout. The
**▦** button in the column header switches all tables at once. Filtering is
the same in every layout: a filter such as "Medi" or "outs" still finds the
row, and the matching text is marked on the tile, which is outlined as well
(the caption is cut to one line).

**Expanding a whole column.** The ▶ of the artwork button at the left of the
column header (▶🖼) expands or collapses every artwork cell of that table. The
**▶N▤** button at the right of the header — N is the number of artwork cells
— does exactly the same, and always shows the same state. The "expand all
multi-row cells" buttons in the section headings leave artwork cells alone,
since opening all of them would load every thumbnail on the page.

**Cards.** Hovering the artwork icon or the image count shows a card with the
release's whole artwork: a tile per image (★ main front), a tally of the types,
pending images, and — while a filter matches — the images it matches, marked
the same way. The card shows at most 12 tiles and a "+N" for the rest
(*Tiles shown in the artwork card*). While it shows:

- **Space** draws every image; Space again goes back to the first 12. With
  nothing cut off, Space does what a click does: it opens the artwork viewer
  (also on a cover whose card is switched off or still loading). While you
  are typing into a field, or with Shift, Ctrl, Alt or ⌘ held, Space keeps its
  usual meaning.
- **Shift** held draws the tiles bigger (*Tile size in the artwork card while
  Shift is held*, 150 px), also when Shift is already down as the pointer
  reaches the icon. Release it to go back.
- Both together give every image at the bigger size. The card cannot scroll,
  so it shrinks its tiles until it fits the window.

Every image starts again at 12 on the next hover. The same keys work on the
cards of the relationship-list covers, of discogs.com's Image column and of
springsteenlyrics.com's Cover column.
Bigger tiles cost no request; every image loads the thumbnails that were left
out. Hovering one image of an expanded cell shows its card: the
preview, its types and comment, its position ("Image 6 of 10 · Medium 2 of 3"),
main front/back, the sizes the archive has and its archive id.

**The viewer.** Click an image of an expanded cell — or the artwork icon,
which opens the main front — to open the full-screen viewer (the one the
release page's **Cover art** section uses, see *Release tracklists* under
*Page-specific behaviour*). From a column it goes beyond one release: **← →**
at the last/first image continue into the next/previous row, and
**Shift+← →** jump between rows. Only the rows the filters leave visible are
stepped through. Ctrl-click (or middle-click) the icon to follow the link
instead.

**The big-picture strip and the relationship lists open the viewer too.** A
click on an image of the strip above a table opens the viewer on that
release's (or event's) images, instead of leaving the page. So does a click on
a small cover in a relationship list, such as the release group page's
*Relationships* section ("includes:", "single/EP which was taken from:"),
where hovering that cover shows the release's artwork card (its images, count
and types). The card's record is fetched on the first hover, one request.
Ctrl-click follows the link in a new tab, and asks nothing.

With jesus2099's *mb. FUNKEY ILLUSTRATED RECORDS* installed, the images of
its big picture strip on the page as MusicBrainz shows it (before any "Show
all" button: above a release group's releases, in its *Relationships*, on a
tag's or an editor's ratings page, in a release's *Credits*) work the same
way: a hover shows that release's or release group's artwork card, a click
opens the viewer. So does its small cover before each release group name in
a list (a tag's *Release groups*, an editor's ratings). After a "Show all" render that strip is gone, whenever it
arrives; the script's own big-picture strip takes its place.

**The gallery (🖼).** The 🖼 button among a table's artwork controls (after
📊), or **🖼 Open gallery** in its 📊 summary, opens a window with every image
of the releases the table currently shows — the rows the filters leave, in
their order — grouped by release, each labelled with its format, country and
date, label and catalog number. The type chips at the top show only those
images (several at once: any of them); a release without one says so ("No
Medium image"), which answers "which releases miss a disc scan?" at a glance.
**Compare two** puts two releases side by side, one line per image type, with
"none" where one has no such image. A click on an image opens the viewer,
whose Shift+← → then step through the gallery's releases. A release whose
artwork is still loading shows "loading…" and fills in while the window is
open. The window can be moved and resized and remembers where it was; Escape
or a click outside closes it (not a click in the viewer).

**Settings** (⚙️ → 🖼️ CAA/EAA ILLUSTRATED DISCOGRAPHY): the layout, tile size
and tiles per line, the ▦ button, both cards (and how many tiles the release
card shows, and the preview size), marking filter matches in the cards, the
viewer from the column and from the icon, the viewer's image size (**1200**,
or the **original** file, which can be many MB), crossing into the next row,
keeping the zoom level, the slideshow interval, how a zoomed image moves (**follow** the mouse or **drag** it), the image facts, the background, the chip types with their
letters, and the gallery (on/off, its tile size, Compare two). None of these
makes a request of its own: everything is read from the artwork records the
column has already loaded.

</details>

---

## The Relationships column

An injected column showing each row's entity relationships as icons, fetched
from the MusicBrainz web service after the table appears.

**A large table starts collapsed and fetches nothing.** The threshold is 200
distinct entities by default; set it to `0` to never auto-collapse. Press **▶🔗**
in the column header to load it. This matters: the column is one request per
entity at roughly one per second, so a 2300-row discography is about forty
minutes of trickling requests that you probably did not want.

<details>
<summary>Load states, per-row loading, and retrying</summary>

Each cell shows where it is: `🔗︎` not loaded, `⋯` queued, `◌` loading, `–` no
relationships, `⚠︎` failed, and `⟳` on hover to reload. **Clicking one cell
loads that row alone**, even in a collapsed column — useful when you want one
answer rather than the whole page. The glyphs can be switched off, which also
switches off click-to-load.

**The header toggle carries a `done/total` badge** while anything is
outstanding.

**Whole-page fetching** is used where MusicBrainz allows it — up to 100 rows per
request on artist, label, release-group, recording and area listings — and falls
back to one request per row elsewhere.

**Older answers are re-checked in the background.** Answers are kept in this
browser (30 days by default). After the column has loaded from there, those
kept for more than 7 days are asked again, the oldest first, at most 100 per
page and one a second, without any loading glyph; a row whose relationships
changed is rewritten, and the progress card says how many were re-checked and
how many changed. Switch: *Re-check older kept relationships in the
background*.

**Two retry buttons, and they mean different things.** `🔗⟳` reloads
everything, for when you believe the data is stale. `⚠⟳ N` recovers only what
failed. There is one of each per table and one page-wide; a single-table page
shows only the page-wide `⚠⟳`, since it covers the same rows. The failed count is
computed from the captured rows, not from what is on screen, so a filter cannot
hide failures from it.

**Hovering an icon** shows what it is: the site (Discogs, Amazon,
SpringsteenLyrics, …), MusicBrainz's relationship type, and the full URL.
While a filter matches the cell, a box above it lists all the row's links
with the filter's marks and marks the icon you point at ("◂ this icon"). With
link previews on, the link's preview card shows under those boxes. This
covers a link to another site and also an icon for a MusicBrainz release
group (a "single from" icon), which gets the release group's card and
window like any release group link.

**Several links to the same site** (two Discogs pages, two amazon.de products,
…) are a ⚠️ WARNING: the cell turns light yellow with a ⚠️ at its right edge.
Hovering an icon of such a cell shows the warning first, naming every site
involved with its links, and marks the icon you point at. The cell's own
tooltip names them too, above the reload hint; the `⟳` still appears right
after the icons. Different hosts count as different sites, so amazon.de and
amazon.com, or music.apple.com and itunes.apple.com, never flag. Hosts listed
under *Sites allowed more than one link in Relationships* (⚙️, Findings) never
count.

**An automatic follow-up pass** retries failures once the first load drains,
after a 30-second pause, at most twice per page, and never at all when more than
25 entities failed — that many is an outage, and hammering it is not a retry.

**The 📊 dropdown offers a Load state section** — pending / has / none / error —
so you can filter to exactly the rows that failed.

</details>

---

## The Recording of column

On an artist's **Recordings** page, two columns follow **Name**. They are on
the other recording lists too, after that page's own recording column:

| Page                                                                                                    | After         |
|---------------------------------------------------------------------------------------------------------|---------------|
| An artist's, an instrument's Recordings; recording search results; a series or collection of recordings | **Name**      |
| An ISRC; an area's Recordings; a place's Performances; a work's recordings                              | **Title**     |
| Tagged recordings (yours or everyone's); your rated recordings; an artist credit's recordings           | **Recording** |

The two columns are:

- **Recording of** — the work each recording performs, as a link. Its
  attributes follow in light green italics, e.g.
  *Can't Help Falling in Love (cover/live)*. A medley lists one row per work.
- **Performance attributes** — the same attributes one per row (cover, live,
  partial, instrumental, medley, …), plus the performance date.

To save width, their headers read **Work** and **Perf.**. Hover a header to
see its full name. Everything else uses the full names: the 👁️ Visible menu,
the 📊 drop-down, exports, and the *Default Hidden Columns per Page Type*
table. To see the full names in the headers, turn off **Short column header
labels** in the settings (🎨 UI FEATURES).

This is what the "MusicBrainz: Batch-add 'performance of' relationships"
userscript writes under each title, as columns you can filter and sort. If
that script is installed, its own lines and its "Performance Attributes"
column are removed from the table. ShowAllEntityData only shows the data;
it never adds relationships.

**Nothing is loaded until you ask.** Each cell shows `🎼︎`: click it to load
that one row. **▶🎼** in the header loads every row, with a `done/total` badge
while it works and the [progress card](#the-progress-card) under it. When
every row is loaded it reads **▼🎼**. A cell shows `⋯` while queued, `◌` while
loading, `–` when the recording has no work, and `⚠︎` when the request
failed; click a `⚠︎` to try again.

**Few requests.** On an artist's Recordings page, loading every row first
asks for the artist's recordings 100 at a time, and that first answer also
says how big the catalogue is. If the catalogue is much larger than the
page, the rest is looked up one row at a time instead, whichever needs fewer
requests. A work page and a collection do the same with the work's or the
collection's recordings. Every other page looks up one row per request (about
one a second). Answers are kept in the browser for 30 days, so a reload costs
nothing, and a recording loaded on one page is already loaded on every other.

**Suggested works** (artist's Recordings page only — the other lists have no
single artist to take works from; the release tracklist suggests works too,
per track artist, see *Release tracklists*). For a recording without a work, the
column suggests the artist's work with the closest title, in orange and
marked *suggested:*.
"(alternate take)" and similar endings are ignored, and so are case,
spacing and typographic quotes. The artist's work list is loaded with the
column and kept for 30 days. If the batch-add userscript already holds that
list in your browser, it is reused instead (read only). You can set how
different a title may be, or turn suggestions off.

**The 📊 dropdown** has two sections for this column: **Load state** (not
loaded / has a work / work suggested / no work / failed) and **Suggested
work** (one entry per suggested title). The attributes appear in the
existing attribute entries.

Settings: ⚙️ Settings → 🎼 RECORDING OF COLUMN. The first checkbox turns the
columns off everywhere; one checkbox per page group (search, instrument,
series, collection, ISRC, area/place, work, tags, ratings, artist credit)
turns them off on those pages only.

---

## Track lengths

MusicBrainz renders track lengths rounded to the second. The **⏱** toggle in the
*Length* column header reveals the millisecond precision it already stores.

- On a release tracklist the values are already in the page — no network.
- On work, artist-relationship, place-performance and area-recording pages one
  lookup covers the page.
- Elsewhere the recordings are fetched in batches of 100.

The button reports what happened: `⏳` loading, yellow **retry** when something
transiently failed and is worth clicking again, yellow **partial** when some rows
arrived, and dimmed when MusicBrainz simply has no sub-second length on record.
Those last two are different facts and only one of them is worth a second click.
Answers are cached per recording in IndexedDB, so a recording seen on one page is
free on the next.

The *Length* header's tooltip says what the column shows right now. With ⏱ off,
it says the value is rounded to the second, so "4:50" can be anything from
4:49.500 to 4:50.499. With ⏱ on, it says the value is shown with milliseconds,
and that ⏱ switches back to whole seconds. On a release tracklist the
*Recording length* tooltip changes the same way.

A release tracklist also gets a **Recording length** column whenever some track's
recording length disagrees with its track length, and flags the disagreements
with ⚠️ or ❌ past a configurable threshold; the ⚠️ and ❌ lists
isolate them (see [Warnings and errors](#warnings-and-errors)). Its own 📊 dropdown offers the same "Length
info" sections as **Length** (see above), computed from its own values, and
both columns' dropdowns add **Track vs recording** to pick the ❌ or the ⚠️
tracks.

---

## Barcode highlighting

On a listing with a **Barcode** column, matching barcodes are colour-coded and
clicking one toggles the merge checkboxes for the whole group. The
**▶▌█**/**▼▌█** toggle in the *Barcode* column header turns
this off and on — same idiom as the ⏱ toggle above. `Ctrl+B` (configurable)
toggles it directly, from anywhere on the page.

Separately, every Barcode column is also checked against the GS1 spec
(UPC-A/EAN-13/EAN-8/GTIN-14) — see "Barcode validation" under
"Page-specific behaviour" below.

---

## Save and load

**💾 Save to Disk** writes the whole dataset as gzip-compressed JSON
(`.json.gz`, roughly 60–80% smaller than plain JSON). Filenames are built to be
recognisable:

```
MB-<pageType>[-<detail>-]<rowCount>-<timestamp>.json.gz
```

**📂 Load from Disk** reopens one, entirely offline. The dialog is three phases —
**Load Data** (`Alt+L`), then an optional **Filter Data** (`Alt+F`) pre-filter,
then **Render Data** (`Alt+R`) — so a large file can be cut down before it is
rendered. The pre-filter accepts the same plain / regexp / exclude modes as
every other filter, keeps its own history, and highlights what it matched.

`Escape` closes the dialog at any phase.

---

## Export

**💾 Export** writes the currently visible rows — after filtering, in the current
sort order, with hidden columns omitted — as CSV, JSON or Emacs Org-Mode.

Settings control what the headers and cells carry: whether unique-value counts
and sort glyphs appear in column headers, whether artwork and title collapse
glyphs are stripped, and whether multi-row collapse icons become bracketed
counts.

---

## Statistics

**📊 Statistics** (or `Ctrl+I`) opens a panel summarising the rendered table:
row and column counts, which columns are original, extracted or derived, how
many cells are multi-row, artwork coverage, and per-column distinct-value
counts.

---

## The browser cache

The script keeps what it loads in your browser so a reload costs nothing:
cover art and its lists, relationships, millisecond lengths, "Recording of"
answers, artist work lists and link previews. **💾 Browser cache** shows all of
it:

- how much space each part takes, as a chart and in numbers;
- how many entries each part holds;
- how old they are, and how many are past their keep time;
- every entry of a part, with a search box.

You can delete the expired entries of one part, clear one part, delete a single
entry, delete everything expired, delete everything older than 7, 30 or 90
days, or clear it all. Every delete asks first, inside the dialog, and
<kbd>Esc</kbd> cancels the question before it closes the dialog. Deleted
entries are loaded again when they are needed; the page you are on keeps what
it already loaded. Sizes are estimates. The site storage figure counts the
whole site, including MusicBrainz's own storage.

Drag the window by its title bar to move it, and drag its lower-right corner
to resize it. It opens where you left it, at that size, the next time.

Open it from the SAED menu (View → **💾 Browser cache**, once a table is
loaded), from ⚙️ Settings → 🗄️ ART ARCHIVE INDEXEDDB CACHE, from the 📊
Statistics panel, from the Tampermonkey menu, or with **💾 Cache overview** on
any [progress card](#the-progress-card).

### Taking the cache to another browser

**Export…** in the dialog's header writes the cache to a file
(`sa-cache-musicbrainz.org-<date>.jsonl.gz`), so another browser or computer
does not have to load it all again. Tick the parts you want. Cover art images
start unticked: they are most of the size, the file grows by about as much as
they take, and the other browser can fetch them again. Entries past their keep
time are left out. The pane says how many entries go in, about how big the file
will be and how long it takes; **Stop** ends it without saving anything.

**Import…** merges such a file into this browser's cache. Choose the file (or
drop it on the pane). The script reads it once and shows, part by part, what the
merge would do: entries missing here are added, entries newer in the file
replace the older ones here, and entries that are the same or newer here are
kept as they are. Expired entries and entries that fail the check are never
written; **why** lists the reasons. Nothing changes until you press **Merge…**
and confirm. **Stop** during the merge keeps what was already written and
leaves the rest as it was. Pages that are already open keep what they loaded;
reload them to use the new entries. The **Last import** tile shows when you last
imported, and from which file.

The cache belongs to one site, so an export from musicbrainz.org can only be
imported on musicbrainz.org. A part that was written by a script with a
different cache layout is skipped and says so; the other parts still merge.

---

## Script storage

Besides the browser cache, the script keeps its settings and what it
remembers between visits in Tampermonkey's own storage. Examples are the size
and place of its windows, column visibility, and the pinned filter list.
**🗄️ Script storage** shows every key it has stored there:

- what kind of key it is: a **setting** (marked *changed* when it differs from
  its default), saved **workspace** state (named by its group, e.g. *Panel
  geometry*), a **hand-off** of "Show single-table" to a new tab, an
  **orphaned** key that nothing reads any more, or **other**;
- its type, its size and its value.

The chips above the table show one kind at a time, and the search box finds a
key by its name or by its value. Click a key, or select it and press
<kbd>Enter</kbd>, to see its value as JSON. Then you can:

- edit the value and **Save** it. The value must be valid JSON, so a text
  value needs its quotes;
- **Reset to default** a setting;
- **Delete** the key;
- **Copy** the value.

**Delete leftovers** removes the orphaned keys and any hand-off older than an
hour. **Export JSON…** saves every key and its value in one file. Every
change asks first, inside the dialog, and <kbd>Esc</kbd> cancels the question
before it closes the dialog. A changed setting takes effect when you reload
the page.

The Discogs token and the setlist.fm API key are shown only as dots. They are
never copied or written to the export, and they can only be deleted.

Like the browser cache window, this window moves by its title bar and resizes
from its lower-right corner. Open it from the SAED menu (View → **🗄️ Script
storage**, right below 💾 Browser cache) or from the Tampermonkey menu.

## The activity log

**🧾 Activity log** shows what the script did on this page, one line per
step: what it loaded, what it drew, what failed and why. It is the same text
the browser's console shows, inside the page, so you can send it with a bug
report without opening the console. Open it from the SAED menu (Help →
**🧾 Activity log**, below ❓ Help) or from the Tampermonkey menu. When the
script has logged a warning or an error, the menu row shows how many (an amber
"2 ⚠", a red "1 ✖").

Each line has its time, its level (INFO, WARN, ERR, DBG), the console's icon
and channel (📥 fetch, 🎨 render, 🖥️ ui, …) and the message. Then:

- type in the filter box to keep only the lines with that text; the text is
  marked in each line. <kbd>Esc</kbd> empties the box;
- click a **Level** or **Channel** chip to see only those lines, and click it
  again to see all. The chips appear once there is a choice;
- tick **Record detail** to record every step in detail, for this page only.
  Leave it on while you reproduce a problem. To keep it on, turn on *Enable
  debug logging* in ⚙️ Settings → 🛠️ Generic;
- **⧉ Copy as Markdown** copies every line, ready to paste into a forum post
  or a GitHub issue. It starts with the script and library versions, the page
  type and the page's address (without its query string), and the time zone
  of the times;
- **Clear** empties the log. It asks first, inside the window.

The log keeps the last 20,000 lines of the page; the copy says how many
earlier lines were not kept. Nothing leaves the page unless you copy it, and
the log starts empty on the next page. The window moves by its title bar,
resizes from its lower-right corner, and **⛶** (or a double-click on the
title bar) makes it full screen. On a phone it is full screen. <kbd>Esc</kbd>
empties the filter first, then cancels a pending question, then closes the
window.

---

## Keyboard shortcuts

> **Direct `Ctrl`+letter shortcuts are OFF by default.** While they are off —
> the shipped default — every `Ctrl`+letter combination below is suppressed, and
> the **prefix key** is how you reach these actions. Turn them on with *Enable
> Direct Ctrl+Letter Shortcuts* in ⚙️ Settings → 🎹 KEYBOARD SHORTCUTS.
> `Ctrl+2`, `Ctrl+3`, `Ctrl+,`, `Ctrl+Shift+G` and `Ctrl+U` are never affected
> either way.

### The prefix key — always available

Press the prefix (default `Ctrl+M`), release it, then press a letter:

| Key     | Action                                         | Key | Action                                                  |
|---------|------------------------------------------------|-----|---------------------------------------------------------|
| `s`     | Save to Disk                                   | `g` | Focus global filter                                     |
| `l`     | Load from Disk                                 | `c` | Focus next column filter                                |
| `e`     | Export menu                                    | `o` | Toggle multi-row collapse — or **Stop**, during a fetch |
| `d`     | Density menu                                   | `q` | Unique-values dropdown                                  |
| `v`     | Visible menu                                   | `a` | Toggle cover art for this table                         |
| `r`     | Resize columns                                 | `k` | Keyboard shortcuts reference                            |
| `i`     | Statistics panel                               | `h` | This help, in the page                                  |
| `b`     | Barcode highlighting                           | `,` | Settings                                                |
| `1`–`9` | Action button by index (the `🧮N` superscript) | `p` | The original page, and back                             |

`o`, `q` and `a` act on the column filter that was last focused, so they still
work after the prefix key has taken focus away.

Press `Escape` instead of a letter to cancel; the overlay closes at once and a
focused filter keeps its text. Prefix mode also ends by itself after 5 seconds.

### Direct shortcuts

| Keys                       | Action                                                          |
|----------------------------|-----------------------------------------------------------------|
| `?` or `/`                 | Keyboard shortcuts reference (not while typing in a field)      |
| `Ctrl+U`                   | Unicode character picker (when a text input is focused)         |
| `Ctrl+Shift+G`             | Clear all filters                                               |
| `Shift+Esc`                | Clear all column filters only                                   |
| `Ctrl+2` / `Ctrl+3`        | Toggle all h2 / all h3 headings                                 |
| `Ctrl+,`                   | Settings                                                        |
| `Escape`                   | Clear the focused filter, then remove focus; close open menus   |
| `Ctrl+S` `Ctrl+L` `Ctrl+E` | Save · Load · Export — each opens the ☰ SAED menu first         |
| `Ctrl+D` `Ctrl+I`          | Density · Statistics — each opens the ☰ SAED menu first         |
| `Ctrl+B`                   | Toggle barcode highlighting directly (no menu)                  |
| `Ctrl+R` `Ctrl+V`          | Resize columns · Visible columns                                |
| `Ctrl+K` `Ctrl+G` `Ctrl+C` | Shortcuts reference · Focus global filter · Focus column filter |

<details>
<summary>Shortcuts that act on the focused column filter, and menu navigation</summary>

**With a column filter focused:**

| Keys                | Action                                               |
|---------------------|------------------------------------------------------|
| `Ctrl+↑` / `Ctrl+↓` | Sort this column ascending / descending              |
| `Ctrl+#`            | Restore the original row order                       |
| `Ctrl+O`            | Collapse or expand this column's multi-row cells     |
| `Ctrl+Q`            | Open this column's unique-values dropdown            |
| `Ctrl+A`            | Toggle cover art for the enclosing table             |
| `Ctrl+R` / `Ctrl+V` | Resize / visible columns for the enclosing sub-table |

`Ctrl+↑`, `Ctrl+↓` and `Ctrl+#` carry no letter and always work. The rest follow
the direct-shortcuts setting; prefix-mode `o`, `q` and `a` are the alternatives.

**Inside an open menu:**

| Menu        | Keys                                                                                                     |
|-------------|----------------------------------------------------------------------------------------------------------|
| Visible     | ↑/↓ or Tab navigate · Space toggles · `Alt+S` all · `Alt+D` none · `Alt+C` apply · Enter or Escape close |
| Density     | ↑/↓ preview · Enter apply · Escape close                                                                 |
| Export      | ↑/↓ choose format · Enter export · Escape close                                                          |
| Load dialog | `Alt+L` load · `Alt+F` filter · `Alt+R` render · Escape close                                            |

**Every shortcut on this page is configurable**, including the prefix key itself
— it can be any combination such as `Ctrl+.`, `Alt+X` or `Ctrl+Shift+,`.

**Event Horizon's keys.** With majkinetor's *Event Horizon* installed (on its
own or in *String Theory*), its keys would also work on MusicBrainz's own
page, even with Event Horizon switched off, and one stray key would leave the
page and a rendered table with it.

- **While a table of ours shows**, with *String Theory* 2026.11.20.165956 or
  newer, or a standalone *Event Horizon* 2026.11.22.184100 or newer, the page
  asks Event Horizon to leave all its keys alone except its
  on/off switch: its single letters, `U` (your profile), its player's keys,
  and `Ctrl+P`, which prints again. If you rebound the on/off switch in Event
  Horizon, the new key works here too.
- **Before you press a button**, or with an older Event Horizon or String
  Theory, its single keys `H` (editing history), `E`, `R`, `O`, `C`, `T`,
  `D`, `A`, `S`, `P`, `U`, `.` and `,` are ignored. Its player's keys work
  there, and keys you rebound in Event Horizon are not known.

`V`, which switches Event Horizon on or off, keeps working, and so does every
key inside Event Horizon's own view and anything you type into a field. To
give the keys back to Event Horizon, turn off *Keep Event Horizon's keys off
MusicBrainz's page* in ⚙️ Settings → 🎹 KEYBOARD SHORTCUTS.

After a table is rendered, the script asks nothing when you click in Event
Horizon's view, because Event Horizon opens many pages in place and the
table stays. When the page is really left from there, a page Event Horizon
loads or `V` after you moved around in it (which reloads), the browser
asks with its own *Leave site?* prompt.

`Ctrl+L` (*Load from disk*, when direct Ctrl+letter shortcuts are on) is this
script's alone on MusicBrainz's page; Event Horizon used to go forward in
the browser history on the same key. With direct shortcuts off (the
default), and inside Event Horizon's view, `Ctrl+L` stays Event Horizon's.

`Ctrl+K` (*Keyboard shortcuts reference*, when direct Ctrl+letter shortcuts
are on) belongs to *String Theory* when it is installed: its command palette
takes the key before this script sees it. Use the prefix key and `k`, or `?`,
or give one side another key: this script's in ⚙️ Settings → 🎹 KEYBOARD
SHORTCUTS, String Theory's in its own settings under *Command palette* →
*Hotkey*.

`?` and `/` open the reference only while you are not typing: not in a text
box, a text area, a drop-down (such as the type next to MusicBrainz's search
box) or editable text.

**From Event Horizon's view.** On a page this script supports, Event
Horizon's **More (⋯)** menu in the page header has *Open in
ShowAllEntityData* (what `V` does) and one *SAED: …* item per button of that
page, for example *SAED: Show all Tracks for Release*, each with this
script's small table icon, so it also reads when you move it from ⋯ into
Event Horizon's main row. Such an item switches
to MusicBrainz's page and presses that button. It works after you moved to
another page inside Event Horizon's view too: Event Horizon first reloads
into MusicBrainz's page of the page it shows. As with `V`, Event Horizon then
stays off for the next pages until you switch it on again. Needs a String
Theory with this menu (majkinetor's #938).

**Corner launchers.** With *String Theory* installed, its launchers and its
dock sit in the bottom right corner of the page. While a table of this script
is shown on MusicBrainz's page they are hidden, so they do not cover the
table; in Event Horizon's view they stay. ☰ SAED → **View** → *Show corner
launchers* brings them back for the page, *Hide corner launchers* hides them
again. Setting: *Hide String Theory's corner launchers while a table is
shown* in ⚙️ Settings → 🎨 UI FEATURES. Needs a String Theory that knows the
shared mark (majkinetor's #938); an older one keeps its launchers.

**Event Horizon's player.** A track you started in Event Horizon's player
keeps playing when you switch Event Horizon off with `V`, and its controls go
with Event Horizon's view, so nothing is left to stop it; the next track can
even show its source's own frame (an Apple Music login card). While a table of
this script is shown on MusicBrainz's page, the player is stopped and hidden:
Event Horizon is asked to close it, which also clears its current playlist,
and any sound it starts there again is removed. Before you press a button, in
Event Horizon's own view, and in a tab that only shows the controls of a
player playing in another window or tab, nothing changes, and nothing starts
again afterwards. Setting: *Stop Event Horizon's player while a table is
shown* in ⚙️ Settings → 🎨 UI FEATURES.

**String Theory's idle mode.** After five minutes without a key or a pointer
move, *String Theory* switches the page to a random theme and Event Horizon
draws an animated effect over it, our table included. The table stays
readable, and the first key or pointer move ends it. While an effect
animates, drawing a large table takes a little longer (about 0.4 s more for
2,000 rows). To keep it away from your tables, open String Theory's settings
and, on the *General* tab under *Idle*, set it to *Off* or give *After
(minutes)* a longer time.

**One request budget.** MusicBrainz allows about one Web Service request a
second per computer, for all scripts together. majkinetor's scripts share
one schedule for it across all your MusicBrainz tabs, and when MusicBrainz
refuses one of them (HTTP 503 or 429) they all pause. This script's own Web
Service requests (the Relationships column, link previews, entity pictures,
millisecond lengths, release events, the Recording of columns, the
release-group ▶ expand) take their place in the same schedule and pause with
them, so they no longer crowd those scripts out. That never makes this
script faster, since its own pace of one request per 1.1 s still applies.
When MusicBrainz is busy it sometimes refuses only searches (and says so):
then only searches wait, this script's millisecond lengths of a recording
list included, while every other request goes on.
While the others are busy or MusicBrainz asked everyone to wait, the
Relationships column's [progress card](#the-progress-card) says so in its
last requests. With String Theory installed, its *Network log* (Ctrl+Alt+N)
lists this script's requests too, under *ShowAllEntityData*: each Web
Service request with its reason, its wait and MusicBrainz's answer, and the
pages a list or a card loads, marked as not paced. With String Theory
2026.11.25.174628 or newer, these rows carry this script's own icon (the
small table of its entries in Event Horizon's ⋯ menu). Only on musicbrainz.org.
To pace this script on its own again, turn off *Share MusicBrainz's request budget with other userscripts*
in ⚙️ Settings → 🎨 UI FEATURES. Without any of majkinetor's scripts
installed, it matters only when several MusicBrainz tabs fetch at once:
they now share the one budget instead of each pacing on its own.

</details>

---

## Settings

**⚙️** (or `Ctrl+,`) opens the Settings Manager. A 🔍 field at the top filters
the whole list as you type, highlighting matches in labels and descriptions, and
a *changed only* toggle narrows it to what you have altered.

Settings are saved to your browser's userscript storage. Only values you have
actually changed are stored, so a default improved in a later version reaches
you automatically.

<details>
<summary>The setting groups</summary>

| Group                                           | What is in it                                                                                                                                                                                                                                                         |
|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 🛠️ Generic                                       | Debug logging; overflow tables in a new tab; artwork diagnostics                                                                                                                                                                                                      |
| 🔬 Experimental                                 | Collapsible sidebar                                                                                                                                                                                                                                                   |
| 🏷️ Page header and body                          | Relocating h1 alias blocks, legal names and trailing h2 sections                                                                                                                                                                                                      |
| 💬 Tooltips                                     | "Liner notes" hover cards on/off and their delay; tooltip colours                                                                                                                                                                                                     |
| 🔢 Numeric alignment                            | Digit and colon alignment on numeric and duration columns                                                                                                                                                                                                             |
| 🧮 Optional column removal                      | Drop the Tagger, Rating and checkbox columns                                                                                                                                                                                                                          |
| 🎹 Keyboard shortcuts                           | The prefix key, the direct-shortcuts master switch, and 20+ individual bindings                                                                                                                                                                                       |
| 🎨 Table filter configuration                   | Every filter colour and border state, the focus prefix and focus backgrounds                                                                                                                                                                                          |
| #₁ Unique column values drop down configuration | Badge colours, quick-filter highlight colours, flag icons, visible row count                                                                                                                                                                                          |
| Σ Threshold settings                            | Auto-expand rows, max page warning, sort progress indicator                                                                                                                                                                                                           |
| 📝 Annotation columns                           | Collapsible prose columns, clamp height, max width, nested heading colours                                                                                                                                                                                            |
| 📖 Annotation section                           | Auto-expand the native annotation section                                                                                                                                                                                                                             |
| 🔀 Annotation history                           | Open *Compare versions* in a new tab                                                                                                                                                                                                                                  |
| 🎨 Edits page                                   | Per-category edit colours, collapse defaults, diff colours, zebra striping                                                                                                                                                                                            |
| ⚡ Performance                                  | Debounce, sort chunk size, render and warning thresholds, history limit                                                                                                                                                                                               |
| 🎨 UI features                                  | Column visibility, density control, sticky headers, default hidden columns per page type                                                                                                                                                                              |
| 📌 Table stickiness                             | Sticky column and header configuration; sticky filter bars (the h2/h3 bars stay at the top while scrolling down); sticky page headers (the MB header, tabs and h2/h3 bars stay put while a wide table scrolls sideways)                                               |
| 🖌️ Element UI styles                             | SAED button size and colours, the name of the ☰ menu, filter input styles, header cell colours                                                                                                                                                                        |
| 🔗 Relationships column                         | Enable, auto-collapse threshold, cell load-state glyphs, whole-page fetching                                                                                                                                                                                          |
| ↔️ Column resize                                 | Enable resizing; auto-resize on load                                                                                                                                                                                                                                  |
| 📤 Export                                       | What headers and cells carry in an export                                                                                                                                                                                                                             |
| 📊 Statistics panel                             | Enable; maximum width and height                                                                                                                                                                                                                                      |
| 💾 Load and save                                | Edit the pinned filter list                                                                                                                                                                                                                                           |
| 🔍 Expand release and release groups            | Inline ▶/▼ expanders                                                                                                                                                                                                                                                  |
| ▶️ Expand truncated cells                        | Whether a clipped cell offers an expander, and how it looks                                                                                                                                                                                                           |
| 📑 Show single-table                            | The client-side sub-table snapshot button and its colours                                                                                                                                                                                                             |
| ⚠️ Findings                                      | The ⚠️ / ❌ parts of the SAED button on or off                                                                                                                                                                                                                                                                                                                                                                                           |
| 💿 Release tracklist                            | Every tracklist column family, credit colours, live-date flagging, the ARs column                                                                                                                                                                                     |
| 🔖 Barcode highlight                            | Identical-barcode highlighting                                                                                                                                                                                                                                        |
| 🔖 Barcode validation                           | GS1 format/check-digit validation, the 📊 Validity/Format/Same As sections                                                                                                                                                                                            |
| 🎨 Artist role colours                          | Main and guest performer label colours                                                                                                                                                                                                                                |
| 🖼️ CAA/EAA illustrated discography               | The whole artwork feature: icons, strips, inline thumbnails, sizes, concurrency                                                                                                                                                                                       |
| 🗄️ Art archive IndexedDB                         | The image cache: TTL, entry count, store sizes                                                                                                                                                                                                                        |
| 🎵 Picard tagger                                | The ♪ column, its collapse default, host and port range                                                                                                                                                                                                               |
| ⏱️ Track length precision                        | Millisecond lengths, the `.000` suffix, the IndexedDB cache and its TTL                                                                                                                                                                                               |
| 📅 Release events column                        | Enable the asynchronous release-events column                                                                                                                                                                                                                         |
| ⏱️ Resource timing                               | Cache-hint indicators and where they appear                                                                                                                                                                                                                           |
| 🔤 Unicode picker                               | Enable, shortcut key, and the glyph table                                                                                                                                                                                                                             |
| 🎸 springsteenlyrics.com                        | Switch on the springsteenlyrics.com collection and bootleg lists (on by default); see [Page-specific behaviour](#page-specific-behaviour)                                                                                                                             |
| 🔤 Titles on the other sites                    | Titles in MusicBrainz style and with typographic punctuation on the Springsteen sites (both on by default); see [Page-specific behaviour](#page-specific-behaviour)                                                                                                    |
| 🌴 jungleland.it                                | Switch on the jungleland.it bootleg artwork list (on by default); see [Page-specific behaviour](#page-specific-behaviour)                                                                                                                                             |
| 💿 brucespringsteen.it                          | Switch on the brucespringsteen.it record database (on by default); see [Page-specific behaviour](#page-specific-behaviour)                                                                                                                                            |
| 📚 Brucebase                                    | Switch on the Brucebase song list, Relations and Recent changes and, separately, its year pages (all on by default); see [Page-specific behaviour](#page-specific-behaviour)                                                                                          |
| 💿 Discogs                                      | Switch on discogs.com's master, release, artist, label, submissions, user and ratings pages (on by default), and the MusicBrainz column with murdos' importer userscript (on; its automatic lookups on); see [Page-specific behaviour](#page-specific-behaviour)                                                                                                          |
| 🔎 Link previews on MusicBrainz                 | The master switch of every link preview and the one for the page before a button is pressed; the cards of the links on MusicBrainz pages (on by default; on a phone or tablet off unless you tick the *… on touch devices* boxes), how long their answers are kept, the release group window's size; see [Page-specific behaviour](#page-specific-behaviour)     |
| 🔎 Every preview                                | Show the MusicBrainz link previews and the Springsteen sites' detail-page previews on a plain hover (on by default), or only while Ctrl is held                                                                                                                       |

</details>

<details>
<summary>Saving, resetting, and moving your configuration between browsers</summary>

**The dialog header** reports how many settings exist, how many you have
changed, and the storage backend in use.

**RESET** restores every setting to its default, after a confirmation. **SAVE**
writes your changes; closing with unsaved changes — by Escape, by the close
link, or by clicking outside — asks first.

**💾 / 📂 in the settings dialog** export and import a configuration file. It
carries your settings *and* your workspace: the pinned filter list, per-page-type
and per-sub-table column visibility, filter history, panel geometry, the 📊
dropdown's collapsed sections and per-column sizes, and the dialog's own layout.

It deliberately does **not** carry install state — which version's migrations
have run — so importing someone else's file cannot disable your own upgrade
path. Importing reloads the page.

**Tables that ship built-in rows** — the Unicode glyph table, the relationship
maps, the default-hidden-columns table — receive rows added in later versions
without resurrecting rows you deleted. The file records which built-in rows you
have been offered, which is what makes the difference detectable; drop that and
an import brings your deletions back.

</details>

---

## Supported pages

<details>
<summary>The full list</summary>

- **Artist** — release groups, releases, recordings, works, events, aliases,
  relationships (including filtered relationship-type pages)
- **Release group, release, recording, work, label, series, place, area,
  instrument, event** — all supported sub-tabs, including release groups with
  MusicBrainz's own h3-grouped sub-tables
- **Release tracklists** (`/release/<mbid>`, and `/release/<mbid>/disc/<n>`) —
  the whole tracklist across every medium, consolidated
- **Event pages** (`/event/<mbid>`) — the event's relationships and setlist as
  tables, and its Event Art Archive images
- **Relationships as tables** on place, area, instrument, genre and URL pages, and as a
  second button on series, work, release group, recording and release pages
  and the artist and label Relationships tab
- **Collections** — your own, subscribed ones, and their entity sub-tabs; an
  entity's *Found in N user collections* page, and the *Subscribers* page of an
  artist, label, series or collection
- **Editor profiles** (`/user/<name>`) — the profile's information and
  statistics as tables
- **Tags** — entity tag pages, user tag pages, and the most-popular-tags page
- **Search results** — every entity type
- **Reports** — the `/reports` index and all 117 reports across 14 categories
- **Edit listings** — edit search, per-entity edits and open edits, subscribed
  edits, notes received, and every list of an editor's profile Statistics: their
  edits, open, accepted, auto-edits, applied, rejected, failed and cancelled
  edits, and the edits they voted on
- **Annotation history** (`/<entity>/<mbid>/annotations`) across ten entity types,
  and **one version of an annotation** (`/<entity>/<mbid>/annotation/<n>`, or the
  current one) compared with the current version
- **Auto-editor elections**, **genre**, **instrument** and **edit-type** lists,
  **top CD stubs**, **ISRC**, **ISWC** and **privileged account** pages
- **Account pages** (`/account/applications`)
- Also works on the **musicbrainz.eu** mirror
- **Not MusicBrainz:** the **springsteenlyrics.com** collection (every
  category and the entry page), bootleg lists, CD and vinyl bootleg list
  and lyrics index, the **jungleland.it**
  bootleg artwork list, the **brucespringsteen.it** record database and
  the **Brucebase** song list, year pages, Relations and Recent changes, and
  **discogs.com**'s master, release, artist, label, submissions, user, ratings, collection, wantlist, contributions, user submissions, history (release, master, artist, label), images (release, master, artist, label), release Marketplace, seller shop, listing and search pages, and
  the **Internet Archive**'s (archive.org) search pages, and **setlist.fm**'s
  lists of a venue's or an artist's setlists and its searches for an artist's
  setlists — each site with its
  own switch, on by default, see [Page-specific behaviour](#page-specific-behaviour)

</details>

---

## Page-specific behaviour

<details>
<summary>Release tracklists</summary>

A release page gains **Tracks for Release**, which consolidates every
medium into one table and unpacks each track's relationships into columns:
*Recording of work*, *Recorded at* event and place, *Recorded in area*, *Mixed
at*, *Performer*, the engineer / producer / mixer credit family, phonographic
copyright, *Instruments* and *Vocals*. *Recording of work* lists every work
the recording links, one line each; the songs a medley work is made of show in
its own *Work medley of* column.

**Anything else is discovered automatically.** A relationship type with no
dedicated column gets one named after its own phrase, so a new MusicBrainz
relationship type needs no change here. Two different phrases never merge.

The recorded **work's own** relationships get their own columns too — *Work
lyricist*, *Work composer*, *Work publisher* — kept separate from the
recording's, because they are relationships of a different entity.

Also available: **AcoustIDs** and **ISRCs** columns (both off by default), a
raw **ARs** column, and a flag on live-recording credit dates that disagree with
the recording date (Recording engineer, Performer, Vocals, Instruments, Recorded
at event, Recorded at place).

**Instrument icons.** With the userscript *MusicBrainz: Instrument Icons
Everywhere* (by Lotheric) installed, the small instrument pictures it puts in
front of instrument names (or after them, if you set that script to) are
kept everywhere the consolidated table shows
those names: the *Instruments* column, instruments credited inside other
credit columns, the *Name* column of the instrument list, and instrument search
results. A picture that loads after the table is built still arrives and stays
through sorting and filtering. In the 📊 dropdown, an entry shows the picture
of its instrument, and an *Instrument info - Icon* section counts the rows
with and without one. An instrument without a picture can be one the script
has no picture for, or one it has not loaded yet.

**ISRC Scout.** With the userscript *ISRC Scout* (by majkinetor) installed,
its **ISRC** and **Links** columns are part of the consolidated table. They
appear a moment after the page loads, because the script loads the release
first, so press **Tracks** once they are there. Pressed earlier, the
table has no ISRC Scout columns with an ISRC Scout from majkinetor's #938 on
(it leaves this script's tables alone); an older one adds them afterwards
as plain columns that cannot be sorted or filtered. **ISRC** lists one code per line, collapses like the other
multi-row columns, and works like the **ISRCs** column (format, ⚠️ on an
invalid code, the 📊 ISRC sections). **Links** keeps its icons, and you
filter it by platform name: type `Spotify`, or tick a platform in the 📊
section *Links info - Platform*; the matching icons are outlined. Hovering an
icon shows its platform, "(ended)" and the number of links, then the link
addresses. With an ISRC Scout older than majkinetor's #938, its own buttons,
or a change to its settings, can replace both columns with its plain ones
again; reload the page and press **Tracks** once the columns are back.

**Cover art without leaving the page.** After **Tracks for Release**, a
**Cover art (N)** section opens above the tracklist with every Cover Art
Archive image of the release: its types, its comment, ★ on the archive's main
front image (which is not necessarily every image typed Front), and ⏳ on an
image still pending approval. Click its heading to collapse it like any other
section. Hover a thumbnail for its card:
types, comment, a larger preview, "6 of 16 · Liner 1 of 4", and the edit that
added it. The chips above the sheet (**All 16**, **Front 1**, **Liner 4**, …)
show only the images carrying that type — an image with two types counts for
both — and **Grid / By type** groups the sheet under each image's first type.
The chips combine: click **Front** and then **Back** to see the images
carrying either type (an image with both shows once). Click a pressed chip
again to drop its type; **All**, or dropping the last one, shows every image.
**Spreads** lays the sheet out like the package itself: two images of the same
type whose comments differ only in a final "left" / "right" ("opened gatefold
cover, inside left" + "… inside right") are shown side by side as one opened
spread, the Liner and Booklet pages are turned two at a time with **◀ ▶**, and
everything else follows as single pages. The pairing goes by the comments, so
it only pairs when that is unambiguous — no image is ever hidden. **Table**
lists the images one per row (#, the picture, type, comment, ★ / ⏳, file
name); click a heading to sort by it, again to reverse. The layout is
remembered, and travels with a config export.

Under the chips, **Filter pictures…** narrows the sheet as you type, by type,
comment or file name ("liner", "sealed", "6752"), in every layout, says
"4 of 16 shown", and marks what it found wherever it shows (in **Table** also
in the file names). The **Tiles** slider makes the thumbnails bigger or
smaller; the size is remembered for every picture section, and **↺** beside
it takes it back to the original size. Where a page lists something
without pictures (a springsteenlyrics copy without scans), **Show missing**
turns its dashed box on and off. The same section, with the same tools, shows
the pictures on other sites' detail pages.

**When the archive is slow or down.** A picture that does not load shows as a
dashed box with **⟳** instead of the browser's broken image: click a tile's
**⟳** to ask for it again (the tile itself still opens the viewer), or
**⟳ Reload N failed** under the chips for all of them. A failed thumbnail in a
medium's heading, or the cover copy beside the page heading, asks again when
you click it, and opens the viewer as before. In the viewer, **⟳ Try again**
asks again for a large image that did not come. A hover card that shows ⟳
boxes says so: rest on the link once more to try again. This works the same
on the other sites' pages.

**The viewer.** Click a thumbnail to open it full screen; it steps through the
thumbnails currently shown, in their order, so a chip, the filter or **By type**
applies — in **Table**, the rows in their sorted order (in **Spreads**, every
Liner page is included, also those the pager hides).
Clicking the **Cover art (N)** tab itself opens the viewer on a grid of every
image instead of leaving the page — Ctrl-click (or middle-click) the tab, or a
thumbnail, to open the archive page or the image in a new tab as before. The
thumbnail shows at once and the 1200 px image replaces it when it arrives; the
panel on the right lists the types, comment, position, main front/back,
approval, the edit that added it and links to every size, and what is on screen (which rendition, its pixel size, and its file size when known without a request). Keys: **← →** step
(wrapping at the ends; opened from a CAA/EAA column they continue into the
next row, and **Shift+← →** change rows), **Home / End**, **↑ ↓** or the mouse
wheel zoom in and out (toward the pointer), **0** fits, **Z** or a click
toggles 2× (the image follows the mouse: move toward a side to bring that edge into view; with the *drag* setting, drag it with the mouse button held instead), **1** actual pixels (the bar shows the zoom as screen pixels per image pixel), **R** / **Shift+R** turn a quarter turn (view only; the next image starts upright), **H** / **V** mirror left-right / upside-down, as seen — for a matrix area scanned through the disc, whose numbers read backwards (also the Flip button; view only; the next image starts unflipped), **B** background (dark, light, checkerboard), **F** the browser's fullscreen, **D** download the original (named like Art Station's: position, types, comment), **P** starts or stops a slideshow,
**G** grid, **I** info panel, **O** original in a new tab, **Esc** closes (from
a grid opened with G: back to the image; in fullscreen, the first Esc leaves fullscreen).
**A** opens **Adjust**: brightness, contrast, grayscale and invert, to read a
dark scan or a faded insert (view only: Download keeps the file; the next
picture starts neutral; a focused slider takes the arrow keys). **C**
**Compares** two pictures side by side, the next one on the right: **← →** or
a click in the filmstrip change the right one, and C or Esc go back (a page of
a pair in **Spreads** opens both pages this way, and Esc then closes the
viewer). **L** turns on the **loupe**, a round lens 2.5× larger under the
pointer, also on a zoomed or turned picture. **Y** copies the picture's
address, **Shift+Y** a line for an edit note (its types, comment and
address). **?** shows every key; Esc closes that list first. The zoom level is kept from image to
image and remembered for next time; the large image is the 1200 px one, or the
original file (both settings). On a touch
screen, tap to open and swipe sideways to step (in Compare, the right picture); pinch with two fingers to zoom, and drag a zoomed image with one; with the loupe on, one finger moves the lens; the buttons on the bar do what the keys do. While the viewer is open the
page's own shortcuts are paused. It costs one request per render
— none when the record is already cached from a CAA column, none when the tab
says "Cover art (0)" — and the global filter never hides it. "No images" and
"could not be reached" are told apart; the second offers **⟳ Retry**. Setting:
*Show a "Cover art" section above the tracklist* (on by default).

**Disc labels in the medium headings.** The archive's **Medium** images (disc
and record labels) appear as small thumbnails in the heading of the medium they
show — click one for the viewer, which then steps through that medium's own
images. The archive does not say which medium an image shows, so one is placed
only when that is certain: the release has a single medium; its comment names
the medium ("disc 2", "CD 2", "LP 2", or "side C" on vinyl and cassettes, two
sides per medium); or no Medium image has a comment and there are exactly as
many of them as media, which are then taken in archive order. Everything else
is collected in one note on the first medium — e.g. *4 Medium images, 3 media,
no comments: not assigned* — that opens them in the viewer. It makes no request
of its own. Setting: *Show Medium images in each medium heading* (on by default;
needs the Cover art section).

**Live recordings from more than one event.** Each track is matched to an
event: its **Recorded at event**, else the event its recording comment names
(`live, 1996‐04‐19: Saal 1, ICC Berlin, Berlin, Germany`), else its **Recording
date**. A medium whose tracks come from two or more events gets a **🎪 N
events** badge in its heading, after the ⏳ pending-edits badge; its tooltip
lists each event with its number of tracks. The **Disambiguation** column's 📊
dropdown then has an **Event info - Events on this medium** section, one entry
per event, to filter to its tracks. Both count every track, also those a
filter hides.

**The release group and the main event.** On a release page the
`(see all versions of this release, 5 available)` link names its release
group: `(5 versions available in 1996‐04‐19: ICC Berlin, Saal 1, Berlin,
Germany)`. The name is in the page already, so this costs nothing. Hovering
it shows a card of the release group beside the link: its cover, type and
artist, and its first releases with this one marked ▸, loaded with one request
on the first hover (a failed load is tried again on the next hover). **Esc**
closes the card. **Space** pins it into a window you can move and resize:

- **Extracted** lists *every* release of the group, read 100 at a time, in a
  table you can sort by clicking a column header (again to reverse it, a
  third time for the window's own order: this release first, then by date).
  Each title opens its release in a new tab; a cover shows where the Cover Art
  Archive has one. Beside it: the group's type, first release date, artist,
  rating, genres, external links and annotation.
- **Live page** shows the release group's own page, without the site's header
  and footer.
- **⟳** reads everything again from MusicBrainz; **↗** opens the release group
  in a new tab.

What was loaded is kept for a day (⚙️ Settings → 🔎 LINK PREVIEWS ON
MUSICBRAINZ → *Keep MusicBrainz answers for (hours)*), so the card of a group
you have seen comes back at once (its foot says *saved today*). A group with
very many releases shows the first 500; *Release group window: at most this
many releases*, in the same section, changes that. These requests and the
Relationships column's share one limit of one request a second. Switch the link
and its card off in ⚙️ Settings → 💿 RELEASE TRACKLIST. On a touch screen, a
tap on the link opens the window.

When the release group title is a live title, it names the release's **main
event**, by its date. If the tracks come from two or more dates, the **#**
cell of every track from another event gets that event's own tint and a small
chip, **E1**, **E2**, … numbered by date, so the events can be told apart with
or without colour. Hovering the 🎪 badge shows the legend. Main-event tracks
whose Disambiguation, **Recorded at event** or **Recorded at place** name the
event or venue differently from the release group title get a ⚠️ warning,
with both names in the tooltip (the venue is the first part of the title's
location). When tracks carry live event data but the release group title is
not a live title, a ⚠️ after the link explains why and suggests a title from
the event with the most tracks; there is then no main event and no tint.

**The release group of each track's event.** Resting the pointer on a live
track's **#** cell shows a release group card, and for an event other than
the main one that starts its search. If you would rather move down the column
without cards or searches, switch off *Show the "#" release group card on a
plain hover (without Ctrl)* in ⚙️ Settings → 💿 RELEASE TRACKLIST: the card
then shows only with **Ctrl** held, or when you press **Ctrl** while the
pointer is on the cell. For the main event it is the release's own
release group. For any other event, a search looks for a release group named
exactly like the event: the Disambiguation without `live, ` and without a
trailing `; …`. It runs once per event, only when you ask for the card. A found group
gets the same card as the header link. Otherwise the card says so and lists
the closest titles the search returned. **Space** pins the card into the same
window as the header link's, where **←** and **→** step from one **#** cell to
the next, across the media; for an event without a release group of its own,
the window links the closest titles and the search instead. On a touch screen,
a tap on a **#** cell opens the window. Alt+click the **#** cell to open the
release group, or the search, on musicbrainz.org. In ⚙️ Settings → 💿 RELEASE
TRACKLIST you can switch the card off, search the words instead of the exact
phrase (like the website's search, with many more hits), drop the
restriction to the release's artist, and set how many closest titles to show.

**The event itself, above that card.** When the track's **Recorded at event**
cell links an event, a second card sits right above the release group card:
the event's name, type, date, place, tour, line-up and the start of its
setlist, as the event link's own preview shows them. Each card opens with
its kind ("Event", "Release group"), so you can tell the two apart. The first
hover on a track of an event asks MusicBrainz once, after the release group
search; the answer is kept like the other previews. A track whose event is
only named in its comment shows no event card. Switch it off with *Show the
track's event above the "#" release group card* in ⚙️ Settings → 💿 RELEASE
TRACKLIST.

**Event and place against the comment.** A **Recorded at event** cell is
marked ❌ when none of its events is named like the recording comment without
its event type: the comment `live, 1996‐04‐19: Saal 1, ICC Berlin, …` needs
the event `1996‐04‐19: Saal 1, ICC Berlin, …`. A **Recorded at place** cell is
marked ❌ when a place is not named like the venue, the first part of the
comment's location: here `Saal 1`, so the places `Internationales Congress
Centrum Berlin` and `Festhalle Frankfurt` (for `Festhalle, Frankfurt, …`) are
flagged. The tooltip shows both names. Both appear in the ❌ errors list; the
tint can be switched off in ⚙️ Settings → ⚠️ Findings.

**Video on a medium that cannot carry video.** When a recording marked as a
video sits on a CD, a vinyl record, a cassette, an SACD or any other format
that cannot hold video, its **Video** cell is tinted light red with a ❌ — the
same look as a far-over length mismatch — and its tooltip names the medium and
its format. Either the recording's video flag or the medium's format is wrong.
Formats that can hold video, or video files, are never flagged: DVD, Blu-ray,
VHS, LaserDisc, Video CD, but also Digital Media, Data CD, Enhanced CD and Mixed
Mode CD (whose data part is where bonus music videos live), USB sticks, SD
cards and download cards. Neither is a medium whose format is "Other" or
missing. The Video column's 📊 dropdown counts both sides under **Video info -
Medium format**. Switch the marking off in ⚙️ Settings → 💿 RELEASE TRACKLIST.

**A link to one track.** MusicBrainz links a single track as
`/release/<mbid>/disc/<n>#<track>` and highlights that track's row in pale
yellow. The consolidated tracklist keeps that highlight — through filtering and
sorting too — and scrolls the track into view once. A cell that carries a
warning (a length mismatch, a video on the wrong medium, no work) keeps its own
warning colour.

**Recording with no work.** When a track's recording is not linked to any
work, so its **Recording of work** cell is empty, its **Title** cell is tinted
like a length over the threshold, with a ⚠️ and a tooltip saying why. The Title
column's 📊 dropdown counts these tracks under **Title info - Work**. Switch
the marking off in ⚙️ Settings → 💿 RELEASE TRACKLIST ("Flag tracks whose
recording has no associated work"); the 📊 counts stay either way.

**Suggested works for those tracks.** Each empty **Recording of work** cell
shows a 💡. Click it to look up a suggestion for that track, or click ▶💡 in
the column header for every track without a work. The suggestion is the work
with the closest title among the works of the track's artists (the recording
artist where it differs, else the track artist; never Various Artists), in
orange and marked *suggested:*, with a note (*exact title* or *≈ 88 % alike*)
and a **➕ relate** link that opens the recording's edit page in a new tab,
where you can add the work yourself. Nothing is loaded until you click, and
nothing is ever changed for you. A track whose artists have no work with a
close title shows –; a work list that could not be loaded shows ⚠, click it to
try again. Covers often get no suggestion: an artist's work list holds the
songs they are credited on as writer, not every song they sing.

Each artist's work list is loaded once (100 works per request, about one
request a second) and kept for 30 days, shared with the suggestions on the
artist's Recordings page — loaded on one page, it costs nothing on the other.
A suggestion is not a link: the Title keeps its ⚠️ and its tooltip names the
suggestion. Suggestions are not saved with **Save to Disk**; after loading a
file, ▶💡 fills them again from the browser's cache. The column's 📊 dropdown
has **Recording of work - Suggestions** (not looked up / suggested / no
suggestion / failed) and **Recording of - Suggested work** (one entry per
title). Switch it off in ⚙️ Settings → 💿 RELEASE TRACKLIST ("Suggest a work
for tracks whose recording has none"); how different a title may be is set
under 🎼 RECORDING OF COLUMN, for both pages.

</details>

<details>
<summary>Event pages</summary>

An event page (`/event/<mbid>`) gains **Relationships for Event**. MusicBrainz
lists an event's relationships as short lists, one target per line; the button
turns them into tables you can filter and sort, **one table per kind of related
entity** — Artists, Places, Recordings, Releases, Series, URLs, … — each with
the columns that fit it:

- the related entity itself, as the same link MusicBrainz shows, with a **#**
  column that restores the original order;
- **Relationship** — the phrase it was listed under ("main performers",
  "held at", "recording location for", …);
- for performers, **Credits** — one row per credit ("lead vocals",
  "harmonica", …, instrument links kept) — and **Time** ("19:40 - 22:29");
  **Artist** for recordings and releases, **Area** for a place, **Begin** and
  **End** for a relationship's dates, **Number** (and **Order**) for a series
  position ("order: 150"), **Details** for anything else on the line,
  **Disambiguation** (without its parentheses) and **Primary alias** — each
  only when some row has one (dates, positions and aliases are read the same
  way as on other pages, see *Relationships as tables on other pages*);
- for URLs, the **Site** and the link, with its **[info]** page.

Under "Related series", MusicBrainz also lists the relationships of the
series the event belongs to: its tour artists, its parent series, its links.
Those describe the tour, not the event, so they get their own **Via <series>**
table.

**The setlist as tables.** After the relationships come **Setlist: Line-up**
— every artist with how they are joined ("&", "with", "and") and a **Billing**
number that moves on at every joining word but "&" — and one table per part
of the setlist (**Setlist: Soundcheck**, **Setlist: Concert**, …; **Setlist:
Songs** when the setlist has no parts). A part's notes ("Scheduled: 19:30 |
Local Start Time 19:40 / End Time 22:29") sit under its heading, indented like its table. **Song** is a
multi-row column: a medley line ("Land of Hope and Dreams / People Get
Ready") stays one row with one list row per work. The artists of a "(with …)"
line ("This Land Is Your Land (with Trombone Shorty & the New Breed Brass Band
and all performers)") go into **Additional artists**, one row each ("New
Breed Brass Band", without the sentence's "the"), linked to the artist.
MusicBrainz itself links them as works; the script points them at the artist
on the page as soon as it loads, before any button. **Also in** names the
other parts that play the same work; **Recording** links the recording made at
this event whose title is the song, each recording once (even when two
relationships, e.g. "recording location for" and "shot for", name it). A song
without a work link is kept as text. A song or artist whose MBID was typed with
uppercase letters ("[E497263c-…|The Fever]") is still recognised, and its cell
is flagged ⚠️ "MBID contains uppercase letters" — MusicBrainz resolves the link,
but the setlist should be edited to use the lowercase MBID (see
[Warnings and errors](#warnings-and-errors)). Such a link gets its link preview
like any other, on the event page itself too.

**Video and entity icons.** When a recording carries MusicBrainz's video icon,
**Recordings** and the setlist tables get a **Video** column right after
**Recording**: the icon, and "video"/"audio" for sorting and the 📊 dropdown
(a setlist row says "video" when any of its recordings is one). As on a release
tracklist, a column that holds one kind of entity (**Artist**, **Place**,
**Area**, **Recording**, **Release**, **Series**, **Song**, **Additional
artists**, …) shows that entity's icon once in its header instead of on every
cell; a column that mixes kinds (**Target**) keeps the icons on its cells.

**Event art without leaving the page.** Above the tables, an **Event art (N)**
section shows every Event Art Archive image of the event — posters, schedules,
banners, tickets, maps — with the same type chips, **Grid / By type** switch, ★
on the archive's main image, hover card and full-screen viewer as a release
page's Cover art section (see *Release tracklists*). Its layout is remembered
separately from the release page's. A plain click on the native **Event art
(N)** tab opens the viewer on a grid of every image instead of leaving the page;
Ctrl-click still opens the archive page. It costs one request per render (none
when cached, none when the tab says 0).

Every part is a setting, in ⚙️ Settings → 🎫 EVENT PAGE: the page as a whole,
*Relationships as tables*, *One table for all relationships* (off by default:
one table with a **Type** and a **From** column instead of one per kind),
*Include the related series' own relationships* (off: that section stays
as MusicBrainz shows it), *Setlist as tables*, *One table for the whole
setlist* (off by default: every song in **Setlist: All songs** with a **Part**
column), *Show an "Event art" section* and *The "Event art" tab opens the
viewer*. With both table parts off the button is not offered (the Event art
section comes with the button).

</details>

<details>
<summary>Relationships as tables on other pages</summary>

Most entity pages list their relationships the way an event page does: short
lists under a **Relationships** heading, one target per line. The same tables
the event page gets are available on:

- **Place, area, instrument, genre and URL pages** (`/place/<mbid>`, `/area/<mbid>`,
  `/instrument/<mbid>`, `/genre/<mbid>`, `/url/<mbid>`): **Relationships for Place** (Area,
  Instrument, Genre, URL) — the only button there, since those lists are the page's
  data. On a genre page they are its parent genres, subgenres, influences and
  links; its *Associated tags* and Wikipedia text stay as MusicBrainz shows them. On a URL page they are the entities that link the URL; its "URL
  details" stay as MusicBrainz shows them.
- **Series, work, release group and recording pages**: a **Relationships**
  button beside the page's own **Show all…** button.
- **The artist and label Relationships tab** (`/artist/<mbid>/relationships`):
  **Relationship lists**, beside the tab's existing **Relationships** button
  (which consolidates the tables further down).
- **Release pages**: **Credits**, beside **Tracks** — the release's own
  credits under "Credits", never the track credits (those stay with
  **Tracks**, also when MusicBrainz shows them at the bottom). A role that
  does not fit the release's format is a ⚠️ warning on its Relationship
  cell: pressed, printed or manufactured on a release that is only Digital
  Media, lacquer cut with no phonograph record, glass mastered with no
  pressed optical disc (a CD-R is burned, not glass mastered). A release
  with a medium of unknown format is never flagged, and neither are the
  release group's rows.

The two buttons on one page are **either/or**: the page's own button renders
as it always did, with the relationship lists left as a section you can
collapse; the new button renders only the relationship tables and leaves the
page's main table out. Press the other button to switch (the page reloads, as
it does for every second press).

The tables are the event page's — one per kind of related entity, each with
the columns that fit it, the entity glyph in the column header — plus:

- **Begin** and **End** for a relationship's dates: "(from 1977-06-27 until
  1978-05-05)", "(in 1978)" and "(on 1978-04-11)" (Begin = End), "(until
  1931)", "(… to present)" (End "present"), "(ended)". Both are split like
  every other date into **B-DD**, **B-MM**, **B-YYYY**, **B-Day**,
  **B-Month** and the same for **E-**, so you can filter for a year or a
  weekday.
- **Number** for a series position ("number: 20"), or **Number** and **Order**
  when the two differ for some row in that table ("(on 2009-02-01: number:
  43) (order: 19)").
- **Parent area** for an area's own parent chain ("Alabama" → "United
  States"), **Area** for a place's.
- An ended URL relationship, which MusicBrainz shows struck through and
  without a link, is still a row of the URLs table, with its end date.
- **Primary alias**: a name MusicBrainz adds in parentheses for an entity
  whose name is in another script ("フジパシフィックミュージック
  (Fujipacific Music, Inc.)") — not mixed up with **Disambiguation**.
- An artist's membership with a period and what they played — "(from 1964-12
  until 1965-06: lead vocals, electric guitar)" — gives **Begin**, **End**
  and a multi-row **Credits** cell, one row per credit.
- **Genre** and **Instrument** show their glyph once in the column header,
  like every other single-kind column.
- With *Enable inline CAA/EAA thumbnails in Release/Title column* on (⚙️
  Settings → 🖼️ CAA/EAA ILLUSTRATED DISCOGRAPHY), a release group
  or release gets its small cover image in front of its name, and an event
  its event art image — also in a mixed **Target** column, where each row
  gets the picture that fits it.

In a table that mixes kinds (a **Via …** table, the one-table layout), the
📊 dropdown of the **Target** and **Type** columns has an **Entity info -
Type** section: one entry per kind of related entity — Artist, Release group,
Event, Series, URL, … — with its icon and how many rows are of that kind.
Tick one to keep only those rows. The event page's mixed tables have it too.

A recording's **Related works** and a release's **Release group** credits
describe the work or the group, not the page's entity, so each gets its own
**Via Badlands** / **Via release group: Live/1975–85** table with a **Type**
column.

Settings, in ⚙️ Settings → 🔗 RELATIONSHIP SECTIONS: *Relationships as tables*
(off: no new button and no page type for place, area and instrument pages),
*One table for all relationships* (off by default: one table with **Type** and
**From** instead of one per kind), *Include related works / the release group*
(off: those sections stay as MusicBrainz shows them). Save and Load work as on
any page; a saved file loads back as the same button.

</details>

<details>
<summary>ISRC/ISWC codes</summary>

Wherever an **ISRCs** column appears (here, and on any native recordings
listing), and in ISRC Scout's **ISRC** column on a release tracklist, every
code is shown as `CC-XXX-YY-NNNNN` with the country and year
segments lightly tinted — regardless of whether MusicBrainz's own markup or a
third-party script produced the cell. A code that doesn't match that shape is
left as-is but gets a ⚠️ warning glyph and a tooltip explaining why.

Native **ISWC** columns (e.g. an artist's Works tab) get the same treatment:
MusicBrainz already displays these correctly, so a valid one is never touched —
only a code with the wrong shape, or a check digit that doesn't match ISO
15707's own formula, gets the ⚠️ glyph.

Both feed their own 📊 dropdown sections — see "ISRC info"/"ISWC info" above.

</details>

<details>
<summary>Barcode validation</summary>

Every native **Barcode** column is checked against the GS1 standard —
UPC-A, EAN-13, EAN-8 and GTIN-14 — including the check digit. The
displayed value is **never rewritten**, valid or invalid; an entry that
doesn't match a known length, contains non-digit characters, or has an
incorrect check digit gets a ⚠️ warning glyph and a tooltip explaining why.

This is a separate feature from Barcode *highlighting* (see "Barcode
highlighting" above) — validation checks the number itself against the
spec; highlighting groups identical barcode+Format pairs for merge
candidates.

The 📊 dropdown's "Barcode info" section (see "The unique-values dropdown"
above) also offers a **Same As** list: rows whose barcode NUMBER matches
another row's, even written differently — for example a UPC-A and its own
zero-padded EAN-13 form — are grouped into one checkable entry showing both
values, e.g. `0196587565725 / 196587565725`. This is deliberately
independent of the release's own Format column, so it can catch a match
that the highlighting feature intentionally does not group.

</details>

<details>
<summary>Multi-table pages</summary>

Pages that group their rows — artist relationships, place performances, a
series, a tag listing — render one heading and one table per group, with a
**Show/Hide all** master toggle.

Each sub-table has its own filter, its own sort, its own ↔️ and 👁️ controls and
its own artwork controls. Sorting one sub-table rebuilds only that one.

Some sub-tables are capped at 100 rows by MusicBrainz itself. The **Show
single-table** button opens such a sub-table in its own tab as a standalone
single table, entirely client-side, with no refetch.

</details>

<details>
<summary>Edit listings, annotations, elections and account pages</summary>

**Edit listings** colour the *Edit#* and *Edit action* cells by edit category and
by whether the edit is open or closed, colour old/new value differences, and
clamp the long *Edit details* and *Edit notes* columns with a *more* toggle.

**Annotation history** pages get Editor and Version-history columns, always
selectable Old/New comparison radios, and a relocated *Compare versions* button
that can open in a new tab. *Editor* is the first column, ahead of *Old* and
*New*, and stays visible when you scroll sideways.

**One version of an annotation** (*View this version* on the history page, or
*View current revision*) gets a **Compare with the current version** button. It
shows two tables under the annotation: *This version* (whether it is the
current one, who wrote it and when, its changelog, when the current version
was written and by whom, how many versions there are), and *Compared with the
current version*, one row per paragraph or heading with this version's text,
the current version's text and what happened to it: *same*, *changed*, *only
in this version* or *only in the current version*. Point at *changed* to see
the two texts one under the other with the difference marked. Both texts are
on the page already, so nothing else is asked; the annotation itself stays
where it is.

**Auto-editor election** pages consolidate both the index and individual
elections.

**`/account/applications`** is served with a stricter Content-Security-Policy
than the rest of MusicBrainz. Every dialog, tooltip and panel renders correctly
there; nothing is reduced.

**Editor profiles** (`/user/<name>`) get a **Profile** button. It reads the
page you are on (nothing is fetched) and turns *General information* and each
*Statistics* table into its own sub-table under one *Profile* heading:
*General information* (Field, Value; a long bio is clamped with a *more*
toggle), *Edits* (Status, Count, and the share and *view* link when the page
shows them), *Votes* (Last 28 days and Overall, each with its share; *Total
effective votes* and *Total* are rows like the others), *Added entities* and,
when the profile has it, *Tags and ratings*. The counts sort as numbers, so
"1,466,095" sorts above "99". Blocks other userscripts add to a profile (an
*Edit Notes* list, highlights, flags) are left as they are and never copied
into the tables.

**An editor's collections** (`/user/<name>/collections`) show as one
*Collections* section, one sub-table per kind (*Artist collections*, *Release
collections*, …). Collections from MusicBrainz's *Collaborative collections*
section join the sub-table of the same kind instead of a section of their own.
Every sub-table has a **Privacy** column. The collaborative rows keep the value
MusicBrainz shows (e.g. *Public*); the others read *Private*. Each sub-table
keeps its own column names (*Artists*, *Recordings*, …).

</details>

<details>
<summary>The Picard tagger column</summary>

Tables whose rows link a release gain a **♪** column that sends the release to a
running MusicBrainz Picard. It starts collapsed — the `<th>` and the cells are
there, but the buttons are only built when you press **▶♪** in the header.

Host and port are configurable (`127.0.0.1`, ports 8000–8010 by default). A
release's own tracklist does not get this column: its rows link recordings, not
releases.

</details>

<details>
<summary>Link previews on MusicBrainz</summary>

**Two switches above all the others** (⚙️ Settings → 🔎 LINK PREVIEWS ON
MUSICBRAINZ, both on by default): *Link previews (hover card and Space
window)* turns every preview off at once (MusicBrainz, external links, the
release page's release-group card and the other supported sites), and then
the script adds nothing for them to any page. *Link previews also before a
button is pressed*, switched off, keeps a supported page as MusicBrainz draws
it until a button has rendered the table (or a saved one is loaded); from
then on the previews work as set below.

With ⚙️ Settings → 🔎 LINK PREVIEWS ON MUSICBRAINZ → *Preview linked entities
on hover* switched on (it is, unless you switch it off), the links on the page
show what is behind them without opening a tab. On a **phone or tablet** that
box does nothing: there the previews are off until you tick *Preview linked
entities on touch devices*, because a tap on a link then opens the preview
window instead of the page. So far: **releases**, **release
groups**, **recordings**, **works**, **artists**, **labels**, **areas**,
**instruments**, **events**, **places**, **series**, **collections**, the
**[info]** link beside every URL, and the
codes: **ISRCs**, **ISWCs** and **disc IDs**, **edits** and **editors**,
**editing histories** and **open edits** (the sidebar's *Editing history*
and *Open edits* links), an editor's
**other edit lists** and **edit searches** (the *view*, *N%* and *View all*
links of a profile's statistics), an editor's **subscribers**, **tags** and
**ratings** and your **applications** (the profile's *view list* and *view*
links), an entity's **subscribers** and **collections** (the sidebar's
*Subscribers* and *Found in N user collections* links), an **annotation's
history** and its **versions** (*View annotation history*, *View this
version*, *View current revision*),
**tags** (a genre or tag link, also the pills of the sidebar's Tags card),
**CD stubs**, and the **documentation**: its pages (`/doc/…`) and a
documentation search (`/search?…&type=doc`).
A **Barcode** cell has a card too: the barcode's format and the releases
carrying it. So does an entry of a column's **📊 dropdown** that names one
artist, label, area or other entity: rest the pointer on it. Pinning it with Space
closes the dropdown. A **catalog number** shows the card of the label its
release lists with that number (the window and Live page are the label's).

**Rest the pointer on a link**: a card opens beside it, and asks MusicBrainz
for its data (one request a second, shared with the Relationships column). If
you would rather move across a table without cards or requests, switch off
*Show every preview on a plain hover (without Ctrl)* under 🔎 EVERY PREVIEW:
the card then opens only when you hold **Ctrl** and rest the pointer on a
link, or rest it first and then press **Ctrl**. A release card shows the cover, status, type, format and
number of tracks, the date and country, label and catalog number, barcode,
packaging and the first tracks with their lengths. A release group card shows
the group's releases, as the release page's "versions available" link does. A
recording card shows its length, artist, ISRCs, first release date, the work
it performs and its earliest releases ("on 25+ releases" when there are more
than MusicBrainz lists at once). A work card shows its type, language, ISWC,
composer, lyricist and publishers. An artist card shows the type, area, life
span, birthplace, genres, rating, IPI and ISNI, and the sort name first when
it differs from the name ("Iglesias, Julio"); a label card the type, label
code, area, years active and genres; an area card what it is part of (the
whole line once a window has shown it) and how many parts it has; an instrument card its type, subtypes and other names; an
event card its date and time, place, what it is part of, line-up and first
songs; a place card
its address and coordinates; a series card its first items. An ISRC or ISWC
card lists the recordings or works carrying the code; a disc ID card its
tracks, length and releases. A collection card is read from the
collection's own page: its type, size and number of pages, whether it is
public, its owner and collaborators, the first two lines of its description
and its first eight entries (someone else's private collection is not shown
to you; its card says so). Its window shows the whole description with its
links, and the entries as a list with the page's own columns: the first
100 come with the card (no further request), *Load N more pages* reads the
rest, 100 a page, as for a work's recordings; with a filter over every
column (marking what it matched), a three-way sort, and type chips for a release group collection. A
release or release group collection also shows the entries' covers from the
Cover Art Archive, in the table's first column (an empty square where there
is none). In such a window, and in a release group's window (its releases'
covers and the group's own), pointing at a cover shows every image of that
release or release group, and a click or **Space** opens them in the
artwork viewer; Ctrl-click opens its page instead.
An **[info]** card (the link MusicBrainz writes after each URL of a
relationship list or a **URLs** table) shows the URL's site and address and
which entities link it, by relationship — *Setlistfm: Event: 2025‐05‐20: Co‐op
Live, …* — naming three per relationship; its window lists up to 100 per
relationship, then links MusicBrainz's own page for the URL.
An edit card shows the edit's type, status, vote tally, editor, dates and
first changes; its window every change, the entities it touches and its notes
(MusicBrainz shows the editor and the notes only when you are logged in). An
editor card shows the user type, member since and edit counts — nothing
personal. An open edit is read again on every page load, since its votes
change.
On an editor's profile, every list of edits it links has a card and a window
like an editing history (below), titled by what it lists: *Open*, *Accepted*,
*Auto-edits*, *Applied*, *Rejected* (voted down), *Failed* and *Cancelled
edits*, their **Votes**, and every **edit search** (*Last 24 hours*, the *N%*
links of the edit types). An edit search is read again on every page load,
since what it finds changes ("24 hours ago"). The *view list* beside
**Subscribers** shows who is subscribed to the editor's edits, and how many
more anonymously; a name in its window opens that editor's card. An
artist's, label's, series' or collection's sidebar *Subscribers* link shows
the same for that entity. Its *Found in N user collections* link shows how
many collections hold it, how many of them are private, and the first few
by name and owner; the window lists every public one, and a collection or
an owner in it opens their card. The *view
list* beside **Authorized applications** shows your applications (only you
see that page): each one's name, what it may access and when it last got a
token, how many applications you registered, and whether digest
authentication is on. It never shows an application's OAuth client ID or
secret, nor a *Revoke access* link, and it is never kept after a page load.
The *view* beside **Tags upvoted** shows how many tags and genres the editor
voted for, with how many votes, the ten they used most on the card, and every
one in the window, most used first; a tag opens its own tag card. (Downvoted
tags have no preview.) On the editor's tags page itself, each tag link
(*acoustic rock*, *gig*, …) shows what THAT editor tagged with it: how many
entities, how many of each kind and the first few; its window lists one
kind's entities, as a tag's window does (below), and *Everyone's* opens the
tag's own card. A link to one kind's page of an editor's tag
(`…/tag/live/release`) shows the same card, its window on that kind. The *view* beside **Ratings** shows their ratings as
their ratings page does, a few per kind, each with its stars; an entity opens
its own card, and *All … ratings* opens MusicBrainz's full list in a tab. The
window never copies the stars, which on MusicBrainz are links that change a
rating.
*View annotation history* (under an annotation, and in the sidebar) shows
how many versions the annotation has, and the latest one's date, editor,
changelog and first lines; its window lists every version, newest first, and
a version opens its own card. MusicBrainz shows that history only when you
are logged in, so logged out the card says so. *View this version* and *View
current revision* show that version's date, editor, changelog and text. An
annotation is copied as plain text: its links and formatting stay on
MusicBrainz's page.
A tag card shows whether the tag is a genre, how many entities carry it
and the kinds with the most of them (*Recordings 129,479*); it is read from
the tag's own page, since MusicBrainz cannot look a tag up otherwise.
A genre card (the *Genre* link of a tag page, a genre collection's rows,
any genre in a relationship list) shows the genre's primary tag, the genres
it is a subgenre of, its subgenres and what it was influenced by (three
names each, *+N* for the rest), how many collections hold it and the start
of its Wikipedia text; it is read from the genre's own page, in one request.
A genre's *Found in N user collections*, *Editing history* and *Open edits*
links have their cards too.
A link to the **genre list** (*/genres*, e.g. in the documentation of
genres) shows how many genres there are and the first and last of them;
**Space** shows every genre in a table with a filter and a chip per letter
(*0–9*, *A* … *Z*, *#*), each genre opening its own card in the window.
Once the genre list has been read, a tag card names its genre's
disambiguation too, and an editor's *Tags* window links each of their
genres to the genre's own page (*Genre page*). The list is asked for by a
window, never by a hover.
A CD stub card shows the stub's title, artist, number of tracks, length, how
often it was looked up and its first tracks, read from the stub's page. A
documentation card shows the page's title, its status (*official style
guideline*) and its first paragraph, read from the page itself. A
documentation search card says how many pages match and names the first
six. MusicBrainz's own documentation search is Google's, with no results
in its page, so this card asks the MusicBrainz wiki's search instead
(wiki.musicbrainz.org, one request a search, at most one a second; the
userscript lists that host, so Tampermonkey does not ask first).
**Esc** or moving away closes it.

**Press Space** to pin it into a window:

- **Small tables in the windows**: an entity's links, a work's codes, an
  event's "Recorded here", an instrument's aliases and related instruments, an
  area's parts, a genre's related genres, an editor's edits, tags and
  ratings, an ISRC's recordings, an ISWC's works, a disc ID's releases and an
  annotation's versions are tables you can sort by any column (a third click
  restores MusicBrainz's order), 25 rows a page with ‹ ›, and filter when
  they hold more than 25 rows.
- **Table heights**: the last table in the window's right column (an artist's
  release groups, an event's setlist, a work's recordings, a Discogs label's
  releases, …) reaches down to the window's bottom edge. Make the window
  taller and it shows more rows; scroll the window, and the right column stays
  where it is while the left one moves. If the window is too low to leave the
  table at least 160 px, it goes back to the usual size. Every other table that
  scrolls has a grip under it: **drag** it to make the table taller or shorter
  (a label shows the height and how many rows fit), **↑ / ↓** on the focused
  grip changes it by 20 px, **Esc** while dragging cancels, and a
  **double-click** puts it back to 460 px. The height is kept for that kind
  of table in every later window (and travels with the settings export, under
  panel geometry). On a phone the window is one column, so no table fills it,
  but the grips work by touch.
- **Extracted**: for a release, the whole tracklist as a table per medium
  under a header you can click to fold it ("CD 2 · 8 tracks · 52:09"), with one
  filter for all mediums and an Artist column where a track is not by the
  release's artist (each track opens its recording), its release group, labels, release events, language,
  and the images in the Cover Art Archive; for a release group, every
  release in a table with a filter, format chips and a three-way sort,
  beside the group's facts (each credited artist opens in the window, the
  genres are listed one per line, each opening its tag); for a recording, its
  credits (performers and their instruments, producers, engineers, where it
  was recorded and mixed — each studio with its city, state and country) and
  all of its releases as a list like a work's recordings below (covers,
  status chips: Official, Bootleg, …);
  for a work, its writers, publishers and related works, its society codes,
  and its recordings with the total — 100 when the window opens, then *Load 5
  more pages* (500 recordings, about 6 s at MusicBrainz's rate of one request
  a second; *Stop* ends a run after the page under way), with a filter, a
  chip per artist credit (Ctrl-click adds one) and a three-way sort as in the
  Discogs windows; what is loaded is kept like the card, so a later window
  shows it without asking again (a recording's, a place's and an artist's
  lists start sorted by date, since MusicBrainz returns them in no date
  order); for an artist, its area and
  birthplace named as MusicBrainz does (*Long Branch, New Jersey, United
  States*, a flag before each country and state; a state's flag is read from
  Wikidata the first time a window shows it, then kept; on other sites, such
  as discogs.com, a country's flag comes from flagcdn.com, and a code without
  one there, such as XE for Europe, stays a small box with the code), its genres (each opening its tag) and aliases one per line, every
  external link and its release groups: a segment per
  type (Album, Single, EP, Broadcast, Other) with its total, each a list like
  a work's recordings, with chips for Live, Compilation and the like and the
  covers, loaded as you scroll (a missing one leaves an empty square); for
  a label, its area named the same way, the labels it owns, is owned by or is
  an imprint of, its links (on the left, under its facts) and its number of releases; for an area, first what it is part of, the whole line with flags (*New Jersey, United States* for Long Branch), then its parts; for an instrument, the related
  instruments and every alias (its description is on the Live page); for an
  event, where it was held as MusicBrainz writes it (*OceanFirst Bank Center
  in West Long Branch, New Jersey, United States* — the window asks
  MusicBrainz for the whole line above the place in one request, level by
  level only when that fails, and remembers it for every other event
  there), what it is part of with its dates, its URLs by relationship
  (each with its **[info]** link), the whole setlist with every song linked to
  its work and every artist — the line-up, and the guests in a song's
  "(with …)" — linked to the artist (the setlist a table: #, song, the rest
  of its line, with a filter; a setlist in parts — *Soundcheck*, *Concert*,
  *Encore* — gets a heading row per part, numbers starting over in each,
  a chip per part, and "↺ also in …" on a song played in two parts; the
  card shows the longest part), what was recorded there — its releases and
  its recordings, each with a filter (on the name and its comment) and a
  heading that folds it; Ctrl-click a heading to fold or open both, and the
  next event's window keeps them that way — and its posters;
  for a place, its area named the same way, a map link, its links and all
  of its events as a list like a work's recordings (type chips); for a
  series, every item in order, each with its kind's icon; for a tag, its genre and how many of each
  kind it carries (rest the pointer on a kind for what a click lists); a click on a kind lists its entities on the right (the
  biggest kind at first), read from MusicBrainz's page of that kind 100 at a
  time with *Load N more pages*, most votes first, with a filter and the
  three-way sort (a link to one kind's page, `/tag/rock/artist`, opens the
  window on that kind); **Ctrl-click a tag or genre link** in a window (a
  genre in a release group's or a label's facts, whose genres are listed one
  per line) to see YOUR own tag of that name there instead, when you are
  logged in (a genre's link stands for the tag of its name, so this works on
  a tag window's own "Genre" too) — Shift- or middle-click still opens a new
  tab, and the line at the window's foot names the key whenever the window
  holds such a link; for a genre, its
  primary tag, every related genre
  linked (each opens its own card), its external links, the collections it
  is in and the whole Wikipedia text; for a CD stub, its facts (barcode, disc
  ID, added, last modified, lookups) and its tracklist as a table you can
  filter and sort; for a documentation page, its contents on the left and
  its whole text on the right, the headings kept and the wiki's images left
  out (a link to another documentation page opens it here, *On the wiki*
  opens the wiki's page); for a documentation search, up to 50 matching
  pages as a list with a filter and the three-way sort: page, snippet (the
  words searched for marked) and when it was last updated, each page opening
  in the window. An **artist, label or place** window shows its
  **pictures** under the name: every image, logo and poster MusicBrainz links
  (Wikimedia Commons files first), else the one its Wikidata item names (one
  or two small requests to Wikidata, a label's logo first). One is large,
  with where it comes from; a strip under it shows the others (click one to
  make it the large one), and a line names the links that did not load. It is
  asked only here, never for a card; after that the card shows the first too,
  small, beside the facts, with "+N" for the others, also after a reload.
  Click the large one for the artwork viewer, on all of them. An **area**
  window shows its locator map first, with the area's flag on its corner,
  then the flag, coat of arms, seal and image its Wikidata item names (five
  small requests, "2 of 5 asked" while they come), and its links (Wikidata,
  GeoNames) in a table under the facts, as a place window does; the card
  then shows the map with a small flag. When Wikidata says too many requests,
  the window waits for it instead of failing, in every tab. A **series**
  window shows its own picture link, else the image its Wikidata item names
  (one small request), with its links in a table; an **instrument** window
  shows MusicBrainz's own IROMBOOK drawing (no request), else its Wikidata
  image, and its links. A
  place's or a series' own page shows the picture its window found, beside
  the name, from this browser's storage.
  Switch: *Pictures in artist, label, place, area, series and instrument previews*. With majkinetor's
  *Event Horizon* installed, an artist's or a label's window also shows the
  pictures Event Horizon finds (Discogs, Deezer, Tidal, Apple Music,
  SoundCloud, Bandcamp, YouTube Music, Wikipedia), after this script's own,
  in the order you set in Event Horizon: marked *via Event Horizon* under the
  large picture and with a small *EH* on their thumbnails; the viewer links
  the provider's page. This script's pictures show at once, with a line while
  Event Horizon is still asking; when it gives no answer, nothing more is
  said. Its Wikipedia picture is left out when a Wikimedia Commons file is
  already there. The card shows what Event Horizon already knows, without
  asking. Switch: *Also Event Horizon's pictures, when it is installed*. A part that could not be loaded says so, with
  **Try again**. Areas are named down from the city, as on MusicBrainz's
  own pages: the window looks up each area above, one per level, and
  remembers them for every other card; a card shows the whole line only once
  it is known. In every relationship list an instrument links its instrument
  page (*Chris Anderson (trumpet player) (trumpet)*); vocals and words such as
  *guest* stay text.
- **Live page**: the entity's own MusicBrainz page, without the site's header
  and footer, and without its scripts.
- **Click an image** (a release's front cover or its Cover art strip, an
  event's posters, an artist's, label's or place's picture) to open it in the artwork viewer, the same one as the
  release page's Cover art, stepping through all of that release's or event's
  images. **Space** on an image does the same as the click. **Esc** returns
  to the window; Ctrl-click opens the image in a new tab instead.
- **✎ Editing history** (or press **H**) in the window's header shows the
  entity's editing history in the same window, laid out like a Discogs
  release's history. Every entity with an MBID has one (not a collection:
  MusicBrainz lists no edits for one),
  and so does an editor (their edits). **← Back** (or Backspace) returns.
  - **History**: one row per edit, newest first: when it closed (an open
    edit: "voting · 7 days"), who made it, its type as a coloured pill (green
    add, blue edit, red remove, amber merge, grey other), what it changed with
    the editor's own note, and its votes or status (open, failed vote,
    cancelled). The chips show one category or status; *Oldest first* turns
    the list round. **Click a row** (or move with ↑ ↓) to see that edit below.
  - **The edit**: its old and new values side by side, the changed words
    marked red and green as MusicBrainz marks them. An edit medium's
    tracklist is split into its old and new halves, and a merge shows Merge
    and Into. An addition or removal is one column. *Only what changed* (on
    by default) hides the unchanged rows; *Everything* lists them. The edit
    notes follow. Cover and event art open in the artwork viewer. **Edit #…**
    opens the edit's own card (votes, every note) in the window, and an
    entity link opens that entity's card.
  - MusicBrainz lists 50 edits a page: **Load page 2 of 7** reads the next 50.
    A busy entity only says "at least 500 edits", so its footer has no last
    page.
  - Each page is one request to MusicBrainz. Selecting a row asks for nothing.
    A history whose edits are all closed is kept like any card; a page with an
    open edit is read again next time, because its votes change. Logged out,
    MusicBrainz hides who made each edit and all notes, and the window says
    so. If MusicBrainz answers with its "Verifying your browser" page, the
    window says that too: open the page once in a tab (↗), then press ⟳.
  - The sidebar's **Editing history** link and an editor window's *Their
    edits* link have a card of their own and open the same window.
  - A profile's other edit lists and edit searches open this window too,
    titled by the list (*Rejected edits*, *Votes*, *Edit search*). A list has
    no ✎ Editing history of its own.
  - So does the sidebar's **Open edits** link, titled *Open edits*: the edits
    of that entity still in their voting period.
  - **✎ Editing history ▾**: the ▾ next to the button lists ready-made views
    of the entity's edits, each shown in the window and titled after itself.
    The same list is the ☰ SAED menu's *Editing history* → *Entity history ▸*
    on the entity's own pages:
    - *All edits*, *Own edits*, *Edits by others*, *Open edits*, *Open edits
      by others*;
    - jesus2099's searches from his *SUPER MIND CONTROL Ⅱ X TURBO*: *Only
      this entity's edits* (without the edits of its releases, recordings and
      so on), *Pure … edits*, on a release *without art* and *art only*,
      *Relationship edits* with *Post-NGS* and *Pre-NGS* (before or after
      2011-05-17), *Effective edits* (open or applied) and *Edits I have not
      voted on*. The ones built on edit types exist for artists, labels,
      recordings, releases and release groups;
    - *Annotation history*.

    The first time, the list reads the entity's editing history page (one
    request, the same one *All edits* uses), because the searches need the
    entity's number from it; until then those rows show "…". Logged out, the
    rows about your own edits and votes are left out. Ctrl-click or
    middle-click a row to open MusicBrainz's own page in a new tab. An
    editor's window has no ▾.
- **A track named differently from its recording.** With jesus2099's
  *mb. INLINE STUFF* installed, a track whose name differs from its recording's
  carries a note with both names. The browser used to show that note in its
  own small box over the card. Now it is a box stacked just above the card,
  with the two names one under the other and **only what differs marked**
  (one letter in another case, ' against ’, added text such as "(single
  version)"), plus a line saying what it is, under the kind of difference
  (*Case only*, *1–2 characters*, …). Once pinned, a maroon badge
  next to the window's title says it again ("from track “…” ≠ recording
  “…”"). The window shows the recording, but always says which track it came
  from.
- **Notes stacked above the card.** Everything else the hovered link and its
  cell would show as a tooltip is a box above the card too, one box each,
  none covering the card or each other: the cell's warnings first (*Pending
  edits*, *Track name differs from recording name*, *This recording is not
  linked to any work*, …), then the link's own notes (the track/recording
  names above, another script's or a page's hover text). An artist's **sort
  name** is no box: it is the first line of the artist card itself, when it
  differs from the name. Like the card, each box
  opens with a small header saying what it is (*Finding*, *Note*, *Track ≠
  recording*, *Link title*, *Link*, *Filter*) and a thin line under it. Neither the browser's
  own grey tooltip nor the cell's "Liner notes" card appears over the card
  any more. A tooltip that only repeats the link's name is left out. When the
  card closes (Esc, or the pointer leaves the link but stays in the cell),
  the cell's own card comes back.
- **The kind line.** Every card opens with a small header naming what it
  shows ("Recording", "Release group", "Discogs release", "Wikipedia"), the
  same words as the window's title bar, so you know what Space will open.
  For MusicBrainz kinds it starts with MusicBrainz's own icon of the kind
  (artist, release, recording, work, …), for Discogs with the kind's emoji
  (💿 master, 📄 release, 🏷️ label, 👤 artist, 💬 user), as in the window's
  path.
- **‹ ›** or **← →** step to the same kind of link in the **same column** of
  the next or previous row, on into the next sub-table. A row links a
  release, an artist and a label; the arrows stay with the one you started
  from.
- **⟳** asks MusicBrainz again; **↗** opens the page in a new tab.
- **Click a link inside the window** (a release in a release group's list, a
  release's release group, a label, a recording in a tracklist) to show that
  entity in the same window; the title shows the path, for example *Greetings
  From Asbury Park, N.J. › The Angel*. **← Back**, **Backspace** or **Alt+←**
  return. Ctrl-click (or a middle click) still opens the link in a new tab.
  A link to a **Brucebase** show or page, or to another Springsteen site's
  page (springsteenlyrics.com, jungleland.it, brucespringsteen.it), opens
  in the window too (an event's *Review* link, for example), when
  *Preview external links on hover* is on. A Brucebase **gig, venue or
  person** page (`/gig:…`, `/venue:…`, `/relation:…`) shows Brucebase's own
  card and window wherever you are, on MusicBrainz too, while *Preview event,
  venue, people, release and bootleg pages on hover* (📚 Brucebase) is on
  (the window's *History* section there too; its requests carry none of
  your cookies).
  On discogs.com, setlist.fm, archive.org and the four Springsteen sites, a
  **MusicBrainz link** in any window opens MusicBrainz's own window there
  too (*Preview linked entities on hover* on); its Live page and editing history are
  read with your browser's musicbrainz.org login, as on discogs.com.
  A link that names the website's own page of what the window already shows
  keeps its new tab: *All credits on Discogs ↗* in an artist's window, *A
  table: show it on Wikipedia ↗* in an article's.
- **The path in the title bar** is a way back:
  - **Click a step** and the window shows it again, from memory; the steps
    after it are dropped.
  - Only the last three steps show (two in a narrow window). **…** before
    them opens the whole path, and a click there goes back to any step.
  - **Rest on a step** to see its own card (no Ctrl needed, nothing is
    asked); **Space** goes back to it.
  - **Every step starts with its icon**, which links the documentation of
    that kind: MusicBrainz's page (its style guide named at the card's
    foot) or Discogs' Database Guidelines. Rest on it for that page's card;
    a click reads it in the window, on discogs.com too.
  - **The icon before a MusicBrainz page's own title** (the release, release
    group, artist… icon left of the h1) works the same way: rest on it for
    the kind's documentation card; a click or Space reads it in the window,
    Ctrl-click opens it in a new tab.
  - A step reads the name of what it shows. The setting *In the window's
    title, each step of the path reads* (same section) switches it to the
    kind ("Recording"). An editing history, a documentation page or a
    Discogs search always reads its kind.
- **Rest the pointer on something inside the window** to see what a click on
  it does, before you click. The window's bottom line names it: *Opens here:
  Label · Columbia* (with *read before, no request* when it already is), *New
  tab: …* for a link that leaves the page, *Viewer: Back · image 2 of 8* for an
  image. Links are marked too: a dotted underline for one that opens in the
  window, **↗** for one that leaves it, a ring for an image.
  - A link that opens in the window shows its **card** there, as on the page
    (with Ctrl held, unless *Show every preview on a plain hover* is on).
    **Space** opens it in the window, as a click does.
  - An **image** shows large after a short rest on the picture itself (not on
    the space beside it); hold **Shift** for larger. A click or **Space**
    opens the artwork viewer at that image, with every image of the window.
  - A small picture in a Discogs window's table (a master's versions, an
    artist's discography, a label's releases) works like the Image column on
    Discogs pages: a rest shows every image of that release, and a click or
    **Space** opens the viewer on them (*Viewer: … · every image of it*).
  - **← Back** and **‹ ›** name where they go when you rest on them.
  - *In the window, read a link ahead while the pointer rests on it* (same
    section, on by default) reads a MusicBrainz link after a moment's rest,
    so the click shows it at once; such links get a small green dot (links
    the window loaded for itself, such as the places of an area, have it
    too, and so does a link to a Springsteen site's page once its card
    has loaded it, in that site's own windows). Every link that opens in
    the window keeps the dot's place, so nothing moves when it appears,
    and a dotted link's card says what the dot means in a small note above
    it. Links to other sites are never read ahead.
  - On a touch screen a tap stays a click; a **long press** shows the link's
    card or the image.

Each card asks MusicBrainz once, and only if the pointer is still on the link
when its turn comes: the script makes at most one request a second, shared
with the Relationships column. What it got is kept in this browser for 24
hours (*Keep MusicBrainz answers for (hours)*); the card's foot says whether
it was *fetched now* or *saved today*. After those 24 hours, and for up to 30
days, the kept card is still shown at once, its foot saying *checking…*,
while MusicBrainz is asked again in the background; if the answer changed,
the card or window repaints. A card that could not load says so; hover again
to retry.

A change you make with majkinetor's Event Horizon (a rating, a tag vote, an
alias, a collection, a vote on an edit) ends that sooner: the next card or
window asks MusicBrainz again, in this tab and in every other one. The
scripts share the time of their last change to MusicBrainz in this browser;
ShowAllEntityData only reads it and changes nothing itself. The Relationships
column and the other sites' previews keep what they have, since no such
change alters it.

Not previewed: the artwork column's links and a link around a picture (they
have their own preview). The Relationships column's icons are previewed like
any other link (see *The Relationships column*). Links
outside a table are previewed while *Also preview links outside tables* is on
(same section, on by default): the header, an annotation, the sidebar and
relationship lists have cards then, but not the tabs, the page navigation or
the script's own toolbar. The page's own title in the header keeps its card
also after jesus2099's *mb. SUPER MIND CONTROL Ⅱ X TURBO* (option *unlink
entity headers*) has turned it into plain text. Switch it off and only the links in a table have
cards. On a **touch screen**, with *Preview linked entities on touch devices*
ticked, a tap on such a link opens the window instead of the page; **↗** in
the window opens the page. Links outside a table count there only with *Also
preview links outside tables on touch devices* ticked as well.

</details>

<details>
<summary>Previews of links to other sites</summary>

With ⚙️ Settings → 🔎 EXTERNAL LINK PREVIEWS → *Preview external links on
hover* switched on (it is, unless you switch it off; on a phone or tablet
*Preview external links on touch devices* decides instead, off until you tick
it), a link to **another site** shows
what is behind it: the Wikipedia article in an annotation, the review in an
event's **URLs** table, a site in the sidebar's *External links*. It works on
the links in a table, in a relationship list, in the annotation and in the
sidebar's external links; with *Also preview links outside tables* (🔎 LINK
PREVIEWS ON MUSICBRAINZ) on every other link of the page too. It is
independent of *Preview linked entities on hover*: you can have either, or
both.

**Rest the pointer on the link** (or, with *Show every preview on a plain
hover* off, hold Ctrl as you do, or press Ctrl once it rests there), as for the
MusicBrainz cards. The card shows the page's title, the
site's name, its picture and description, and what the link is on this page
— *MusicBrainz: setlist.fm of this event* when it comes from a relationship,
*in the annotation*, *in the sidebar's external links*. Its first line shows
the site — with its **icon** (*Show the sites' icons*, on by default: asked
once per site and kept for a month, without your cookies and only from the
site itself; off, or before the icon arrives, a letter stands for the site) —
and the link's **status**:

- **200** — the page is there. When the site only switched from `http` to
  `https` on the same address, a quiet *→ https* line says so; that is no move;
- **moved** — the link ends at another site or another page, shown below it
  (the relationship may want updating). Parameters a site adds on the way
  (YouTube's cookie-consent detour, for instance) do not count;
- **404 Not found** / **410 Gone** — the page is gone;
- **checked by Cloudflare** / **checked by AWS WAF** — the site answers
  scripts with a browser check (Cloudflare's "Just a moment…", AWS's "Human
  Verification"). That is **not** a broken link: ↗ opens it normally;
- **not a page** — a PDF, an image or another file, named from what the site
  says about it, without downloading it.

**Press Space** to pin it into a window: the page's details (type, language,
publication date, its own address, what kind of file it is), the link and its
status, and **Live page**: the page itself, without its scripts. **‹ ›** or
**← →** step down the same column (the URL column of a URLs table), or through
the other external links of the same list or annotation. **⟳** asks the site
again; **↗** opens the page.

On MusicBrainz the window also says **what MusicBrainz knows of this URL**:
which entities link it, by relationship, with a link to MusicBrainz's page for
the URL — or *Not in MusicBrainz*, which on an annotation link means no
relationship carries it yet. That is one request to MusicBrainz, made by the
window only, never by a hover, and through the same one-a-second turn as the
MusicBrainz cards. It is shown whatever the site answered, so a dead link's
window still says which entities point at it.

**YouTube** links (a video, a playlist, a short) get a card from YouTube's own
short description service instead of the page: the title, the channel and the
thumbnail, at once and without Tampermonkey asking first. A video or playlist
that is gone or private says so. Their window has no *Live page*: a YouTube
page shows nothing without its scripts, so ↗ is the way to watch it. A link to
a YouTube channel gets the ordinary card.

**Playing a YouTube video where it is listed.** Beside a YouTube link a tile
shows a still frame of the video with ▶, its title and *Play here · 4:30*.
Click it (or press Enter on it) and the video plays right there, in YouTube's
privacy-enhanced player (youtube-nocookie.com): in a table in a row under the
link's row, in a list in the space above the list, elsewhere under the tile.
Nothing is asked from YouTube's player before you click. One video plays at a
time — starting another stops the first, and clicking the playing tile again
stops it. **Esc** (or *■ Stop*) stops the video; the next Esc closes the card
or window as usual. Under the player: *Playing*, the video's id and *Open on
YouTube ↗*. A video YouTube no longer has is shown as *Not available on YouTube
any more*, and its tile asks nothing. The tiles are:

- in a page's **Relationships** before any button (under a line such as
  *stream video for free*), and in the **URLs** table of a Relationships
  render, under each YouTube link;
- in the sidebar, under **Play on YouTube**;
- after every YouTube link in an **annotation** (the page's own, and the
  Annotation column of reports and annotation search results);
- in a YouTube link's **window**, under its title (the video plays in the
  window);
- in the **Videos** of a Discogs release's or master's window (tile, title
  and length in three columns), and in the **Videos** sub-table of a release
  page on discogs.com;
- in a **Brucebase** show's window: its *Media* section (the show's embedded
  video or playlist) and after every YouTube link of its other sections.

A playlist's tile has a plain frame with *≡ list*. The tile's words never
count for filtering, sorting or the 📊 values. Two settings under 🔎 EXTERNAL
LINK PREVIEWS: *Play YouTube videos in place* (off: no tiles at all) and *Show
the videos' still frames* (off: plain frames, so YouTube is asked for nothing
before you click). Where a site's own rules refuse YouTube's player, the
video opens on YouTube in a new tab instead, and its tiles then say *Opens on
YouTube (new tab)*.

Three more sites are read through their own services instead of the page, at
once and without Tampermonkey asking first:

- **Wikipedia** articles (any language): the article's opening paragraph, its
  short description and picture, and whether it is a *disambiguation page*
  or a link that Wikipedia redirects; the window links its Wikidata item, and
  its *Live page* shows the article without Wikipedia's header and menus. A
  title Wikipedia does not have shows as *404 Not found*.
- **Wikidata** items: the item's name, description and other names, in your
  browser's language and in English, and its Wikipedia articles. An item that
  does not exist says so.
- **Discogs** releases, masters, artists and labels: for a release the
  artist, year, country, format, label and catalogue number, genres and number
  of tracks, with the cover; for an artist or a label its profile, real name,
  members or sublabels. No *Live page* (↗ opens Discogs). A release's card
  adds one line saying what its window holds ("8 tracks · 64 credits · 12
  companies · 12 identifiers · 5 images").

  The **window** (Space) shows what the Discogs page shows, at no extra cost.
  The left column is the information: the title and pictures, the link,
  *Discogs says* and, for a release, the companies, credits, identifiers and
  videos. The right column, the wider one, is the content: the tracklist and
  notes, a master's versions, an artist's discography, a label's releases.
  On a narrow screen the two columns become one, information first. The window
  holds all images (a click opens the artwork viewer, ← → step through them), the
  **Tracklist** with each track's credits (closed at first: *▸ 7 credits*
  opens one track, *Show all track credits* every one) — on a release of
  several discs, or with headings inside a disc, as an outline: a shaded bar
  per disc ("Disc 1 · Volume 1: Live In Europe, 1981 · 13 tracks ·
  1:16:38") and an indented row per heading, each with its tracks and
  running time; a click on either folds it, and the chips above the list
  jump to a disc or a heading. Up to about 40 tracks everything starts open,
  on a bigger release only Disc 1. The card's summary line says how the
  tracks split ("57 tracks on 5 CDs · 6 sections"). Then the **Notes**, and
  for a release also **Companies, etc.**, **Credits** (with the tracks they
  cover), **Barcode and Other Identifiers**, **Videos** (a master shows its
  videos too; each with a *Play here* tile), and how many Discogs
  users have or want it and its data quality. A name credited differently
  from the artist's Discogs name has Discogs' `*`; point at it for the
  Discogs name. Every artist, label and company is a link to its Discogs
  page; a click shows that page in the same window (*Back* returns), and
  Ctrl-click opens it in a new tab. The window's title shows what the link
  is, with its kind's icon (💿 master, 📄 release, 👤 artist, 🏷️ label), and
  after such a click the path, e.g. *💿 Born To Run › 📄 Born To Run*; with
  the path set to kinds, *Discogs master › Discogs release*.
  Each heading opens and closes its section; a closed one
  stays closed in the next Discogs window until the page is reloaded.

  A **master**'s window adds its **Versions**. Discogs lists them 100 at a
  time, so the window asks for the first 100 when it opens and the rest only
  when you press *Load the other …* (it says how many requests that is and
  about how long it takes); *Stop* lets the page under way finish and asks
  nothing more. A bar shows each hundred (hatched: from the cache, green:
  loaded, red: failed, which a button asks again). Filter the versions by
  typing, or by the chips for format, country and decade (their counts cover
  every version, loaded or not), and sort by a column heading. A click on a
  chip shows only that value; **Ctrl-click** (⌘-click on a Mac) adds a value
  or takes it out again, so *Vinyl* and *CD* together show either format.
  Chips of different kinds narrow each other (*Vinyl or CD*, and *UK*); a line
  above the table says what is chosen, and *Clear filters* lifts them all. The master's
  main release and a release this page links are marked. A version's label
  links Discogs' label search for that name (the list of versions names a
  label without saying which one); a click shows that search in the same
  window, Ctrl-click opens it in a new tab. A click on a version
  shows it in the same window, and *Back* returns to the master; a click (or
  **Space**) on its small picture opens the viewer on that version's images
  instead, and a rest on the picture shows them all. A card never
  asks for versions; once a window has, the master's card says how many there
  are.

  An **artist**'s or a **label**'s window shows the profile (with its links;
  *Show it all* for a long one), every image — the ones behind Discogs'
  *More images* too — and, under *Discogs says*, the real name, members,
  groups, aliases and name variations, or the parent label; then the sites,
  and for a label its contact info and its **Sublabels** as a table: 25 a
  page with ‹ › to turn the pages, a filter, and sorting by name or by status
  (active or not). The card shows how many
  images there are and, once a window has read it, how big the discography
  or the label's list is.

  **Sorting a table** in these windows (and a master's versions): a click on
  a heading sorts ascending (▲; *Have* starts with the most, ▼), the
  next click the other way, and a third click goes back to the order Discogs
  lists them in. A heading in that initial order shows a faint ⇅, and its
  hover text says what the next click does.

  On the right, an artist's **Discography** is split as on Discogs: **Releases**,
  **Appearances** (on releases, on tracks), **Unofficial** and **Credits**,
  each a table you can close, sort by a heading and filter (by typing, or
  *Masters* / *Releases*). Discogs lists the discography by role and then by
  year, 100 at a time, so the window asks for the first 100 when it opens and
  the rest on *Load the other …* (Bruce Springsteen: 67 requests, about 2 min
  48 s without a token), and the sections fill in that order: a count that
  reads "so far" is still growing. Discogs gives only the production credits
  (producer, mixer …); *All credits on Discogs* opens the full list there. A
  master's *▸ versions* shows its first versions in place (one request);
  *Open the master here* shows all of them. A table shows 150 rows at first,
  then *Show 500 more* or *Show all*.

  A label's **Releases** can run to hundreds of thousands (Columbia: 396,611,
  almost 4,000 requests), so the window loads 5 pages (500 releases) per
  *Load 5 more pages*, newest or oldest first (another order asks Discogs
  again; each is kept on its own). The filter and the format chips work on
  what is loaded; a click on a chip keeps only that format, Ctrl-click adds
  another, and past ten formats *+N more* shows the rest. A release without a
  picture keeps an empty square, so every row is as high. Every list is kept for 7 days, like the card: a later
  window shows it without asking again (hatched in the bar). Since December
  2026 Discogs' API refuses requests that carry no login, so the script now
  identifies itself with its own Discogs application — Discogs links keep
  working with nothing to set up, one request a second. With your own
  **Discogs personal access token** (⚙️ Settings → 🔎 EXTERNAL LINK PREVIEWS →
  *Discogs personal access token*; on discogs.com: Settings → Developers →
  *Generate new token*) you get your own private budget instead of sharing the
  script's. If you also run majkinetor's Musicbrainz Toolset and set a Discogs
  token there, the switch *Reuse a Discogs token from majkinetor's scripts*
  (on) lets this script reuse it when its own is empty. The token is sent only
  to Discogs, shows as dots in the settings, is never written into a saved
  configuration file, and loading one leaves your token as it is.

  **setlist.fm** (a setlist, an artist's setlists, a venue) is read through
  setlist.fm's own API, which needs a free key of your own: ⚙️ Settings → 🔎
  EXTERNAL LINK PREVIEWS → *setlist.fm API key* (on setlist.fm: Settings →
  API). With it, a setlist's card says where and when, the tour and how many
  songs; its window lists every song by set (the encore too), each cover's
  original artist, guests, songs from tape, the show's notes, and the
  venue's city with a map link. Every artist in it — the show's own, a
  cover's, a guest — comes twice: MusicBrainz's small artist icon in front
  opens the artist on MusicBrainz (its card when you point at it, its
  window on a click), and the name opens the artist's setlists on
  setlist.fm, both in the same window. An artist's or a venue's
  window lists their setlists 20 at a time (*Load 20 more*), with a filter.
  *Load all N* reads the rest, one page a second, and says how many
  requests that takes and about how long; *Load all with set times* reads
  their set times too (see below), which takes longer. While it runs, the
  bar fills, the counts say how many are loaded, how many are left and
  about how long it still takes, and *Stop* ends it after the page under
  way. Pages already read are kept, so the next *Load all* only reads what
  is missing. setlist.fm allows a key 1,440 API requests a day; the window
  counts the requests this script made today (from midnight UTC) and, before
  a run that would need more than are left, says so and offers to load as
  many as are left instead. In an artist's window, *On MusicBrainz* opens
  that artist's MusicBrainz window here.
  On the left, *In the loaded setlists* has small tables of the artists and
  tours (a venue's) or the tours and venues (an artist's), most setlists
  first, which you can sort and filter. Click a number to keep the Setlists
  table to that artist, tour or venue (together with the text filter); click
  it again, or the ✕ of the *Only …* label, to see them all. A tour is a link
  to setlist.fm's search for that artist's tour; in the window it opens that
  tour's setlists. The links in it open in the same window (*Back* returns).
  A link to setlist.fm's own search for an artist's setlists
  (setlist.fm/search?artist=…) has its card and window even without a key:
  they are read from that search page. setlist.fm answers such a search
  only when the request carries your browser's setlist.fm cookies (its
  browser check), so on setlist.fm the page is read as the page itself reads
  it, and elsewhere with your setlist.fm cookies. In a setlist's window each song has a
  **▶**, as on setlist.fm: a click finds the song on YouTube (its search for
  the artist and the song, the first video) and plays it in the window,
  above the setlist; a second click stops it. A song YouTube finds nothing
  for is marked, and its next click opens YouTube's search in a new tab.

  **Set times** are not in setlist.fm's API, so the window reads them from
  setlist.fm's own pages, without your key and only once the window is open
  (never for the card): two pages for every 20 setlists, at most one a
  second. After *Load all* (without set times) the rows past the first ones
  show "·" in Set times; *Read set times for the other N* reads them. The Setlists table then has a *Set times* column (doors, and the
  show from start to end), and a setlist's window lists Doors, Scheduled,
  Start and End with setlist.fm's own durations, all on a 24-hour clock. "…"
  means the page is still being read, "?" that it could not be (*⟳ Try
  again*), "—" that setlist.fm has no times for that show. A venue's window
  also shows what its page adds to the API: the address, when it opened (or
  was open), other names, its web links and the attendances.
  Without a key, setlist.fm links keep the plain web-page card.

  **Which credential a site is using.** The ☰ SAED hover card shows, for each
  site that needs one, which credential it is using right now — Discogs (your
  own token, a token shared from majkinetor's scripts, or the script's own
  application) and setlist.fm (your own key, or none) — and the 🧾 Activity log
  notes it once for each site when the page loads, so you can open the log and
  read it there too. Only ever which credential, never its value.

  A **Wikidata** item's window shows its statements (born, place of birth,
  occupation, genres, instruments, labels, awards …; the others folded under
  *More statements*), its picture, all its identifiers in three groups that
  fold — *Music* first, then *Libraries and authority files* and *Other* —
  each a link (a MusicBrainz identifier opens its window), with a filter, and
  its Wikipedia articles. *Language* switches the names to another language.
  A **Wikipedia** article's window shows its infobox, its opening paragraphs,
  the other languages it is written in, and its sections: a click reads one
  into the window (once, then kept), a second click folds it. Tables and
  pictures inside the text are left out (a link shows a table on Wikipedia).
  The card of both stays as quick as before; only the window asks for more.
  Links inside these windows open in the same window too.

  In the window of a **MusicBrainz** artist, place, label, event or any other
  entity, a link to another site — Wikipedia, Wikidata, Discogs, YouTube,
  setlist.fm or any other page — opens in the same window, with *Back*;
  Ctrl-click opens it in a new tab instead.

  On discogs.com, a **MusicBrainz link inside the window** (a label's or an
  artist's site, a link in a release's notes) shows MusicBrainz's own card
  on a hover and opens in the same window on a click (*Back* returns);
  Ctrl-click opens musicbrainz.org in a new tab. A MusicBrainz label's card
  and window show when it was founded and ended, its label code, rating, IPI
  and ISNI (in the window a link to its record on isni.org, as an artist's),
  and the window also lists its people, places and series (up to
  12 of each kind, then "+N more"). While these previews are on, Discogs'
  own hover box on an artist name stays away, so the two never overlap.

  Typing in a window's filter (a master's versions, a discography, a label's
  releases or sublabels) marks what it matched in every row it keeps, in the
  colours of the tables' filter highlight.
- A Discogs **edit history** of a release, master, artist or label (a link to
  its history page, `discogs.com/release/…/history`, or **✎ Editing history**
  — or **H** — in that entity's Discogs window; there is no ▾ for Discogs):
  the card shows the last change, how many
  changes there were and the data quality; the window lists every change —
  date, user, what it was (*Submit Release*, *Edit Release*, *Images*,
  *Merge Pending*, a comment …), the note, and **View changes** (an image
  change: its *Images* link) — with the kinds as a filter and *Newest first* /
  *Oldest first*. Below, the **latest change** as Discogs shows it: old and new
  side by side, the changes marked (removed, changed, added): only the parts
  that changed, or *The whole release*. *View changes* on another change shows
  that one there instead (*Change · revision 8 → 10*: Discogs compares with
  the last revision that changed something), one request the first time;
  *Back to the latest change* returns. The history page is read only when
  you press Space, never on a hover. On discogs.com it is read with your own
  Discogs session; from MusicBrainz it is asked like any other site, and if
  Discogs answers with its browser check, the window says so — ↗ opens the
  page. A long history spans pages of about 50 changes: the window shows the
  newest and says so (*Page 3 of 3 shown (the newest)*); **Load the 2 earlier
  pages** reads the others one request at a time (**Stop** ends it; a page
  that failed can be tried again), and they join the same list, the filter
  and *Oldest first* included.
- A Discogs release's **Images** and **Image history** (`discogs.com/release/…/images`
  and `…/images/update`, Discogs' image editor): the window lists every image
  — Image history as one table (#, the image, Primary or Secondary, who
  uploaded it, when — the full time and "18 years ago" on hover —, its own
  width × height and its file size, every column sortable), Images as a
  gallery with each image's size and uploader under it and, on the left, the
  uploaders with how many images each and in which years; a click opens the
  artwork viewer. It reads Discogs' API and the image editor, two requests,
  only when you press Space. The image editor's data comes only with your
  Discogs login, so it is read **with your Discogs session**, also from
  MusicBrainz (the one preview that sends your cookies, to discogs.com only;
  every other one goes without them). Signed out, the window still lists the
  images and their types from the API, says why the rest is missing, and
  marks the size as the one Discogs serves (at most 600 px), not the image's
  own.
- A Discogs release's **image revisions** (`…/images/history?rev=N`, the
  "Images" links in its edit history): the window lists every revision that
  changed the images, newest first, with who, when and the note. The one the
  link points to is highlighted, with its images and what changed since the
  revision before (**+ added**, **moved**, **→ primary**, removed images
  greyed). Any other revision shows its images when you open it; **Load the
  N other revisions** reads them all, one request each. Read with your
  Discogs session, only when you press Space.
- A Discogs **user** (`discogs.com/user/…`): the card shows their public
  profile — name, location, member since, contributor rank, releases
  contributed, pending submissions, collection and wantlist sizes; the window
  adds their **Recent activity** (read from their page, only when you press
  Space; from MusicBrainz it may meet Discogs' browser check) on the right,
  and their pages on Discogs on the left.
- A Discogs **search** (`discogs.com/search/?q=…`, e.g. a label cell's link
  on the Discogs pages, or a search by style, genre, format, country, year
  or decade): how many results; the window lists them on the right, 25 at a
  time (*Load 25 more*, one request each), each a link. What the API cannot
  ask is named in the card. No token needed.
- A Discogs user's **submissions**, **contributions**, **collection** or
  **wantlist**, or a **seller's shop** (`/seller/<name>/profile`): the card
  shows how many entries and the newest three (a shop also the seller's
  rating and where it ships from); the window lists them 25 at a time in a
  table you can filter and sort (*Load 25 more*), with the user's other
  lists on the left. One request each, no token needed. A user's window
  opens these lists in place too.
- A Discogs **listing** (`/sell/item/<id>`, `/shop/item/<id>`, e.g. a shop's
  Item column): the card shows the release, the price as listed, the
  conditions and the seller with their rating; the window adds where it
  ships from, the comments and when it was listed, and the release's
  tracklist, credits and images (one request more). The release and the
  seller's shop open in the same window.
- A **support.discogs.com** guideline (e.g. "RSG §6.12.2" in a history note):
  the article from Discogs' help centre, scrolled to the section the link
  names and marked; a link to another section of it scrolls there.

In a Discogs window **every link opens in the same window**: a release,
master, artist or label, a user, a search, a guideline, or another site.
**← Back** (Backspace, Alt+←) returns to what it showed before; Ctrl/⌘-click
opens a new tab instead. Resting on a link shows its card and names it on the
window's bottom line, as in a MusicBrainz window (see *Rest the pointer on
something inside the window* above).

Links to the four **Springsteen sites** the script supports get the same card
those sites' own lists show (no setting of those sites is needed here): a
springsteenlyrics.com bootleg, collection item or song, a jungleland.it
artwork page, a brucespringsteen.it record, a Brucebase song — with its
tracklist, fields, scans and notes, and its *Live page* trimmed as on the
site. They load on a hover from the first time, without Tampermonkey asking.
springsteenlyrics.com's **old addresses**, which many work annotations still
carry (`/lyrics/b/backstreets.php`, `/collection/moreinfo.php?item=5027`),
answer "not found" today. The card reads the page at its current address
instead (`lyrics.php?song=backstreets`, `collection.php?item=5027`), and its
first line, **Old address**, names that address. To find such links and
correct them, see the ⚠️ *Old springsteenlyrics.com address in the
annotation* WARNING on an annotation search or an annotation report.
A **Brucebase date** link (the "reviews:" link of many events,
`brucebase.wikidot.com/2025#261025`, also with a letter for one of several
shows of a date, `…/1985#310385b`, and on the early years' page
`…/1949-64#230949`) shows that one show of the year page:
venue and date, the setlist (a soundcheck as its own group, and the year
page's note on it, "Incomplete setlist.", on a line under the songs), the
people, the notes (the entry's description, as the year page writes it),
and a link to the gig page; its *Live page* is the year page, scrolled to
the show and marked
before the year's pictures have loaded, and scrolled to it again once they
have (unless you have scrolled the page yourself by then). One
request reads the whole year, so other dates of that year then cost nothing —
but Brucebase is slow, and that first request can take several seconds. A
date the year page has no show for, or a show that did not take place, says
so. On Brucebase itself such links preview too (an event's *Info & Setlist*,
a release's "recorded July 6, 1981"); clicking one still goes to the year
page as before. The window shows the year page's icons for the show (Photo,
Setlist, Video, …), each with its name.

In a **Brucebase window** (a venue, a person, a show, a song — on Brucebase
or from another site) every link opens in the same window too, like in a
MusicBrainz window: a venue's *Source: Wikipedia* shows the article there.
**← Back** returns; Ctrl/⌘-click opens a new tab instead.

**On the Springsteen sites themselves** (springsteenlyrics.com, Brucebase,
jungleland.it, brucespringsteen.it, each with its own support switched on),
the same setting previews their links to other sites: in a list's table, in
springsteenlyrics.com's page text and in Brucebase's wiki text — a Brucebase
link on springsteenlyrics.com gets Brucebase's own card. The sites' share
buttons, menus and footers do not, and neither do their links to their own
pages (those keep the site's own detail-page preview). There is nothing
from MusicBrainz in these cards: no "MusicBrainz knows this URL".

**What it sends.** A card asks the linked site for the page, once, and only if
the pointer is still on the link when its turn comes (one request a second per
site). The request carries **none of your cookies**, so the card shows the
page everyone sees (logged in somewhere, you would see more there). The site
learns that someone looked at the page, as with any visit. Pictures in the card
and the Live page load from the site as on any web page.

**The first time a site is asked, Tampermonkey asks you** whether the script may
contact it. So that this never pops up while you just move the mouse, a site
the script has never contacted is **loaded only when you press Space** (or tap
the link on a touch screen): its card says *not contacted yet* until then.
Once a site has answered, its links load on hover like any other.

What it got is kept in this browser for a week (*Keep external answers for
(hours)*); the card's foot says *fetched now* or *saved 3 days ago*. A dead
link, a browser check or a file is remembered only until you reload the page.
A card that could not reach the site says why — hover again to retry. If you
told Tampermonkey not to let the script contact a site, the window says so;
change it in Tampermonkey's settings for this script.

Not previewed: links to MusicBrainz itself (its pages have their own cards),
the artwork archives, links around a picture (the Relationships column's
icons excepted), and share buttons. The other MetaBrainz sites (BookBrainz,
ListenBrainz, CritiqueBrainz, MetaBrainz) are previewed like any other site.

</details>

<details>
<summary>springsteenlyrics.com collection, bootleg and lyrics lists, item and song pages</summary>

Not a MusicBrainz page at all, and **on unless you switch it off**: ⚙️ Settings →
*🎸 springsteenlyrics.com* → *Enable on springsteenlyrics.com collection and
bootleg lists*. Settings are shared, so you can switch it off or on from a MusicBrainz
page or from the Tampermonkey menu on springsteenlyrics.com itself. While it is
off, the script leaves that site's pages untouched.

Once on, every **collection list** (`collection.php?cmd=list…`, any
category), the collection's **entry page** (`collection.php`, "Latest
additions"), every **bootleg list** (`bootlegs.php?cmd=list…`) and the **CD
and vinyl bootleg list** (`brucelegs.php?cmd=list…`) — with any format,
country, date, title, letter, label or other filter you picked on the site —
gets a heading with the usual toolbar and one action button: **Items** on a
collection list or the entry page, **Bootlegs** on either bootleg list. Pressing it
fetches every page of that list (100 items each), turns the item cards into
one table, and gives you the usual filters, sorting, column controls, export
and Save/Load. The **Title** column writes the titles the MusicBrainz way
("Live At The Matrix" reads "Live at the Matrix", see *Titles in MusicBrainz
style* further down).

The entry page holds the whole collection (over 5000 items in more than 50
pages), so the usual "many pages" and "many rows" questions come up before it
loads everything.

When the table is wider than the window, **Title** stays in view as the
sticky column, and — with *Enable Sticky Page Headers* (📌 Table stickiness,
on by default) — everything above the table stays where it is while you
scroll sideways: the site's header and breadcrumb, the toolbar, the category
and filter buttons and the list's heading bar.

**A compact category and filter bar** (on by default): ⚙️ Settings → *🎸
springsteenlyrics.com* → *Compact category and filter bar on
springsteenlyrics.com lists*. On a collection list the site's rows of
category, format, country, album, year and copies buttons become one row of
pull-down menus above the list: *Category: Official Albums ▾*, *Format: Any
▾*, and so on. On a bootleg list the category buttons become a *Category* menu,
and the four search forms become one search box (see below).

The bar also works on the **bootleg main page** (`bootlegs.php`), which lists
no items itself. There it offers *Category: Choose a list ▾*, with the era
timeline, plus the search box and *Recent*. The page has nothing to load, so
it gets no action button, and the toolbar keeps only ⚙️ and ❓. With the bar
switched off, the script leaves that page alone.

- Each menu offers exactly what that page's own buttons offer, and the current
  choice has a ✓. The Category menu is grouped (Audio, Video and Print &
  memorabilia for the collection; Live shows, Other audio and Video for the
  bootlegs).
- The Category menu shows each category's **exact number of items** once you
  have opened that list with the bar on. It is read from the list's own
  "Showing items … of N" line and kept from then on. A category you have not
  opened yet shows no number; nothing is estimated.
- On a bootleg list the Category menu starts with a **timeline of the
  live-show eras** from 1967 on. Each bar spans its era's years, and its height
  shows how many recordings there are per year. An era you have not opened yet
  is drawn dashed with a "?". The current era is outlined, and clicking a bar
  opens that era.
- Long menus (Category, Country, Album) have a search box: type part of a
  name, then Enter to go to the first match. The arrow keys move through the
  list, and Escape closes it.
- **Filters combine.** Choosing a country keeps the format you already chose,
  and choosing another format replaces it. Every choice starts again at the
  first page of the list. Changing the category keeps your filters, except the
  album, which only belongs to *Official Albums*.
- *Year* offers a from/to pair of years instead of the site's slider; press
  *Apply*.
- Each filter in use is shown as a chip after the menus. Its **×** removes just
  that filter; *Clear all* removes them all.

**The bootleg search box** stands in for the site's four forms (date, title,
version, public info). The site searches one of them at a time, so the box
does too. Pick the field with *Auto · Date · Title · Version · Public info*,
type, and press Enter or *Search*.

- *Auto* searches the date when what you typed is one, and titles otherwise.
- Dates can be typed as `1975-08-15`, `15 Aug 1975`, `15 August 1975`,
  `Aug 15, 1975` or `15.08.1975`. Slash dates such as `08/09/1975` are not read
  as dates, because they mean different days in the US and in Europe.
- A day that does not exist (`1975-02-30`) is pointed out, and *Search* stays
  off.
- The site finds **full dates only**: a month or a year (`1975-08`, `Aug 1975`,
  `1975`) finds nothing there. The box says so and offers the era list that
  covers it, where you can filter the *First date* column once the table is
  loaded, or a title search for what you typed instead.
- On a search's result page the box shows that search, so you can refine it.
- *Recent* lists your last eight searches, newest first, wherever you started
  them, including the site's own forms. *Forget these searches* empties it.

**The Format menu is also the formats guide.** Its entries are grouped into
Audio, Video and Print, and each has a second line with the guide's
abbreviation and meaning, e.g. *Cassette tape*, then *MC · Music Cassette
tape*. The search box matches those lines too, so typing `mc` finds the
cassette. Formats the site's own guide leaves out (Flexi-disc, NT Cassette,
Betamax, Betacam SP, U-matic, Blu-ray-R, Print) are explained as well, marked
*(not in the site's guide)*. The site's "Formats guide" panel is hidden along
with the format buttons.

**Once the table is loaded**, *Country*, *Year*, *Copies* and *Format* filter
the **loaded table** instead of reloading the page. They work like that
column's 📊 pick: the table narrows at once, and the chip is marked 📊. The
chip's **×** (or the column's own ✕) removes just that filter, and with only
table filters active, *Clear all* clears them in place.

- *Format* files an item under its **first** medium, as the site does:
  "CD + 2xDVD" counts as a CD, and "VHS + CD" as a VHS.
- *Album* and *Category* still open another list. Each menu says at the top
  which kind it is.
- A filter that the list was fetched with (for example *Country: USA* in the
  address) can only be changed by reloading, because the table holds nothing
  else.

The site's own buttons and forms are only hidden, so switching the setting off
brings them back. A choice that opens another list is an ordinary link:
middle-click opens it in a new tab, and with a table loaded you are asked
first, as usual.

The columns come from what each card shows — no item page is opened:

- **Collection:** Cover, Title, Version, Label, Cat. no., Format, Country,
  Release date, Original year, Copies. The site's *Label (Cat #)* and *Release
  date (Original year)* are split in two. *Copies* is 1 unless the card says
  "I have N copies". Hovering a *Format* cell explains each medium in it from
  the formats guide (e.g. "4xCD + 2xBlu-ray": CD ×4 and Blu-ray ×2), and names
  the format the site files the item under, which is its first medium.
- **Bootlegs:** Cover, Title, Label, Date, First date, Show, Location, Format,
  Duration, Lossy, Artwork, Info file, then DD, MM, YYYY, Day, Month and Place,
  Locality, Region, Country. *Date* is the site's own text ("16-17 Sep 1967",
  "16 Sep 1967, 30 Sep 1967", …); *First date* is the first of those dates as
  `1967-09-16`, so sorting it is chronological. *Show* holds the note in
  brackets after a date ("early show", "soundcheck"). *Duration* sorts as a
  time, and an unknown one (the site's "–") shows as `?:??` and stays last.
  *Lossy*, *Artwork* and *Info file* read "yes" when the card carries that note.
  - **DD … Month** split *First date* into day, month, year, weekday and
    month name: the same columns MusicBrainz event pages get. A list with a
    year only fills YYYY alone.
  - **Place … Country** split *Location* the way MusicBrainz event pages
    split theirs: "Paramount Theatre, Asbury Park, NJ" gives Paramount
    Theatre / Asbury Park / NJ / United States. The site writes no country
    after a US state or Canadian province, so it is filled in, and "USA" is
    written as United States, so one country has one value to filter on.
    Region holds a state or province only. A bootleg of several shows gets
    one line per show in each of the four columns, in the same order.
- **CD and vinyl bootlegs:** Cover, Title, Version, Label, Cat. no., Date,
  First date, Show, Location, Format, then the same DD … Month and Place …
  Country columns as the bootleg lists. *Version* is the pressing ("Limited
  Edition #200 copies numbered - Picture Disc"). The site's year spans
  ("1981 / 1984") start *First date* at their first year. A location that
  is only a description ("Various Location", "Studio / Live") stays whole in
  *Place* and leaves the other three empty. A note such as "(Early Show)" at
  the end of the location goes to *Show*. Every card says "PDF available"
  and "artwork available", so those notes get no column.

**The lyrics index** (`lyrics.php`, or any of its "Lyrics starting with"
pages) gets one button, **Lyrics**. The site lists its songs one first letter
per page. Pressing it fetches every letter, whichever page you start on, and
turns the over 3,500 song lines into one table:

- **Title** links to the song's lyrics page, written the MusicBrainz way
  ("BABY I'M SO COLD" reads "Baby I’m So Cold"). **Lyrics** is ✓ when that page
  has lyrics, and ✗ when the site's plain icon says it has none.
- **🖼 after a title** stands for the pictures on the song's page: the covers
  of the albums the song is on and, now and then, a hand-written sheet. It is
  dashed until that page has been read, then shows how many pictures there
  are, or disappears when there are none. Point at it for a card with them (a
  single picture large); click it for the artwork viewer (Ctrl/⌘-click: the
  song's page). The page is read on that first hover or click only, one
  request for that row, kept 30 days and shared with the song preview; songs
  read before show their count as soon as the table is there. It follows
  ⚙️ Settings → 🎸 springsteenlyrics.com → *Cover column: every image of an
  item on hover*.
- **Version** is the site's text in brackets, as written ("Live 30 Sep 1987
  version", "Original Roy Orbison version"). It is also read into:
  - **Type:** Live, Soundcheck, Original, Cover, Album, Other artist album,
    Official studio, Unofficial studio, Studio, Demo, Rehearsal, Outtake,
    Handwritten, Draft, Version or Other, and empty when there is no bracket.
    Filter or pick one from its 📊 list, e.g. only the Live versions.
  - **Artist:** the other artist, for "Original Roy Orbison version" or
    "Patti Scialfa's album version".
  - **Date:** any date in the text, as `1987-09-30`. A month or a year alone
    stays as `1987-09` or `1987`.
  - **Show:** the note in brackets of a live version, such as "early show".
  - **No.:** the number of "version 2", "#3" or "take #1".
- **Letter** is the first-letter page the song came from.
- **DD, MM, YYYY, Day, Month** split *Date*, the same as on the bootleg
  lists.

While loading, the progress line names the letter it is on ("Loading H (9
of 32)"). If one letter fails to load, the red 🔄 part's "↻ Load the missing
page" carries on from that letter.

Title links to the item's own page on springsteenlyrics.com; following it
asks first, as leaving any consolidated table does. To see what that page
adds without leaving the table, switch on the preview: see *Previewing the
detail pages* under [Page-specific behaviour](#page-specific-behaviour).

**Pointing at a cover** (collection, latest additions, bootlegs, CD and
vinyl bootlegs) shows a card with the cover — starred — and every artwork
scan of that item, as the Cover Art column does on MusicBrainz: Space shows
every image when there are more than fit, Shift draws them bigger. The scans
are on the item's own page, so the first time that page is read: one request
for that row only, kept 30 days and shared with the preview above (a later
click or preview costs nothing). Moving on before its turn asks nothing, and
a bootleg the list marks as having no artwork ("Cover only") is never asked.
**A click on a cover** opens the artwork viewer on those images: ← → step
through them, Shift+← → through the rows the filter left, and *Item page*
opens the item's page. Ctrl/⌘-click (or a middle click) opens the item page
in a new tab, as before. Switch the card off with ⚙️ Settings → 🎸
springsteenlyrics.com → *Cover column: every image of an item on hover*; the
click opens the viewer either way.

**Logged in on springsteenlyrics.com**, the lists show what the site shows
you there: the collection gets **MusicBrainz**, **Good scans** and **Kept in**
(Switzerland, Lebanon, … — one column for every "In …" icon), the bootleg
lists a **MusicBrainz** column. They come from the cards themselves, so they
cost nothing extra; logged out, the tables are as before. The MusicBrainz cell
(and the site's own MusicBrainz icon) shows MusicBrainz's card on hover and
opens in the window on Space. On the bootleg lists, **Info file** links the
bootleg's original info file: its card names the file, and Space reads it into
the window. The CD and vinyl bootleg list has **PDF** (a link to the item
page, where the PDFs are) and **Artwork**. Logged in, the collection and
bootleg lists also get **ID**, the item's number on the site (linked to the
item, with the site's edit pencil), sorted as a number.

On the CD and vinyl bootleg list, **Label** links the label's own list on
the site, and resting on it shows a card: how many CD and vinyl bootlegs
the label has, the first of them and their covers; in its window every item
links its page, with its own preview. The item page's
*Release* card links it the same way. (The collection and bootleg lists
have no label pages on the site.)

**An item's own page** (`collection.php?item=…`, `bootlegs.php?item=…`,
`brucelegs.php?item=…`) gets one button, **Tracklist**: the tracklist from the
page itself, no request, one table per disc or record (a vinyl's sides A and B
make Record 1). Bootlegs get **Take** ("#2") and **Note** ("partial")
columns, the CD and vinyl bootlegs **Version** ("V1"), **Note** and
**Length**, various-artists albums an **Artist** column. A box set whose
page lists its records without their tracklists (Record 1: "Greetings From
Asbury Park N.J.", then its pressing, catalogue number and sleeve) gets one
**Contents** table instead, a row per record; its preview counts the records
and lists them. Above the tables:
the item's facts (or, for a bootleg, the show and the recording), the runout
etchings, its files, the notes, and its scans or artwork in one section, with
the site's captions, opening in the artwork viewer. It works like a release's
Cover art: chips by kind (Scan; a bootleg's artwork by what its caption names:
Front, Back, Booklet, Medium for the disc, its label or runout, else Artwork)
and Grid / By type. As on a release page, the Medium pictures also show as
small thumbs in the record's or disc's heading (a click opens them in the
viewer). An item with
several copies gets a chip per copy and **By copy** instead, and the viewer
steps through every copy's scans; a copy the site has no scans of yet shows
as a dashed box with the site's own words. **Original info
file** starts closed and is read only when you open it. Resting on a picture
shows it large; hold Shift for larger, and a click or Space opens the
artwork viewer (on every non-MusicBrainz detail page). Logged in, a **Your
collection** card shows the MusicBrainz link, Good scans, Kept in, the item
number and the site's edit link, and **Private info** is shown, closed — it
never appears in a preview. A CD or vinyl bootleg whose page lists several versions (pressings) also
gets **All versions**: every one of them, this one included, as one table with
the list's columns, to compare them side by side.

**A song's own page** (`lyrics.php?song=…`, one per version of the song, or
`lyrics.php?item=N` by its number) gets **Song**: everything the page lists,
as tables, with no request. Each edition of the song's releases becomes a
table (*Born To Run · vinyl edition*, *… · CD edition · Disc 1*; a vinyl's
sides make records). Then **Other official releases** (artist, title,
format, label, catalogue number, country, year, note, tracks), **Live
releases** (date, show, the release, its kind, the year it came out, and
this song's page of that show when the site has one), **Covers** (logged
in, with an **Item** column linking the cover release and its edit page),
**Appearance in movies**, and **Available versions** with the lyrics
index's columns. The page's own version is marked ● wherever it appears.
Above the tables: the lyrics, the page's texts (each closed; **Request**
without the site's contact form), **Details** (the version and, logged in,
its number and edit link; for a live version the venue, place and tour,
read from the page's text, and the release it came out on; the studio
recording; what the page lists), the pictures, and logged in **Private
Info**, closed, never in a preview. **All versions** shows the versions
alone, as one table.

**Songs in the tracklists.** In an item's tracklist — already on the item's
page as the site shows it, before any button —, its preview window and a
song page's edition tables, each song links its page in the lyrics index. Only songs the site has a page for are linked — the script carries
the site's list of songs — so another artist's song, an "Intro" or a
Castiles cover stays plain text. A title written differently from the
song's page ("4TH OF JULY, ASBURY PARK (SANDY)", "ROSALITA (COME OUT
TONIGHT)", "(GET YOUR KICKS ON) ROUTE 66") is still found, and a medley
("THUNDER ROAD / BADLANDS") links each of its songs, and "X aka Y" links
the song by either name. On a song page, the site's own links stay as they
are.

On a **bootleg of one show**, the title links the song's main page, and a
*this show* mark after it links the site's page of that very performance
when there is one — for example the 5 Feb 2014 Perth bootleg's E Street
Shuffle mark opens `theestreetshuffle_2014-02-05`. Each has its own
preview. To know which performances have a page, the
script reads the lyrics index once (its 32 letter pages, about one a
second) and keeps it 30 days; opening the lyrics index with *Show all
lyrics* keeps it current at no cost.

Before each song, a **MusicBrainz work icon** links its work; resting the
pointer on it shows MusicBrainz's card of the work, as for any MusicBrainz
link on the site. A solid icon means the work's annotation on MusicBrainz links
this song's page, or, logged in, that the item's MusicBrainz release (the
link on your card) has it. A dashed icon was matched by title only.
Several icons with a count: several works have this title — each icon is
one of them. A song the site has no page for ("Circus Song") still gets its
icon when MusicBrainz knows the work by that name or alias. The icons also
appear in an item's preview window, there read when you open the window. To match, the script reads Bruce Springsteen's works from
MusicBrainz once (16 requests, about 18 seconds; the icons show faded
pulsing meanwhile) and keeps them 30 days. The cells' text, the filters and the
sorting are unchanged by all of this. Each part has its own switch under
⚙️ Settings → 🎸 springsteenlyrics.com: *Tracklists: link each song to its
page*, *… link a bootleg's songs to the version of that show* and *…
MusicBrainz work glyph before each song*.

</details>

<details>
<summary>jungleland.it bootleg artwork list</summary>

Not a MusicBrainz page either, and **on unless you switch it off**: ⚙️ Settings
→ *🌴 jungleland.it* → *Enable on the jungleland.it bootleg artwork list*.
Settings are shared, so you can switch it off or on from a MusicBrainz page or from
the Tampermonkey menu on jungleland.it itself. While it is off, the script
leaves that site's pages untouched.

It works on the list page **opened in its own tab**:
`https://www.jungleland.it/html/list.htm`. On the site's usual two-frame view
(`artwork.htm`), the list is the narrow left frame, and the script leaves it
as it is. To use the script, open the list address above on its own.

Once on, the page gets a heading with the usual toolbar and one action
button, **Bootlegs**. Pressing it turns the whole list into one table with
these columns:

- **Art:** the bootleg's artwork. It starts as a dashed tile: the scans are
  on the bootleg's artwork page, and nothing is read until you ask. **Point
  at the tile** and a card shows every scan, typed the MusicBrainz way —
  *Front* (starred), *Back*, *Medium* for a CD ("CD 1"), *Booklet* ("page
  1") — after one request for that row (moving on before its turn asks
  nothing). The tile then shows the front scan and the number of scans, or
  "no scans". **Click it** for the artwork viewer on those scans (← → step
  through them, Shift+← → through the rows the filter left, *Entry page*
  opens the page); Ctrl/⌘-click opens the artwork page in a new tab. Pages
  read once are kept for half a year, so after a reload the rows you have
  looked at show their picture at once, with no request. Sorting by Art puts
  the rows with a picture first. Switch the card off with ⚙️ Settings → *🌴
  jungleland.it* → *Art column: every scan of an entry on hover*; the click
  opens the viewer either way.
- **Title:** the bootleg's title, without the date the site appends to it,
  written the MusicBrainz way (see *Titles in MusicBrainz style* below). It
  links to that bootleg's artwork page, which opens in a new tab.
- **Date:** that date as `1975-08-15`, so sorting it is chronological. It is
  empty for the undated entries the site files under "Others".
- **Year:** the date's year. Filter or pick from its 📊 list to see one year,
  which is the job the site's "Choose the year" menu did. That menu is hidden
  once the table is there.
- **Version:** which issue of that show the entry is: 1 for the first, 2
  for the site's "(Version 2)", and so on. It is read from the entry's
  link, so it is right even where the site has cut a long title off before
  its "(Version N)". Sort by it, or pick *1* from its 📊 list to see one
  entry per show.
- **DD, MM, YYYY, Day, Month:** the Date split into its parts, the same
  columns MusicBrainz event pages get, with the weekday and the month's
  name. Use them to find, say, every show on a Saturday, or every August
  show across the years. They are empty where Date is empty. On dated rows
  YYYY repeats Year; Year alone also carries the year heading of an entry
  the site files there without a date.

The list holds over 6,000 bootlegs, more than the default *Large Dataset
Threshold* (5000 rows), so the "many rows" question comes up before the table
is shown.
Everything is on that one page; nothing is fetched unless you point at or
click an Art tile, or switch on the preview of the artwork pages (see
*Previewing the detail pages* under [Page-specific behaviour](#page-specific-behaviour)).
The Art column and the preview read the same page, once.

</details>

<details>
<summary>brucespringsteen.it record database</summary>

Not a MusicBrainz page either, and **on unless you switch it off**: ⚙️ Settings
→ *💿 brucespringsteen.it* → *Enable on the brucespringsteen.it record
database*. Settings are shared, so you can switch it off or on from a MusicBrainz
page or from the Tampermonkey menu on brucespringsteen.it itself. While it is
off, the script leaves that site's pages untouched.

It works on the record list **opened in its own tab**. On the site's usual
two-frame view (`Blegsdx.htm`), the list is the narrow left frame, and the
script leaves it as it is (a record's own page in the right frame is
different, see below). To use the script on the list, open one of these
addresses on its own. They are the two lists with every format ticked:

- Unofficial:
  `https://www.brucespringsteen.it/DB/records.aspx?tipe=-1,0,1,2,3,4,5,6,7,8,9,10,11&sort=0&addon=0`
- Official:
  `https://www.brucespringsteen.it/DB/records.aspx?tipe=-2,0,1,2,3,4,5,6,7,8,9,10,11&sort=0&addon=0`

Any other `records.aspx` list works too. The page gets a heading with the
usual toolbar and two buttons, **Unofficial** and **Official**, and every
format box of the site's own filter is ticked. Each button loads **every**
record of its kind, all formats, whatever the page itself was showing, and
turns them into one table:

- **Unofficial:** Photo, Title, Matrix, Format, Label, Code, Notes.
- **Official:** Photo, Title, Catalogue, Format, Country, Promo, Code, Notes.
  *Promo* reads "yes" for a promo.

*Photo* is the record's photo, read from its detail page when you ask. It
starts as a dashed tile; **point at it** and, after one request for that
row, the card shows the photo large and the tile becomes the photo, or "no
photo" — many records have none, and a photo the site hides as missing
counts as none. **Click it** for the artwork viewer (*Record page* opens the
page); Ctrl/⌘-click opens the detail page in a new tab. Pages read once are
kept for half a year, so after a reload the records you have looked at show
their photo at once. Sorting by Photo puts the records with a photo first.
Switch the card off with ⚙️ Settings → *💿 brucespringsteen.it* → *Photo
column: the record's photo on hover*; the click opens the viewer either way.

*Format* is the site's own text ("2 CD-R", "1 7 in."). *Notes* is the italic
line some records carry ("Picture disc", "Lower 'Bruce Springsteen' - Little
Steven Mix"). The title, written the MusicBrainz way ("BOSS AT HIS BEST (THE)" reads "The
Boss at His Best", see *Titles in MusicBrainz style* below), links to the
record's detail page, which opens in a new tab. With the preview on, resting the pointer on a title shows the
record's tracklist and the shows its tracks come from (see
*Previewing the detail pages* under [Page-specific behaviour](#page-specific-behaviour)).

To switch from one kind to the other, press the other button. The page
reloads first, as it does whenever a second list is loaded, and then runs
that button by itself.

**A record's own page** (`DB/detrec.aspx?code=…`) has one button, **Show
the tracklist**. It works in the page's own tab and in the site's two-frame
view, in the wide right-hand frame where the site shows the record you click
in its list. It makes no request: everything comes from the page itself.
The tracklist becomes one table per record or disc, as MusicBrainz shows a
release. A vinyl box whose positions count sides (All Those Years, 10 LP:
sides 1–20) gets "Record 1 (sides 1 + 2)" … "Record 10"; a 7″ single is
"Record 1 (sides A + B)"; CDs are "Disc 1", "Disc 2", …. The columns:

- **Pos**, the site's own position ("3/2").
- **Title**, the song, linked to its page on the site.
- **Date**, **Show** and **Country**, split out of the site's "From"
  ("Manchester,Evening News Arena(GB) 02-May-1999/1" gives 1999-05-02,
  Manchester, Evening News Arena, GB). Show links the show's page. A row
  the site marks with " (same as above) gets the show of the row above.
- **Notes**, and **Ver**, the site's version number (99 is the released
  version).
- **Play**, a YouTube search for the song, when *Play YouTube videos in
  place* is on.

Above the tables: the record's notes, its facts as the page names them
(Catalogue number, Pressed in and Release period for an official release;
Matrix, Producer and Vinyl for a bootleg; Promo, Code), **Sources** — every
show the tracks come from, once, with its date and how many tracks — and
the record's photo, when the site has one. With several records or discs,
the tables start closed, as on other multi-table pages; click a heading to
open one.

On a record page the song and show links preview like the table's links:
rest the pointer on one (with Ctrl, unless you changed that) for its card,
press Space for the window. A plain click still opens the site's own small
window, as before.

</details>

<details>
<summary>Brucebase: link previews on every page</summary>

On **every** Brucebase page — a show, a venue, a person, a song, not only the
lists below — the links have their cards and windows: rest the pointer on a
song, a show, a venue or a person for Brucebase's own card, on a link to
another site (Wikipedia, YouTube, archive.org, …) for that site's; **Space**
opens the window. Nothing else changes on those pages: no buttons, no
toolbar. It follows the same switches: *Enable on the Brucebase song list*,
*Preview song pages on the Brucebase song list*, *Preview event, venue, people,
release and bootleg pages on hover*, *Page history in the Brucebase window* and
*Preview external links on hover*.

</details>

<details>
<summary>Brucebase: the BruceParser feed</summary>

Some problems of the wiki show only when the whole wiki is read: a story page
with no parent page, a show's On stage, Notes or Media page titled
differently from the show, a page with no tag at all, a page without the tag
of its title's first letter, date tags that do not fit a page's date, a page
tagged "files" without a picture. BruceParser reads the whole wiki offline and
publishes these in one small file on GitHub
([vzell/brucebase-feed](https://github.com/vzell/brucebase-feed)). The script
reads it at most once a day, when you press a Brucebase page's button or open
a Brucebase window with **Space** (never from a hover), and keeps it for every
site. A kept file written by an older BruceParser, without a part this version
reads, is read again on the next press once it is an hour old.

- **The marks** are findings like the others (the ❌ / ⚠️ menus, the 📊
  Findings sections, the cell tint), on the cell that names a row's own page
  in every Brucebase list: Event, Title, Name or Page. A show whose dependent
  page is titled differently is marked too, on its year-table row, its page
  and its window. A year *listing*'s rows link the year page, not the
  show's page: the feed names the anchor of every show it marks, so they are
  marked too, and so is the window of such a link on Brucebase. The wiki
  builds its song and relations lists from the first-letter tags, so a page
  without that tag, or without any tag, is not on them: it is marked on its
  own page only.
- **On a page's head and in its window** the marks follow the title. What the
  page shows now wins: a page that has tags now, links a parent now, or whose
  title changed since the run is not marked for it.
- **Every mark names the run** it comes from ("From BruceParser's run of
  2026-11-15"); the wiki may have been fixed since. From 14 days on, the run
  is called old.
- **When the file cannot be read**, nothing is marked from it and nothing
  stops. The ❌ / ⚠️ menus end with a line saying why ("Brucebase feed: not
  loaded (GitHub answered 404)"), with *Retry*; an earlier copy is still used.
  The ☰ menu's **Brucebase** group has the same line on every Brucebase page
  ("Brucebase feed · run of 2026-11-15 · BruceParser 0.19.0 · 226 pages ·
  read today · Read again"). The BruceParser version tells two files of one
  run apart; the line's hover text names the whole file (its `feed.sh`
  version and commit, when it was read, its pages per kind). A failed read
  is tried again after an hour.
- **Settings:** *Read the Brucebase feed* (⚙️ Settings → 📚 BRUCEBASE) turns it
  off: no request, no mark. Each of the eight findings has its own switch in
  ⚠️ Findings, and *Highlight cells of Brucebase pages the Brucebase feed
  names* is their tint.
- **Date tags and the "files" tag** (since the feed of BruceParser 0.19.0):
  ❌ a page that is no show and lacks a tag of the date in its name ("22"
  for a page of 1978-08-22); ⚠️ one that carries a date tag its date does
  not have ("23"); ⚠️ a page tagged "files" that shows no picture. A show's
  own date tags are checked on its page (the Tags findings), so they are
  not in the feed. News, media and files pages have no head of their own:
  their marks are in their windows and on the tag pages that list them. The
  page in front of you wins here too: a date tag it has now, or a picture
  it shows now, drops the mark.
- **Pages named differently from their show** (since the feed of BruceParser
  0.24.0): ⚠️ ⇋ a show's Notes, Gallery, Eyewitness, Media or Recording
  notes page whose name is not the show's, as its breadcrumb names the show:
  `gallery:1967-11-00-…` under `gig:1967-11-00a-…` (a missing day letter), a
  typo (`…palais-omnisport…`), a wrong date or a wrong show. A name Wikidot
  cut at its 60 characters, a `-1`/`-2` of two pages of one date and the
  `dl-` of a download's note are no error. The show is marked too, on its
  rows, its page and its window, and the hover card shows the page's name
  over the name it would have, the letters that differ marked (a show with
  several such pages: one pair each); the page itself is marked on its rows (Recent
  changes, the tag lists), as it has no head or window of its own. Since the
  feed of BruceParser 0.40.0 also a show's On stage, Off stage and soundcheck
  pages: they have no breadcrumb, so their show is the one show of their
  date (`onstage:1988-05-06-tacoma-dome-tacoma-wa` for
  `gig:1988-05-06-dome-tacoma-wa`); a day with several shows is left out.
- **On MusicBrainz** (since the feed of BruceParser 0.21.0): BruceParser also
  compares the artist's MusicBrainz events with Brucebase. An event whose
  Brucebase link reaches no entry (❌; most often the wiki writes that date
  with a letter now, `#120923a`), shares one with another event (⚠️), or
  links a show's page instead of its year-page anchor (⚠️) is marked on its
  Event cell in every event list, and beside its Brucebase link on its own
  page. Hover the mark: the card lists the wiki's entries of that date as
  links, the likely one first in green, so the link can be corrected.
  Since the feed of BruceParser 0.26.0 also an event whose Brucebase entry
  has another date than the event (⚠️ ±; 1971#030771b, the show of
  1971-07-03, on an event dated 1971-07-04). Its card says which side is
  likely wrong by the date the event's own name starts with: the name
  agrees with Brucebase, so likely the event's date; or with the event's
  date, so likely the link or the wiki's date. A span, such as a month of
  studio sessions, fits when it holds the entry's date. Since the feed of
  BruceParser 0.27.0 the artist's works too, on the Work cell of an
  artist's or area's works and beside a work page's Brucebase link: a link
  that reaches nothing (❌ ⚓; a renamed page, a gone anchor; the card names
  where it likely should go), a song page two works link (⚠️ ⇉), or a title
  that is not the song's (⚠️ ≉; case, quotes and the wiki's "( - Artist - )"
  after a cover's title do not count, and an alias of the work does). An
  event list's or an event page's press reads the feed (at most once a day,
  shared with Brucebase); *Read the Brucebase feed on MusicBrainz too*
  (⚙️ Settings → 📚 BRUCEBASE) turns this part off.

</details>

<details>
<summary>Brucebase song list</summary>

Not a MusicBrainz page either, and **on unless you switch it off**: ⚙️ Settings
→ *📚 Brucebase* → *Enable on the Brucebase song list*. Settings are shared,
so you can switch it off or on from a MusicBrainz page or from the Tampermonkey menu
on Brucebase itself. While it is off, the script leaves the wiki's pages
untouched.

**With BruceBaseParser installed too.** BruceBaseParser, the older Brucebase
script this one replaces, changes a page as it loads (it regroups a year
page's shows, marks tab labels and tags). A table made from such a page would
be empty or wrong, so on a page where BruceBaseParser runs the action button
reads **🎛 BruceBaseParser is on this page** instead; its hover text says
why. Link previews and every other page keep working. Switch BruceBaseParser
off for brucebase.wikidot.com in Tampermonkey and reload to get the buttons
back. Both scripts also claim **Ctrl+M** and **?**: only the one Tampermonkey
runs first gets them.

It works on the wiki's list of every song Bruce Springsteen is known to have
performed live or released: `https://brucebase.wikidot.com/stats:songs`. The
page gets a heading with the usual toolbar and one action button, **Songs**.
Pressing it turns the site's 28 letter tabs into one table with these
columns:

- **Title:** the song's title, written the MusicBrainz way ("Born In The
  U.S.A." reads "Born in the U.S.A.", see *Titles in MusicBrainz style*
  below). It links to that song's page. The small **🖼** after it stands for
  the images on the song's page (its performance graph, hand-written lyric
  sheets): dashed until that page has been read, then their number, or gone
  when there are none. Point at it for a card with them; click it for the
  artwork viewer (Ctrl/⌘-click: the song's page).
- **Letter:** the tab the song is listed under: *0-9* or *A* to *Z*. Filter
  or pick from its 📊 list to see one letter, which is the job the tabs did.

Each song is one row. The wiki's *Alt.* tab lists the songs whose title starts
with a subtitle, such as "(I Can't Get No) Satisfaction", a second time; they
are not repeated, and keep the letter of their main title (*S*). The tabs are
replaced by the table; the second set of tabs further down (News, Media,
Released) stays as it was. Everything is on that one page; nothing is
fetched, unless you point at or click a song's 🖼 (that song's page, one
request, kept 30 days; songs read before show their count at once) or switch
on the preview of the song pages (see
*Previewing the detail pages* under [Page-specific behaviour](#page-specific-behaviour)).
⚙️ Settings → *📚 Brucebase* → *Media icons and song glyphs: the page's
images on hover* switches the card off; a click opens the viewer either way.

</details>

<details>
<summary>Brucebase year pages</summary>

Brucebase lists everything Bruce Springsteen did in a year (shows, studio
sessions, rehearsals, interviews, cancelled dates) on one page per year:
`https://brucebase.wikidot.com/1975`, …, `/2026`, and `/1949-64` for the years
before. These pages have a switch of their own, **on unless you switch it
off**: ⚙️ Settings → *📚 Brucebase* → *Enable on the Brucebase year pages
(event lists)*. It needs *Enable on the Brucebase song list* on as well. While
either is off, the script leaves the year pages untouched.

The page gets a heading with the usual toolbar and one action button,
**Events**. Pressing it turns the year's entries into one table, one row per
entry, with these columns:

- **Event:** the entry's whole name, "1985-01-13 - Carolina Coliseum,
  Columbia, SC", linked to the entry's page: the first column, which stays
  in view when you scroll the table sideways. Its venue, city and country
  are written the way the Venue, City and Country columns write them; point
  at it to see the name as the wiki writes it. With Ctrl held (or with
  *Show every preview on a plain hover*), resting the pointer on it, or on
  any other link to an event's page on a Brucebase page, shows a card of
  that page: the first sentence of its description, when it was
  scheduled, who was on stage (or in the studio), the setlist, the images.
  **Space** pins it into a window that starts with the description (*About
  this show*), then the people under the tab's own name (*On stage*, *In
  studio*, *On set*, …), the whole setlist, an interview's playlist (each
  song with its original artist), the other shows at that venue and,
  folded, its other lists (*Appearances*, *Cancelled*, …), the recording
  and the stories; ← → step through the
  rows (⚙️ Settings → *📚 Brucebase* → *Preview event, venue, people, release and bootleg pages on hover*). In
  the window a click on a section's heading folds it, and a Ctrl+click
  folds or opens all of them at once; the people on stage,
  the songs of the setlist and the other shows are links that open in the
  window (Backspace goes back) and show their card when you point at them;
  the images are grouped by kind, photos last and one group per
  photographer; each says what its file name tells (*Setlist · #01a ·
  Handwritten*, *Photo · Cliff Breining · #01*); a click on a group's
  heading folds it, and a Ctrl+click folds or opens every group (the text
  sections stay as they are); a click or **Space** on an image opens the
  viewer at it. The last section, *Tags*, is folded at first: the
  page's tags sorted into Date, Place, Tour, On the page, Songs, People and
  so on, each a link to the wiki's list of pages with that tag. A song's window works the
  same way, its performances listed (folded at first) with each show
  linked. Every Brucebase window, on brucebase.wikidot.com and on every
  other site, ends with a folded *History* section (✎ in the window's title bar, or **H**, opens it): the
  page's revisions, newest first — number, date, who, what kind of change
  (S the text, A the tags, T the title, …) and the comment, a tag change as
  pills (*+ tour_lohadnk*) — and what the revision you click changed: the
  tags (added +, removed struck), a changed title or page name, and the old
  lines on the left and the new ones on the right, the changed words marked,
  the lines that stayed folded (*Everything* shows them). The chips above
  the list (*All*, *Source*, *Title*, *Page name*, *Tags*, *Metadata*,
  *Files*, each with its count) show only revisions of those kinds; several
  can be on at once. *From* and *To* on each row compare any two revisions,
  the older always on the left and the revisions between them tinted; a click
  on a row's text compares it with the one before again. Each comparison
  scrolls to its first changed line, marked at its left edge. On the wiki's
  own *History* (signed in), a comparison you open there also scrolls to its
  first difference. You need not be
  signed in. Nothing is read until you open the section; then the list (100
  revisions, *Load 100 more* for older ones), the comparison and, when the
  text changed, the two texts, one request a second. The ☰ menu of every
  Brucebase page with our toolbar (Recent changes and the year pages too)
  has *✎ Page history*, which opens it for the page itself. A story page
  (the Storyteller words of a show) has no toolbar; its links preview, for
  example on the wiki's list of every story,
  `system:page-tags/tag/storyteller`, and its window has the History too
  (⚙️ Settings → *📚 Brucebase* → *Page history in the Brucebase window*).
- **MB-Event:** a small glyph for the entry's kind (a microphone for a gig,
  struck through for a show that did not happen, a tape reel for a
  recording, a metronome for a rehearsal, a speech bubble for an interview,
  two figures for an event without Bruce). Once the entry's event is found
  on MusicBrainz the glyph links to it; a "?" means MusicBrainz has none (a
  click searches it yourself), ⚠ that MusicBrainz did not answer (a click
  asks again). The column looks the events up by itself after the table
  renders, about one request a second, and remembers the answers for 90 days
  (⚙️ Settings → *📚 Brucebase* → *MB-Event column: look the events up on
  MusicBrainz*; off, the ▶ MB button in the column's header does it).
  Type an event's MusicBrainz id into the column's filter to find its row.
- **Date:** the entry's date. A day or month the wiki writes as `00` (not
  known) is left out, so `1954-10-00` reads `1954-10`. **DD**, **MM**,
  **YYYY**, **Day** and **Month** (at the end of the table) split it up as
  on MusicBrainz pages; Day stays empty when the day is not known.
- **Media:** the wiki's own icons for what the entry's page has: Photo,
  Ticket, Setlist, Storyteller, News, Memorabilia, Eyewitness, Video, Audio,
  Bootleg, LiveDL, Retail, Featured. Rest the pointer on an icon for its name.
  Type a name in the column filter (e.g. "Bootleg"), or pick one from the 📊
  list, where each name shows its icon, to see the entries that have it. **Photo, Ticket, Setlist, News and
  Memorabilia are ringed** when the entry has a page of its own: pointing at
  one shows a card with those images from that page (photos, tickets,
  handwritten setlists, passes, newspaper clippings); a click opens the artwork viewer on them, with every
  other kind one ← → away and Shift+← → for the previous or next row
  (Ctrl/⌘-click: the page). The page is read on that first hover or click
  only, one request for that row, kept 30 days. ⚙️ Settings → *📚 Brucebase*
  → *Media icons and song glyphs: the page's images on hover* switches the
  card off; a click opens the viewer either way.
- **Type:** *Gig*, *No gig* (cancelled or postponed), *Recording*,
  *Rehearsal*, *Interview* or *No Bruce*, from the kind of page the entry
  links to.
- **Venue:** the venue, linked to the entry's own page, written the
  MusicBrainz way ("HAMPTON ROADS COLISEUM" reads "Hampton Roads Coliseum").
  A second part such as "Summer Stage" stays with it. Its card (Ctrl held,
  as for Event) is the venue's own page, which the script finds through the
  entry's page: where it is, how often Springsteen played there, the
  first and last show, its description; **Space** opens the window with
  every show there (each one linked), the cancelled ones and other
  appearances, a street view link where the wiki has one, and the venue's
  photos. ← → step from venue to venue.
- **City**, **State** and **Country** (City and Country written the
  MusicBrainz way, "SYDNEY" reads "Sydney", "THE NETHERLANDS" "The
  Netherlands"; a country of USA, and State, as the wiki writes them): a US state or Canadian province code
  goes in State, with USA or CANADA as the country. Elsewhere the country is
  written out, and State holds the region where the wiki gives one ("NEW SOUTH
  WALES").
- **Tour:** the tour, tour leg or band era the entry belongs to, taken from
  the wiki's "Start of …" / "Continuation of …" / "End of …" boxes. Entries
  outside any box, such as those before a year's first box, are empty.
- **Tags** lists every tag of the show, one a row, folded like On stage
  (▶ in the cell, ▶▤ in the header for all rows): the page's own tags and,
  marked ↪, those kept on its On stage page. The tags are checked against
  what the page calls for, in four families: the date (year, month, day,
  weekday), the letter of a second show of a day, the kind of page (gig,
  recording, …), the number of tour premieres (the songs in bold, with
  "prem"), and the wiki's two icons: a show marked with the Help Us icon
  should carry "help", one with the Featured star "featured", and a show
  with neither icon neither tag. A tag the page should carry and none of its pages has is listed
  first as "9+ missing" (❌ on the cell); a tag of those families the page
  does not call for is marked ⚠️ ("wednesday" on a Monday, "recording" on a
  gig). Marked rows stay in view while the cell is folded, and the cell's
  hover text gives each with its reason. For this the show's On stage page
  is read too with ▶ Pages: about one more request per show with a cast,
  kept like the others. With *Find Brucebase shows that lack a tag their
  page calls for* off (⚙️ Settings → ⚠️ Findings), or with the On stage
  tags switched off, that page is not read, and no show with a cast is
  said to lack a tag.
  With *Also check a Brucebase show's tour tag* on (off by default), a
  gig or a cancelled show whose date lies in a tour's dates should also
  carry that tour's tag ("tour_wb"; both tags where two tours overlap),
  unless it is tagged "tour_no", the wiki's mark of a one-off show between
  a tour's dates; a tour tag whose tour has other dates is marked ⚠️. The
  tours and their dates come from the Brucebase feed (*Read the Brucebase
  feed*), so they change without a new script version; without the feed
  the tour is not checked. Rehearsals, recordings, interviews and dates
  with "00" are not checked.
  With *Also check the place tags of a Brucebase show and of a venue page*
  on (off by default), a show should carry tags for the city, the US state
  or Canadian province ("newjersey(nj)") and the country of its title
  ("usa" or "canada" after a
  state or province), "europe" or "oceania" for a country there, and its
  venue's tag (the venue page its "Venue" link names). A few names the wiki
  tags its own way ("West Germany" is "germany"), the regions and the
  venues' tags come from the Brucebase feed too; a place tag is never marked
  as not expected. A venue page is checked the same way for its own title,
  and should carry its own tag as its shows carry it.
  With *Also check a Brucebase show's content tags* on (off by default), a
  show whose News/Memorabilia tab shows a setlist should carry "setlist"
  (and "handwritten" or "printed" when the picture's name says so), one
  showing a ticket "ticket", one with an entry on its Storyteller or
  Eyewitness tab "storyteller" or "eyewitness". A "storyteller" or
  "eyewitness" tag without its tab's entry is marked ⚠️; the picture tags
  never are, since a picture can sit on a news page the tab lists. No
  request and no feed: the page alone is read.
  With *Also check a Brucebase show's cast tags* on (off by default), every
  person and band of a show's cast tab (On Stage, In Studio, On Audio, On
  Set) should have its tag, counted the ways the wiki writes names
  ("garrytallent", "vini.lopez", without "The" or a nickname, each part of
  "Flo & Eddie"), and a show with an On Stage tab should carry "onstage".
  A show with an On Stage tab but no On stage page gets "onstage" missing
  alone: its cast is not tagged at all. The cast is checked once the On
  stage page is read; the dotted E Street names and other aliases come
  from the Brucebase feed.
  With *Also check a Brucebase show's song tags* on (off by default), every
  song the setlist links should carry its tag as the Brucebase feed's song
  map names it, the tags the shows of that song carry ("btr" or "borntorun"
  for Born to Run); the link's own title as a tag counts too, and a medley
  the feed names its combined tag. Only songs whose tag the wiki uses on at
  least 9 of 10 of their shows are checked, and only linked ones.
- **On stage**, **Content**, **Images**, **Start** and **Tags** come from each entry's
  own page, so they stay empty (—) until that page is read. **▶ Pages** in
  the On stage header reads the pages of the rows you can see, and then of
  each row you scroll to, one page a second; press it again (■ Pages) to
  stop. *On stage* is the line-up (for a recording session, who was in the
  studio), its band's members folded under ▶ (the
  filter finds them anyway); *Content* the tabs with something in them
  (Recording, Storyteller, Media, Eyewitness, News/Memorabilia, …); *Images*
  the pictures by kind (*Photo 2 · Ticket 4 · News 7*); *Start* the scheduled
  time. They use the same copy of the page as the hover card: a row whose
  card you opened in the last 30 days fills in at once, with no request, and
  a row read here opens its card at once. A row whose page could not be read
  shows *⟳ not read*; a click asks again (the progress card, opened from
  ▶ Pages, has *Retry the N failed*). A row that is read can be read
  **again**: move the pointer over the row and click the **⟳** in its On
  stage cell. Its event page and its venue page are then asked for whatever
  is kept, and its year's listing too (up to three requests), and the row's
  findings are made again. *Read every row again* in the progress card does
  it for the whole table: every row goes back to — and is read again when
  you can see it, never all at once; a venue and a year's listing are read
  again once. Rows you do not scroll to before leaving the page keep their
  stored copy. **Read every row**, in the progress card and in the ☰ menu's
  Brucebase group, reads the rows not read yet without scrolling: every row of
  the table in its current order (sorted as you sorted it), including rows a
  filter hides, still one page a second. Above 200 rows it first says how
  many, and about how many pages and how long (the start page: about 10,000
  pages, nearly three hours the first time). The card then shows the time
  left, how many rows are flagged so far and the row being read; a filter,
  such as *All errors*, takes in the rows read every 25 rows or 10 seconds,
  and the window stays where it is. Stop (■ Pages, or Stop in the card) puts
  the rest back; a later Read every row goes on where it stopped, as the rows
  read come from the browser's store. The year listings (`/1985-list`) have
  the same four columns; there a row's page is found on its year page first
  (one request for the year).
- **What the wiki got wrong** shows on the Event cell and in the ⚠️ / ❌
  menus (see *Warnings and errors*). With the table, and without any
  request: an anchor that is not the entry's date ("000472b" on an entry of
  1972-05-00), an anchor whose letter is not the one in the address of the
  entry's page (several entries on one date; common in the early 1970s), an
  anchor that two entries of the page share (❌ on both: a link to it
  reaches only the first), and a heading with two blanks in a row or a blank
  before a comma. Once
  ▶ Pages has read an entry's page: the page is named differently from the
  year page (❌), it only adds "(Early)", "(Late)" and the like (⚠️), its
  "Info & Setlist" link leads to another entry (❌), or its title has two
  blanks. Names are compared as the wiki writes them, in capitals, with
  "Stone Pony (The)" read as "The Stone Pony". A private residence named
  two ways is no difference: the wiki gives the street or another name on
  the year page and "<name> Residence" on the event page on purpose ("87
  RANDOLPH STREET" / "Springsteen Residence", "STING RESIDENCE" / "Sumner
  Residence"), as long as the date and the place agree. The cell's hover text says
  what differs, above "As written on the site". ▶ Pages also reads each
  entry's venue page (one more request per venue, kept 30 days): a ⚠️ on
  the **Venue** cell says the entry's page names the venue differently
  from the venue's own page ("CBS Records" against "CBS"). "(Early)",
  "(Late)" and the like, a description between the venue and its city
  ("Mediasound Studios, Studio C, New York City, NY"), the venue page's name
  of today ("West Germany" for "Germany"), the generic "Unknown Location"
  page and a room named before the venue ("Spotify HQ, Adelphi (The), …")
  are accepted, as in BruceParser 0.41.0's venue report. With
  ▶ Pages on, the year's listing (/1977-list) is read too, one more request
  a year: a ⚠️ on the **Event** cell says no line of the listing links the
  entry ("1977-07-29 - Atlantic Studios" is missing there). Each
  check has its own switch in ⚙️ Settings → ⚠️ Findings; with the venue
  check off, no venue page is read, and with the listing check off, no
  listing. The **Setlist** cell is compared with the Setlist tab of the
  entry's page, with no request of its own: ❌ when a song is only on one
  of the two pages (a medley written as one entry counts), ⚠️ when the
  songs are the same but one is written differently ("TWIST & SHOUT"
  against "TWIST AND SHOUT"), ⚠️ when the sets are named differently
  ("Pre-show jam" against "Pre-Show Jam", or a Soundcheck only one page
  names). Notes in brackets ("(with Tom Morello)") are set aside. Hover a
  flagged cell (or tap it, or focus it and press Enter) for a card with
  both setlists side by side: the lines that differ with their
  neighbours, **Show all N songs** for the whole set, and links to both
  pages; Esc closes it. A year saved with **Save to Disk**
  comes back with all of them, the MB-Event column's answers and the pages
  read so far included, and asks nothing again.
- **Soundcheck:** the soundcheck, one song per row.
- **Setlist:** the set, one song per row, each title written the MusicBrainz
  way ("I'M ON FIRE" reads "I’m on Fire"), the rest as the wiki has it: bold for a tour
  premiere (also when the wiki sets a whole tour opener's setlist in bold,
  as on 2012-03-18), "(with …)" for guests, " - " joining a medley. A recording
  session's setlist is the songs recorded. A set with its own label in the
  wiki ("Pre-show:", "With Bruce:", "with Willie Nile:") stays in this column,
  its first row tagged with that label.
- **Set note:** the wiki's note on the set: "No set details known.",
  "Incomplete setlist.", "Set details may be inaccurate.", and so on.
- **Notes:** the entry's description, paragraphs and links intact. With the
  song preview switched on, a song mentioned there opens its card like a
  title on the song list.
- **Info wanted:** *yes* where Brucebase asks for more information about the
  date (its "Help Us" icon).

The table replaces the entries and the tour boxes. The icon legend above and
the Previous / Listing / Next line below stay. Everything is on the page;
nothing is fetched, except an entry's own page when you point at or click
one of its ringed Media icons.

**The side bar:** on every Brucebase page the script handles, the wiki's
side bar (Site Navigation, Gig Pages, …) stays in view while you scroll: at
the top of the window when you scroll down, and at the window's edge when
you scroll a wide table sideways. ⚙️ Settings → *📚 Brucebase* →
*Show the Brucebase side bar on the right* moves it to the right, as on
MusicBrainz. *Collabsable sidebar* in the same section (on by default, and
separate from the MusicBrainz setting of that name) gives it the same handle
as the MusicBrainz sidebar, at the top of the side bar as there (when you
scroll down it stays near the top of the window): click it (or focus it and
press Enter) to show or hide the side bar. It then starts hidden while the MusicBrainz setting
*Start with sidebar collapsed* is on, and collapses toward its own side.
When you scroll a table sideways, its first column (Event on a year page) stays in view, lined up
under the table's heading bar, just right of the side bar.

The status line ("Loaded 1 page …") sits right under the heading with the
buttons, above the wiki's thin rule and the breadcrumbs.

**Every year at once:** on the wiki's start page,
`https://brucebase.wikidot.com`, the same switch adds a **Show all events of
all years** button after the "Brucebase — Home" heading. It reads every year
page linked under *Gig Pages* in the side bar (1949-64, 1965, …, this year),
one after the other, into one table with the columns above, at the top of
the start page. That is over sixty pages and about 5,000 rows, so it takes a
few minutes, and the script asks twice: first because the page count is
above *Max Page Warning* (50), then, when everything is in, how to show that
many rows (*Large Dataset Threshold*, 5000).

**The year listings** (`https://brucebase.wikidot.com/2026-list`, …,
`/1949-64-list`: one line per entry, "1978-03-05 - RECORD PLANT, NEW YORK
CITY, NY (Recording Session)") come under the same switch. **Events** turns
this year's list into a table — **Event** (the line, linked to the show on
the year page: rest the pointer on it for the show's card, Space for its
window), **Date** (with DD, MM, YYYY, Day, Month), **Venue**, **City**,
**State**, **Country**, **Note** (the words in brackets: Recording Session,
Rehearsal, Rescheduled, Early, Late, …) and **Tour** (from the "Start of … /
End of …" boxes between the lists). **All years** reads every listing named
in the line of years at the top into one table; the listings are small, so
that is quicker than the start page's button, but it still asks first
(more than 50 pages).

A listing is checked against its year page. With the table: ⚠️ on an entry
whose link does not fit it (its anchor is not the entry's date, or it names
another year's page). Once ▶ Pages has read the year page — one request,
which answers every entry of that year at once — also ❌ on an entry the
listing writes differently from the year page's heading ("BUSINESS
DISTRICT" where the year page has "UNKNOWN LOCATION"), and ⚠️ on a link to
an anchor the year page does not have. Recording sessions, rehearsals,
interviews and second shows of a day are read by ▶ Pages like any other
entry.

**The tag pages.** On the tag cloud (`https://brucebase.wikidot.com/system:page-tags`)
**Tags** shows every tag in a table — **Tag**, **Family** (Date, Place,
Tour, Songs, People, …; to tell songs and people from other words the
script reads the song list and Relations first), **Weight** (how big the
cloud draws it) and **Pages**, about how many pages carry it, worked out
from the weight ("≈ 2,963"; the smallest tags read "< 62"). The exact
number is on the tag's card. About 11,500 tags, so the script asks how to
show that many rows.

On one tag's page (`…/system:page-tags/tag/storyteller`) **Pages** shows the
tagged pages as a table without asking the site anything: **Page**,
**Kind** (gig, story, retail, …) and, for a show, **Date**, **Venue**,
**City**, **State** and **Country** from its title. **With dates** reads
the same pages from the wiki's page lists — one request per 250 pages, so
about 13 for storyteller and 99 for content — and adds **Created**,
**Updated**, **Size**, **Comments** and **Tags** (one row per tag).

On Pages & Tags (`…/manage:pages-and-tags`, which lists the onstage pages)
**This page** shows its 100 rows, **All pages** all 35 pages of the list,
and **Whole wiki** every page of Brucebase with its tags (about 42,700
pages, some 171 requests, several minutes; the script asks first).

Every link to a tag's page — on the cloud, in these tables, in the tags
line under each Brucebase page and in a window's Tags — shows on hover how
many pages carry the tag and the newest six; **Space** opens the tag's
pages in the window, the first 250 at once and **Load all** for the rest.
This works on Brucebase itself only.

</details>

<details>
<summary>Brucebase event, song, venue, person, release and bootleg pages</summary>

A Brucebase page for one event — a gig (`/gig:…`), a show that did not
happen (`/nogig:…`), a recording session, a rehearsal or an interview —
gets one button, **Event** (*Show the event*), while ⚙️ Settings →
*📚 Brucebase* → *Detail pages: events, songs, venues, people, releases and bootlegs as tables*
is on (the default). It lays the page out like a MusicBrainz release; nothing is
fetched, everything comes from the page itself:

- **Above the tables:** a line under the heading ("~ Gig at Roxy Theatre
  (The), West Hollywood, CA (1978-07-07)"); *About this show* (the page's
  summary) and, folded, the tabs that are words (Eyewitness,
  News/Memorabilia, the recording's notes, …); *Details* with the **Event**
  card (type, date and weekday, scheduled time, venue, tour, the year page,
  running time), the page's **Tags** by family (with the tags kept on its
  On stage page, below) and its **Media** (each
  YouTube player as a link); and the page's **Pictures**, a chip per kind
  (Ticket, Setlist, News, …) and one per photographer, each captioned from
  its file name, with the same layouts and viewer as MusicBrainz's cover
  art.
- **The tables**, all open, each filterable and sortable:
  - **Setlist:** one table for the night, *Set* saying Soundcheck or Show
    where the page names them; *#* within the set; *Song* in MusicBrainz
    style, the wiki's capitals on hover; *Segue* for songs played straight
    on ("→ She's the One"); *Premiere* ★ for a song in bold on the wiki (a
    premiere or tour debut); *Note* for "(with Tom Morello)" and the like.
  - **On stage** (*In studio* for a session): name, band, role ("(Guest)").
  - **Performances**, **Appearances**, **Cancelled**: the other entries at
    the venue, this page in bold.
  - **Recording:** the official releases, bootlegs with their labels, the
    live download.
  - **Storyteller:** what was said before or during which song.
- **The wiki's page** stays below under *Brucebase page*, folded: click the
  heading to read it as it was; its own headings fold too.

**Tags kept on another page.** Brucebase allows 512 characters of tags per
page, so a show's cast is tagged on its own *On stage* page, and a page
that is full continues on a second one ("-2", "-3"). The Tags of a page's
head and of its preview window (Space, on Brucebase and on every other
site) show those tags too:
- **How they look:** drawn dashed with ↪. Hover one to see which page
  keeps it; the pages are listed under the tags, with how many each adds.
- **When they are read:** when you press the page's button or open the
  window with Space, never from a hover. That is one more page for a show
  with an On Stage tab, and the next one only while the page before is
  nearly full.
- **Progress and failures:** a thin bar shows the pages being read. A page
  that fails says so, with **Retry**.
- **The setting:** *Show the tags kept on a show's On stage page*. Off
  shows only the page's own tags, and nothing extra is read.
- **The tag check:** on a show's page and in its window the tags are
  checked as on the year table (date, day letter, kind of page, tour
  premieres, the two icons). A tag that is missing is drawn as a red dashed chip
  ("9+ missing") in its family's row and is not counted in "Tags (N)"; a
  tag that is not expected gets an amber outline and a ⚠️. Point at either
  for the reason; under the chips each is said in words. The pills
  ❌ *N missing* and ⚠️ *N not expected* (and **Findings** in Show) leave
  only the marked chips; press again for all. Nothing is marked while the
  On stage page is still being read, and with that page unread the card
  says that no missing tag is looked for. ✓ means the four families are
  as expected (and the tour, the place, the content, the cast and the songs, where they are checked; without the feed the
  card says they are not checked). For the Help Us and Featured icons, which are on the
  year page, the show's year page is read once at the press (or Space
  in the window) and kept. Switches: ⚙️ Settings → ⚠️ Findings.
- **The tag check on venue, song, person, band and release pages:** the
  same marks on their Tags card and in their window, with nothing more
  read. Checked: the page's kind ("venue", "song", "retail"; "person" with
  a Bands tab, "band" with a Members tab), its first letter as the wiki's
  letter tabs list it ("0-9" for a digit, "&" for a band with "&", a
  leading "The" left out on a person or band; not on a release), and
  "underconstruction" with the Under Construction banner. A song also
  needs its title as a tag (any of the wiki's spellings: "omahasong",
  "angeleyes2", "devilsanddust") and "lyricsheet" with a lyric sheet in its
  Gallery. A second letter tag is never flagged: the wiki lists some pages
  under an alternative title too. Not checked: a page tagged "redirect",
  a release's tab pages (Credits, Overview, …), playlists. While missing
  tags are looked for, these pages leave out the BruceParser feed's
  first-letter mark after the byline: the check reads the page as it is
  now.
  Two more checks, each off by default: with *Also check a Brucebase
  person's or band's own name tag*, a person's page (with a Bands tab,
  titled "Surname, Name") or a band's (with a Members tab) should carry its
  own name as a tag, counted the ways the wiki writes names; the name the
  wiki itself uses for the page counts too, a stage name such as
  "duckdunn" for Donald Dunn, from the Brucebase feed (without it the name
  is not checked). With *Also check a Brucebase release's date and
  first-letter tags*, a release with a "Commercially Released" line should
  carry the year, month and day of one of the dates it names (one in full
  is enough), a date tag that is none of those dates is marked ⚠️, and it
  should carry its title's first letter.
- **A title with two blanks** (or a blank before a comma) gets a ⚠️ after
  the show page's byline and after the window's title; its hover text
  shows the title with ␣ where the blanks are.

**The tool row of chip cards.** Every card of chips at the head of another
site's detail page (Brucebase, springsteenlyrics.com, Discogs, archive.org,
setlist.fm, …), and a Brucebase window's Tags, get a row of controls once
they hold six chips or more:
- **Show** — All / This page / On stage (where a card has tags from other
  pages), and Findings (where a Brucebase show's tags have a marked one).
- **Filter** — keeps the chips that contain what you type and marks it in
  each; Esc or ✕ clears it.
- **Group by** — the card's own kinds (Family for tags), Page, or None.
- **A–Z / Z–A** — press the pressed one again to go back to the page's
  order. Brucebase tags start A–Z; every other card starts in the page's
  order.

Group by and the sort are remembered for the next page; the filter is not.

**Song pages** (`/song:…`) get **Song** (*Show the song*): Credits (each
release, who played what), the performances counted by tour (only the
tours it was played on, with its share of the shows), every performance,
multiple performances on one date, snippets, the official live downloads,
and its takes On The Tracks (title, version, and the take and recording date
where the wiki names them — "THE HEIST - V2 - take 14" reads *The Heist*,
*V2*, *14* — running time, the bootlegs and releases it is on). Above them: where the song comes from, Released on
Album, the lyrics and notes (folded), a Song card (how often and when last
played live, released on, live downloads, takes), its tags, media and
links. An **On The Tracks** page (`/ott:…`) gets **Versions**: its takes as
one table. A lyrics page stays as it is.

Pointing at a link to an On The Tracks page or a lyrics page (`/lyrics:…`;
Ctrl) previews it too, with the song pages' setting. On The Tracks: how many
versions and how many of them circulate; the window has the versions under
each song, with the releases each is on, and the page's notes, folded. A
lyrics page: its first four lines and how many versions it has; the window
has each version (a live version with its date), the first open, the others
folded, and the springsteenlyrics.com link(s) last.

**Venue pages** (`/venue:…`) get **Venue**: the performances, cancelled
shows and appearances at the venue, with its description, region, count,
map link and pictures above. **People and bands** (`/relation:…`) get
**Person**: every performance with Bruce Springsteen — the wiki splits long
lists into pages (Steven Van Zandt's 1,517 shows over six), and all of them
are read, one request per page — with *As* saying in which band ("As a
member of The E Street Band"); the count per band; appearances; the
recordings by song and role; their bands or members; songs co-written with
Bruce. Their biography, tags and pictures are above. Pointing at a link to
a person or band (Ctrl) shows the biography's first sentence on the card,
and the window starts with the whole biography (*About*) and its source. A show in their
lists links the wiki's "on stage" page for it, which the wiki forwards to
the show: pointing at it (Ctrl) previews the show itself. An entry the wiki
writes with a comma after its date ("2015-04-30, Story Chapel, …") is
still read, and flagged as a ⚠️ WARNING, *Brucebase entry with a comma
after its date*: the lists are the linked pages' titles, so that page's
title is the one to fix.

**Releases and playlists** (`/retail:…`, `/playlist:…`) get **Release**
(*Show the release*): a table per edition and disc (#, song, running time,
where the track comes from, the page's footnote on it; a box set's films
each a table of their own), the personnel (who played what, band beside
name), the related releases, the recording dates of a live release (disc,
song, the show's date and place, linked), the takes On The Tracks and how
often each song was played live. Above them: the facts the page states
(released, label, produced, recorded, mixed, mastered, design, photography),
the running time of each edition, the overview, the footnotes, the
history and the Gallery/News press links (folded), tags, media and the
lyrics' pages, and the artwork typed by its file names (Release cover, Ad
poster, Article, …). **Bootlegs**
(`/bootleg:…`) get **Bootleg** (*Show the bootleg*): the tracklist, a table
per disc with each song's time, and a *Side* column where the page marks the
sides; the label, catalog number, time, format, source and sound in a
Bootleg card, the notes, and the Front, Back and Disc artwork. Pointing at
a link to a release, playlist or bootleg (Ctrl) previews it: its facts and
tracks; Space opens the window, where a release or playlist also has, folded,
its On The Tracks versions under each song, its Recording 'Live' Dates under
each disc (each date linked to its show), its Gallery/News press links, how
often its songs were played live, its notes and history, and the links to
its lyrics and media.

A **story page** (`/story:…`: a show's Storyteller words, and the speeches,
interviews, phone calls, podcasts, DJ sets and eulogies the wiki keeps the
same way) gets **Story**: its words as tables, one per part of the page —
**Moment** and **Song** for a show's words ("Intro to" · "Rave On"),
**Speaker** for an interview or a podcast, and **Words**. Above them the
Story card: the kind, the date, the show's own page (the script finds it
with one small request: a story page does not link it; an older story
named only by date and town lists that day's events), who compiled it, and
the tags. A story link's window names the kind, the date, how many moments
or turns the page has and who compiled it, and shows the page's own picture
(the E Street Radio and DJ-set banners) with its title; the Storyteller
badge most story pages carry is left out.

The setting is *Detail pages: events, songs, venues, people, releases and bootlegs as tables*. Switched off,
these pages stay as the wiki shows them, and their links still preview.

</details>

<details>
<summary>Brucebase Relations</summary>

Brucebase lists everyone Bruce Springsteen shared a stage or a studio with —
and family, friends and actors — at `https://brucebase.wikidot.com/stats:relations`,
in 28 letter tabs (0-9, A to Z, and "&" for band names with an "&"). It comes
with *Enable on the Brucebase song list*. The page gets a heading with the
usual toolbar and one button, **Relations**, which turns the tabs into one
table of the nearly 2,900 entries:

- **Name:** the name in reading order, linked to the person's or band's page:
  "Bryan Adams", "The Alliance Singers", "k.d. lang". A band whose name has a
  comma of its own ("Crosby, Stills & Nash") keeps it.
- **Sort name:** the name as the wiki lists it, "Adams, Bryan".
- **Type:** *Person* or *Band*, the column the wiki lists it in.
- **Letter:** the tab it is listed under.

Names keep their capitals as the wiki writes them; only the punctuation
becomes typographic ("D’Angelo"), see *Titles in MusicBrainz style* below.
Everything is on the page; nothing is fetched.

</details>

<details>
<summary>Brucebase stats pages</summary>

The wiki's other statistics pages (`https://brucebase.wikidot.com/stats:…`:
bootlegs by label, shows with circulating audio, the venues of a state, the
awards, the song counts of a tour, the performance counts per city, …) get the
usual toolbar with a button for each kind of content the page has. They come
with *Enable on the Brucebase song list*; nothing is fetched, the script reads
the page itself, and the wiki's page stays below, folded under *Brucebase page*.

- **List** turns the page's list of links into one table. The first column
  links each page and is named after what the list holds (*Song*, *Bootleg*,
  *Name*, *Event*, *Venue*, or *Page* for a mix); **Kind** says what each
  link is when the list mixes them (a gig, a rehearsal, a venue); a show's or
  a venue's title is split into **Date** (with its day, month and year
  columns), **Venue**, **City**, **State** and **Country**; **Tab** is the tab
  of the page it is listed under (the letter for an A–Z list). The wiki's
  sort forms are turned round — "Left Foot (The)" reads "The Left Foot",
  "Band, The" reads "The Band" — and song titles follow *Titles in MusicBrainz
  style*; resting the pointer shows the wiki's own text.
- **Tables** shows the page's own tables, one sub-table per tab or heading,
  the first one open. A row that names the rows below it (an awards ceremony,
  a letter of the alphabet) becomes a **Section** column.

A page with both kinds of content (songs by album) has both buttons; a second
press loads the page again for the other view.

- **Tours**, on a song's tour page (`stats:<song>-tour`): one row per tour —
  how often the song was **Played**, the tour's own number of shows (**Tour
  shows**), the **Share** with a bar, and the page's **Note** ("Excl. the
  first leg of …") — every tour, the ones it was not played on too, then the
  other known shows and the public tour rehearsals. A song never played on a
  tour has nothing to show and keeps the wiki's page.
- **Sessions**, on an album's studio sessions page
  (`stats:<album>-studio-sessions`, and each of its parts on its own): a
  sub-table per section and tab (*Released › Born To Run*, *Additional
  Recordings › Unreleased*, *Details › Version History*, *Details ›
  Timeline*, the potential album sequences), all open. Version History is
  one table of every take, its name split into **Song**, **Version**,
  **Take** and **Date** ("JUNGLELAND - V1 (August 1, 1974)"); what else the
  wiki says about a take ("radio mix", "[Demo]") stays with the version, and
  the wiki's note under each song is a **Note** column on each of its takes,
  a paragraph per line, folded to its first line.
  Above them the album and its release date, label, credits and overview.
  It comes with *Detail pages*; with that off the page gets
  **Tables**.

- **Releases**, on a discography page (`stats:discography-album`, `-retail`,
  `-single`, the specials, `-video`): one row per release the page lists —
  **Year**, the **Release** (a single's song page), its **Subtitle**, the
  **Cover**, **Released** (as a date where the wiki's allows, with its day,
  month and year columns), **Label**, and the **Section** and cover-strip
  **Tab** it is under. Resting the pointer on a cover shows it big; a click
  opens the viewer, and Shift+← → steps through the rows. The pages without
  a list of releases (the playlists, the main discography page) keep
  **List**.
- **Songs**, on the songs registered at the Library of Congress
  (`stats:songs-registered`): every **Title**, with its **Song page** where
  the wiki's song list has it — one request, for that list — and the
  registration record above.

The overview pages, the full song list (`stats:songs-list`; `stats:songs` has
the table) and the studio-session parts that are only text stay as the wiki
shows them, and their links still preview.

Links to three kinds of these pages preview (Ctrl): a song's tour page with
the song pages' setting (*Preview song pages on the Brucebase song list*) —
how often the song was played on tour and on how many tours, the other
shows, and in the window every tour with its count; an album's studio
sessions and a discography page with *Preview event, venue, people, release
and bootleg pages on hover* — the sessions' release date, label and album,
and in the window the overview, the credits and each table, folded, with its
first 100 rows ("N more rows on the page" after them); a discography's
number of releases and their years, and in the window the releases under
the page's own headings, each with its cover, year, release date and label,
the covers also as the window's pictures. The other stats pages (a tour's
song counts and shows, the lists, the menus, the playlist discographies)
have no preview.

</details>

<details>
<summary>Brucebase Recent changes</summary>

`https://brucebase.wikidot.com/system:recent-changes` is the wiki's log of
every edit. It comes with *Enable on the Brucebase song list*. The page gets
three buttons: **200**, **1,000** and **5,000** load the last 200, 1,000 or
5,000 changes into one table. The site's own list shows 20 at a time; the
buttons always load 200 per page (the most the site offers), and the site's
"Revisions per page" is set to 200 as well, so its own *Update list* matches.
The site's form still decides **what** is loaded: untick *ALL* and tick, say,
*new pages*, or pick a category, before pressing a button. The columns:

- **Page:** the page's title, linked to it, and a small **✎** button: what
  that revision changed, in the window — the page's *History* opened on this
  revision against the one before it, scrolled to the first changed line.
- **Category:** the part of the page's name before the colon (*gig*, *song*,
  *gallery*, …); empty for a page in no category.
- **Flags:** what changed, one row per flag, the site's letter and its
  meaning: N new page created, S content source text changed, T title
  changed, R page renamed/moved, A tags changed, M meta data changed, F
  file/attachment action. Filter it, or pick from its 📊 list. A change
  with two flags shows the first one and a ▶ toggle that opens the other,
  as MusicBrainz's list cells do; the column header's button opens or
  closes all of them.
- **Date** and **Time:** when, in your own time zone, as `2026-10-12` and
  `17:42:28`. **DD**, **MM**, **YYYY**, **Day** and **Month** (at the end of
  the table) split the date up as on MusicBrainz pages, and the 📊 lists of
  Date and Time offer the same sections as there: the year, month and
  weekday of the date, and the part of the day (morning, afternoon, evening,
  night).
- **Revision:** the page's revision number; 0 for a new page.
- **User:** who made the change, linked to their Wikidot profile (new tab).
- **Comment:** the change's comment, where there is one.

Each 200 changes is one request to the wiki, one after the other; 5,000 is 25
requests and takes a minute or so. A change made while they load can show up
twice.

</details>

<details>
<summary>discogs.com: masters, releases, artists, labels, submissions, users, ratings, shops, listings and searches</summary>

With ⚙️ Settings → *💿 Discogs* → *Enable on discogs.com* on (on by
default), a master, release, artist or label page on discogs.com gets a
section of its own above Discogs' page, with the toolbar and these buttons:

- **Master — Tracks:** the master laid out like a release's Tracks (below):
  one table per disc or record (a master has no format, so it is named by its
  positions: "Record 1 · 39:20", "Disc 2 · Lucky Town"), the credits as
  columns, and its **Videos** under the tracks (*Play* plays one in a row under
  it). Above the tables: "~ Master release by … (year)", **Notes**, **Details**
  — on the left **Master release** (year, the main release ★, the newest
  release, the number of versions), External links, Genres and styles and
  **Community** (Discogs' Statistics and For Sale boxes of the page: have,
  want, ratings, data quality; copies for sale, prices, formats); on the right
  **Credits**: who played what, on which tracks ("Guitar A1–B2, B4 · Harmonica
  A1"), the people on the most tracks first — and **Images**. Two requests:
  the master, and its first page of versions for their number; with ⚙️
  Settings → *💿 Discogs* → *Master page: the number of versions in the Tracks
  view* off, one.
- **Master — Versions:** every version in one table: a thumbnail,
  title, format, label, catalogue number, country and year; ★ marks the
  master's main release.
- **Release — Tracks:** the release laid out like a MusicBrainz release page,
  from one request:
  - one table per disc or record ("Disc 1 · CD · 49:50", "Record 1 · Vinyl
    LP · 39:20"; a vinyl record's two sides are one table, as on
    MusicBrainz), named after Discogs' heading when it has one per disc;
  - a heading inside a disc ("Cologne 13/02/1981", "Paris 05/02/1981" on a
    box of live shows) is a **band** above its tracks, as on Discogs' page:
    its name, how many tracks and how long ("8 tracks · 51:49"). A click on
    a band folds its tracks, a second shows them; a fold stays through
    sorting and filtering. On a computer the band stays under the column
    headers while its tracks scroll past; on a phone or tablet only with ⚙️
    Settings → *💿 Discogs* → *Tracks view: sticky section bands on touch
    devices*. With a filter on a band says "2 of 8 tracks", and a section
    with nothing left has no band. Sorted by another column the sections
    no longer run together: the bands step aside and each title shows its
    section as a small tag. The **Section** column (the same names as text)
    is hidden to start with: 👁️ Visible shows it, and its 📊 menu filters
    by section;
  - **#**, **Title**, **Artist** (a compilation's), **Length**, and the
    credits as columns, one line per name: **Instruments**, **Vocals**,
    **Producer**, **Engineer**, **Mixed by**, **Arranged by** and **Other
    credits** (writing, mastering, design, …). A track's own credits and the
    release's credits that name it ("A1 to A4, B2 to B4") both land on it;
  - **Release credits**: the credits that name no track (and any whose
    tracks Discogs gives in a form that doesn't match the tracklist, with
    that text);
  - above the tables, as on a MusicBrainz release: "~ Release by … (released:
    country)", **Notes** (closed to start with), **Details** (cards: on the
    left Release, External links, Genres and styles, Contributors and
    Community — Discogs' Statistics box with its links in two columns: have,
    want, ratings and the data quality, then last sold, low, median, high and
    the copies for sale (one column when the card is narrow); the Identifiers
    on the right) and
    **Images**, as a release's Cover art on MusicBrainz: chips for Discogs'
    Primary and Secondary images, ★ on the primary, Grid or By type (the
    choice is kept for every other site's detail page), and a click opens the
    images shown in the viewer. Labels, formats, the country, the
    year, genres and styles and the links in the notes are links, as on
    Discogs' page, with the same previews as the tables' links.
- **Release — Credits, versions:** five sub-tables: **Credits**, **Companies,
  etc.**, **Barcode and Other Identifiers** and **Other versions** (every
  other version of its master) — and **Videos** (Play, Title, Length, URL),
  when the release has videos: *Play* plays one in a row under it.
- **Artist — Show the whole discography:** one sub-table per Discogs role, in
  Discogs' order: **Releases**, the credits Discogs' API gives (*Credits:
  Producer*, …), **Appearances**, **Track appearances**, **Unofficial**; with
  type (master or release), title, artist, format, label, year, and how many
  Discogs users have and want it. Discogs' own split into Albums, Singles &
  EPs and Compilations, and credits such as written-by or instruments, are
  not in its API.
- **Label — Newest:** 500, 1,000 or 5,000 releases; **Oldest:** 500 or 1,000;
  **Then:** all of them. A large label has hundreds of thousands (Columbia:
  396,611), so "All" asks first how many pages that is.
- **Submissions — Show all submissions:** a list's submissions page (*Submissions
  from List*, `/submissions?mode=list&id=…`), in the flat view or the browser
  view: every submission in one table: **Artist** (a Discogs search link),
  **Title** (the release), **Changed by**, **Changed** (date and time; point
  at it for "6 minutes ago"), **Matched artist** (the list's artist the
  release matched) and **History** (its history page). These rows come from
  discogs.com's own pages, 100 a page, not from the API; pointing at the button
  shows how many pages. On this page the section sits at the very top, above
  Discogs' header. Discogs' own list on the page gets a **Matched artist**
  heading on its last column, and that column's artist name shows the card
  of a Discogs search for that artist (Discogs links it by name, not by id).
- **The thumbnails of Discogs' own lists** (an artist's discography, a
  master's versions, a label's releases, before any button is pressed): a
  rest on one shows every image of that release or master, as in our
  tables' Image column (one request for that row, with *Image column: all
  images of a row on hover* on); a click or **Space** opens the viewer
  instead of Discogs' gallery, and Shift+← → steps through the list.
- **History — Show the changes and the diff:** the history page of a
  release, master, artist or label (`/release/<id>/history`,
  `/master/<id>/history`, …, also with `?diff=N`), every page of it:
  **Changes** — when (date and time also apart), the user with their
  picture, the action, the note, the revision and *View changes*, which
  opens the preview window on that revision's changes —, and **Diff ·
  revision 8 → 10**: each part of the release (master, artist, label) in
  the revision the page shows, old and new, *Marked* "changed" where
  Discogs marked it. Read from the page itself.
- **Release image revisions — Show every image revision:** a revision
  page of a release's images (`/release/<id>/images/history?rev=N`, "Previous
  State of Images"): one sub-table per revision of the images, newest first,
  its heading the revision, when, who and the note (the page's own says
  "this page"); the images with a **Change** column against the revision
  before (**+ added**, **moved**, **→ primary**, **→ secondary**; an image
  it removed has its own greyed row, **− removed**). The edit history first
  (one request a page), then one request a revision, with your Discogs
  session.
- **Release images — Show every image:** a release's Images page
  (`/release/<id>/images`) and its image editor (`…/images/update`, Image
  history) get the same table: **#**, the image (hover for the card, click
  for the viewer), **Type**, **Uploaded by** with their picture,
  **Uploaded** (in your time zone, date and time also apart), **W × H** and
  **Size (KB)** (a number, so it sorts). Two requests: Discogs' API and the
  image editor's data, which needs you signed in to Discogs; signed out, the
  images and their types remain and the other columns stay empty.
- **User — Show the submissions / contributions / collection / wantlist:** a
  user's page (`/user/<name>`): their submissions (sub-tables **Releases**,
  **Artists**, **Labels**, the empty ones left out), contributions,
  collection and wantlist, from Discogs' API (no token needed; 642
  submissions are 7 requests). A button shows only when the page counts that
  list: an empty or private collection or wantlist has none. Columns as on the
  other Discogs pages, plus Discogs' **Status** (the collection and wantlist:
  **Added**). Here too the section sits at the very top.
- **Images of a master, artist or label — Show every image:** their Images
  page (`/master/<id>/images`, `/artist/<id>/images`, `/label/<id>/images`;
  a master's are its main release's): every image with **#**, the image
  (hover for the card, click for the viewer), its **Type** (Primary,
  Secondary) and **W × H** as Discogs serves it, from Discogs' API in one
  request. Who uploaded an image and when is known for a release's images
  only.
- **Search — Show all results:** a search page (`/search?q=…`), or a search
  by the page's filters without a search text (`/search?style_exact=…`,
  `?format_exact=Vinyl`, `?decade=1970&year=1975`): its results in one table
  (**Type**, **Title**, **Format**, **Label**, **Year**; the thumbnails with
  a Discogs token only), from Discogs' API, 100 a request. The style, genre,
  format, country, year and decade are sent to the API (a decade without a
  year as its ten years), and the sort by title, year or Have is kept.
  Anything else the page asks (another sort, a second style) the API cannot
  ask: it is left out, and the button's hover text and a note above the
  table say what. Discogs' API gives at most the first 10,000 results of a
  search; the button says so when there are more. Before you press it, the
  results Discogs shows already have their cards: rest on a title.
- **For sale — Show every listing:** a release's Marketplace page
  (`/sell/release/<id>`): every listing in one table, read from the page's
  own pages, 250 at a time, in the order you chose there: the **Item**,
  **Media** and **Sleeve** condition, the seller's **Comments**, the
  **Seller** with their **Rating** and number of **Ratings**, **Ships from**,
  the **Price** as listed, its **Shipping**, and **About**: the price in your
  currency as Discogs converts it, the column to compare.
- **Seller — Show everything for sale:** a seller's shop
  (`/seller/<name>/profile`): every listing in one table, read from the
  shop's own pages, 250 at a time, with the page's filters (format, price
  range, the shop search) and its sort. Discogs' item text ("Bob Dylan - Bob
  Dylan (LP, Album, Mono, RE, 180)") is split into **Artist**, **Title** (the
  release) and **Format**, and kept whole as **Item** (the listing). Also: the
  release's image (card and viewer), **Label**, **Cat#**, the community's
  **Rated**, **Have** and **Want**, **Media**, **Sleeve**, **Comments**,
  **Ships from**, **Price**, **Shipping** and **About**. An empty shop has no
  button.
- **Listing — Show all tracks:** one listing (`/shop/item/<id>`, where a
  `/sell/item/<id>` link takes you): the listed release as a release page's
  Tracks button shows it (a sub-table per disc or record, the credits as
  columns, its notes, facts and images above), with a **For sale** card
  first: the conditions, the price as listed, the page's shipping and total,
  the seller and their rating, where it ships from, the comments and when it
  was listed. Two requests: the listing and its release.
- **Collection / Wantlist — Show the collection / Show the wantlist:** a
  user's collection or wantlist as a page of its own
  (`/user/<name>/collection`, `/user/<name>/wantlist`, `/wantlist?user=<name>`,
  and your own `/mywantlist`), and their contributions and submissions pages
  (`/contributions?user=<name>`, `/user/<name>/submissions`): the same table
  as the user page's button for it, read from Discogs' API. The button names
  how many entries the page counts, and does not show when the page says the
  list is empty. Contributions come in the order the page shows them. The
  submissions page's own search box has no counterpart in the API: with a
  search in the URL, every submission is read, and the button and a note
  above the tables say so.
- **Ratings — Show all ratings:** a user's ratings page
  (`/users/ratings/<name>`): every release they rated in one table: a
  thumbnail, **Artist**, **Title**, **Format**, **Label**, **Cat#**, **Year**,
  **Rating** (1 to 5, sorted as a number) and Discogs' **Data quality**. Read
  from discogs.com's own pages, 250 a page (Discogs' API has no such list);
  your own sort on the page is kept. Pointing at the button shows how many
  pages. Here too the section sits at the very top.

The rows come from Discogs' API, 100 a request, one after the other: a
request every 2.5 seconds, or every second with your Discogs personal access
token (⚙️ Settings → *🔎 External link previews*). Discogs counts those
requests for your whole connection (or your token), not per tab, so all
your Discogs tabs share them; when Discogs says the minute's requests are
used up, every tab waits a minute and then asks again, and the status line
says so. With several Discogs tabs open, the token helps most. Pointing at
a button shows what it costs. Bruce Springsteen's discography is 68 requests, about 3
minutes without a token; more than 50 pages asks you first, as on
MusicBrainz. Discogs' own page stays below the section, each of its headings
(Tracklist, Credits, Videos, …) folded once the table is drawn: a click opens
or folds that part, a Ctrl+click all of Discogs' parts at once. As
everywhere, pressing a second button reloads the page, which then runs that
button by itself.

Titles link their Discogs pages, and so do the names in a track's credits
(one row each; a long list is collapsed, ▶ opens it). The 📊 dropdown knows
these columns as it knows MusicBrainz's: a track's **Credits** have *Credit
details - Role* (Backing Vocals, Guitar, Producer …) and *- Attribute* (the
words in Discogs' "[…]"), as the Instruments column; **Cat#** is one row per
catalog number with the *Catalog info* sections, as Catalog#; **Year** has
the Date column's sections (*Decade*, *Year*). Dates with a time (a
submissions list's *Changed*, a user's *Added* and *Last changed*) also come
as separate date and time columns, with the *Date info* and *Time info - Time
of day* sections. A plain click on any
link in these tables never leaves the page: with *Preview external links on
hover* on it opens the preview window there, otherwise — and with
Ctrl/⌘-click — a new tab. Discogs' lists name
artists and labels without saying which ones, so those link Discogs' search
for the name. A click on a thumbnail opens the artwork viewer on that row's
images at full size, every one of them (a master row: the master's own
images). The thumbnail shows at once with "Loading the full size…"; the
full images take its place when Discogs answers: one request per row, and
only for the rows you look at (a release you already previewed costs
nothing). **Pointing at a thumbnail** shows a card with every image of that
row — the primary one starred — as the Cover Art column does on
MusicBrainz; the first time it is one request for that row, which the
viewer then reuses (off: ⚙️ Settings → 💿 Discogs → *Image column: all
images of a row on hover*). In the viewer, ← → step through the row's images, Shift+← → through the rows; if
Discogs does not answer, the viewer says why and offers *Try again*. The
section starts at the window's left edge and is as wide as its widest
table; scrolled sideways, the toolbar and the bars stay in view.

With *Preview external links on hover* on, a Discogs link in the table or in
the page's content (not Discogs' header or footer) gets the same card and
window as on MusicBrainz, right away on the page as Discogs shows it, before
you press any of the script's buttons, and on the older pages (submissions,
a release's history, a user's ratings) too. A link to Brucebase there (a show,
a venue, a person, a song) gets Brucebase's own card. A user's name carries their own picture: in a
history it comes with the page; in a submissions list it is read from the
user's profile once their row is on screen (one request each, one at a time).
The 📊 list of that column shows each user's picture after their name too —
every picture known by then; opening it asks for none.
Pointing at a picture shows it larger in a card; a click opens it in the
artwork viewer at the largest size Discogs serves. On a submissions page a release title's window
opens with the release's **edit history** (see *Link previews*), then the
release as everywhere; once it has been read, the title's card shows the
last change too.

**MusicBrainz column.** With the userscript *Import Discogs releases to
MusicBrainz* (by murdos) installed, every table whose rows are releases,
masters, artists or labels gets a **MusicBrainz** column right after
*Title* or *Name*: a master's versions, a release's *Credits*, *Companies,
etc.* and *Other versions*, a discography, a label's releases, a
submissions list and a user's lists (not a tracklist, the identifiers or a
history). Each cell shows on one line the MusicBrainz entities linked to
that Discogs page, as that script's icons do on Discogs' own page: a yellow
search box (**R?**, **A?**, **L?**, **P?**, **G?**) for each kind with none,
which searches MusicBrainz for the name, then one icon per entity (grey: the
link has ended) and a count from two up. A company is looked for as a
MusicBrainz **place** first (a studio, a pressing plant), and its label is
not shown once a place is found. The links come from that script's own
memory first (only read, never changed), then from this script's own,
then from MusicBrainz in the background: 100 Discogs links a request, one
request a second, a spinner in each cell until its answer arrives. **▶ MB**
in the column's header shows the progress (pointing at it opens the
progress card) and asks again for rows that failed (⚠, also a click on the
⚠ itself). Answers are kept 90 days, "nothing found" 7 days, so a second
visit asks MusicBrainz nothing. Filter the column by a MusicBrainz ID; the
📊 section *MusicBrainz - Links* counts the links per row (*» MB links: 0, 1,
2 …*, and *pending* / *error* while lookups run) and rings the matched icons.
With *Preview linked entities on hover* on (🔎 LINK PREVIEWS ON MUSICBRAINZ),
pointing at a MusicBrainz icon (Ctrl held, unless *Show every preview on a
plain hover* is on) shows that entity's MusicBrainz card, read from
musicbrainz.org, and **Space** opens its window; a click on the icon opens the
window too, Ctrl-click opens MusicBrainz in a new tab. The same goes for that
script's own icons beside the names on Discogs' page, right away, and its icon
in front of the page's name in the script's own heading. That
window works as it does on MusicBrainz: **✎ Editing history ▾** (or **H**)
and **Live page** are there too. Both are MusicBrainz pages, which MusicBrainz
shows a script only with your browser's own musicbrainz.org session, so they
are read with your musicbrainz.org cookies (as when you open the page in a
tab). Its links open in the window and show their cards as on MusicBrainz —
a genre's tag, an edit, an editor, a documentation page. If the window says
MusicBrainz asked the browser to verify itself, open the page once in a tab
(↗), then press **⟳**.

**Barcode candidates.** A Discogs release that no MusicBrainz release links
yet keeps its search box. On a table of releases, **🔎 N** beside ▶ MB
counts them; a press asks Discogs for each one's barcode, formats and tracks
and searches MusicBrainz by the barcode. A MusicBrainz release whose
barcode, kind of media (CD, vinyl, cassette, digital) and track count agree
with it, where both sides know them, shows as a **candidate**: the release
icon in a dashed box with **≈** (**≈2** for two). It is not a link; its card
says what agreed, a click opens the release (for several, the barcode
search) on MusicBrainz, and **⧉** copies the Discogs address so you can add
it to the release's relationships yourself. A press asks for at most 25
releases (60 with your Discogs token), because Discogs limits its requests;
press again for the next ones. Each answer is kept for 7 days, so nothing
is asked twice, and 📊 "» MB links: candidate" keeps only the candidates.
Nothing is asked until you press.

Switch it off, or only the automatic lookups (then ▶ MB asks), in ⚙️
Settings → 💿 Discogs. Without that userscript the column never appears.

A table whose rows are releases (a master's versions, a release's other
versions, a label's releases, a user's lists and ratings …) also gets the
**Picard** column, as on MusicBrainz: open it with **▶♪** and each row whose
Discogs release has a MusicBrainz release gets a ♪ that loads that release
into Picard — rows still being looked up get theirs as soon as MusicBrainz
answers.

</details>

<details>
<summary>archive.org: search pages and items (the Internet Archive)</summary>

On an Internet Archive search page (archive.org/search?query=…, for example
everything with the subject "Bruce Springsteen" in 1975) the script adds its
own section above the site with one button, **Items**. It lists every item of
that search, the page's filters included, as one table:

- the item's picture, **Date**, **Title** (it opens the item on archive.org),
  **Venue**, **Source** (Audience, Soundboard, …), **Type** (Audio, Video,
  Text, …);
- what archive.org shows only when you rest on a tile: **Views**,
  **Favorites**, **Reviews** (their number and the average as stars),
  **Added**, **Size** in MB and **Collection**: one collection a line, each a
  link to its page on archive.org, named as archive.org names it ("Radio
  Nowhere", "Recordings of Independent Origin"). A cell with several has a ▶
  to fold them.

The rows come first by date (an item with two dates under its earlier one),
whatever the page itself sorts by. They come from the Internet Archive's
search API, 100 a request, one request a second, and after a page one more
for the names of the collections it brings that are new; a search of more than
10,000 items lists the first 10,000. A search of the texts' contents ("Search
text contents") gets no button: the API does not search those.

**Rest on a picture** in the Art column for a card with the item's own
pictures: the uploader's scans (a cover first, then back, booklet, discs), or
a video's stills; an item with neither shows archive.org's tile. The first
time it asks archive.org for that item, one request for that row only, the
same one the title's card and window use. A **click** (or Space while the card
shows) opens the pictures full size in the viewer: ← → step through them,
Shift+← → through the rows. **🖼** after the row count shows the whole table's
pictures as a gallery.

Wherever link previews are on, a link to an archive.org item
(archive.org/details/…) has a **card**: the date, venue, source, the number
of tracks and their running time, and the first songs. **Space** opens the
**window**: the item's facts, description, lineage and links (Brucebase and
Databruce open in the window), and the whole setlist with each song's length,
with a filter. Under the picture, **Images** shows every picture the uploader
added (cover, back, booklet, …); a click on one, or on the picture above,
opens them all in the viewer. A link to one track of a show opens the show's
window with that track marked. A video item shows its picture, thumbnails and
files. On an archive.org search page a collection's link has a card and a
window too, and so has archive.org's own result list before you press
**Items**: rest on an item's picture or title in any view (its menu bar and
header excepted). archive.org shows its own hover card there too; ours adds
the item's tracks, and Space opens its window.

With *Play archive.org tracks and videos in the window* on (the default),
each song has a **▶**, and a video a "Play here" tile: a click plays it in
archive.org's own player in the window. One track or video plays at a time,
YouTube's included; **Esc** or **■ Stop** ends it. Where a page does not
allow archive.org's player, a click opens the item on archive.org instead.

On an **item page** (archive.org/details/…, a show or a video) the script adds
its section above the page with two buttons, built like MusicBrainz's release
page:

- **Tracks** lists the show's songs, one table per disc (the files named
  "1-01. …", "2-01. …"; a tape or a single set is one table), each named with
  its format and running time: **#**, **Title** (it opens the track on
  archive.org, and has the item's card), **Length**, the **File** and its
  **Size**, a column for each copy archive.org made of it (**VBR MP3**, …,
  linking that copy), and **▶** to play it in archive.org's player. A video
  item lists its video files with a "Play here" tile.
- **All files** lists every file of the item, one row each: format, original
  or copy, what it was made from, size, length, MD5.

Above the tables the page is laid out like a MusicBrainz release: under the
title a line "~ Concert recording by … (date: venue)", then three sections
that fold like the release page's:

- **Description**, the uploader's text, closed to start with (as a release's
  Annotation);
- **Details**, the item's facts as cards in the look of the release page's
  Sidebar section: *Show* (date, venue, source, taper, who transferred it,
  running time), *Item* (identifier, files, size, uploader, date added,
  reviews), *External links* (Brucebase, Databruce, the download list, the
  metadata), *Collections* and *Lineage*. A click on a card's heading folds
  it; Ctrl+click folds every card;
- **Pictures**, the uploader's scans as tiles, as the release page's Cover
  art: type chips (Front, Back, Booklet, Medium, guessed from the file
  names) and Grid / By type; a click opens the pictures shown in the viewer.
  A picture named after a disc ("Disc 2.jpg") also shows as a small thumb in
  that disc's heading.

Both read the item in one request. Before you press a button, the item's own
page previews too: rest on its Brucebase link for the show's card.

Switches, in ⚙️ Settings → 🏛 Internet Archive: *Enable on archive.org*,
*Art column: the item's pictures on hover* and *Play archive.org tracks and
videos in the window*, all on by default.

</details>

<details>
<summary>setlist.fm: a venue's or an artist's setlists, a search, a setlist, a festival</summary>

On setlist.fm's list of a venue's setlists (setlist.fm/venue/…), an
artist's (setlist.fm/setlists/…), or a search for an artist's setlists
(setlist.fm/search?artist=…, with or without a tour, country, city or venue)
the script adds its own section above the site with one button,
**Setlists**. It lists every setlist of that venue, artist or search as one
table you can filter and sort; a search's section is named after its
choices ("Bruce Springsteen · Land of Hope & Dreams American Tour"). A search
by words (setlist.fm/search?query=…, such as "Bruce Springsteen" or
"artist:(Bruce Springsteen) tour:(…)") gets the same button; its table has
both **Artist** and **Venue**, as it can find many artists' setlists:

- **Date** (it opens the setlist on setlist.fm), **Artist** on a venue's list
  or **Venue** on an artist's (a stage at a venue shows both, each linked),
  **Event** when the setlist names one ("Jersey 4 Jersey", a festival), and
  **Tour** (setlist.fm's own link);
- **Doors**, **Start** and **End**, on a 24-hour clock, where someone
  entered set times;
- **Songs** and **Setlist**: the songs the list shows, at most 12 — "12+"
  means there are more. A ▶ unfolds a long Setlist cell.

The rows come from setlist.fm's own pages, 10 setlists each, one page after
another; a venue with 93 pages first asks whether you want them all (⚠️ High
Page Count). No API key is needed. The Upcoming Shows box is not part of the
table. With the setlist.fm API key set (🔎 EXTERNAL LINK PREVIEWS), the
table's setlist, artist and venue links get their card and window here too.
A **Tour** cell links setlist.fm's search for that artist's tour: its card
and window need no key, they read setlist.fm's search page itself (the window
lists its setlists with their set times, 10 at a time).
Before you press the button, setlist.fm's own list previews the same way: a
setlist's Tour link, the venue box's links (its website, Wikipedia) and, with
the key, a setlist's own link — on a search page too. On a setlist's own page
the artist and venue at the top, the Tour line and the covers and guests in
the song list preview the same way. The Upcoming Shows box's ticket links have
no card.

**A setlist's own page** (setlist.fm/setlist/…) gets one button, **Setlist**,
which lays the setlist out like a MusicBrainz release page, without asking
setlist.fm for anything (the page already holds the whole list):

- one table per set, named as setlist.fm names it ("The River", "Solo
  Acoustic"), else **Set 1**, **Set 2** …; an encore is **Encore** (**Encore
  1**, **Encore 2** … when there are more);
- the columns **#** (numbered on through the sets, as on setlist.fm; a tape
  has none), **Song** (its statistics on setlist.fm), **Cover of** (the covered artist;
  for a tape, the song's artist), **With** (each guest on a line of their
  own), **Tape** ("from tape"), **Info** (setlist.fm's notes: "acoustic,
  Bruce solo", "first time since 2019"), and **Play**: a click finds the song
  on YouTube and plays it in a row under it (with *Play YouTube videos in
  place* on). Covers and guests link their setlists on setlist.fm.
- Above the tables: "~ Setlist by … (date: venue)", setlist.fm's **Note**
  (closed to start with), and **Details**: on the left **Show** (date,
  artist, venue or festival, tour, how many setlist.fm users were there),
  **Set times** (where someone entered them) and **Setlist** (songs, sets,
  encores, covers, tapes); on the right **Guests** and **Covered artists**,
  the one on the most songs first, with how often ("Tom Morello ×2").

A setlist without songs yet has no button.

**A festival** gets a button on two pages:

- an edition (setlist.fm/festival/2025/…): **Setlists**, every setlist of
  the festival from the page itself, no request: one table per day
  ("Friday · 2025-06-27"), by scheduled time — **Time**, **Artist** (its
  setlist), **Stage**, **Attendees**. Above them: "~ Festival edition
  (dates: venue)", and Details: **Festival** (dates, the festival, venue,
  setlists, stages, attendances), **Stages** (each with its number of
  setlists) and **Most attended** (the ten with the most attendees);
- a festival (setlist.fm/festivals/…): **Editions**, every edition from
  setlist.fm's pages, 20 a page — **Year**, **Edition**, **Stages**,
  **Venues**, **Start**, **End** — with its facts (how often it took place,
  how many artists, attendances) and its **Artist charts** above.

A link to a festival or an edition — in these tables, on these pages before
you press a button, at the top of an edition's page — has a card and a
window without the API key: an edition's window lists its setlists by day,
with a chip per stage; a festival's lists its editions.

Switch, in ⚙️ Settings → 🎤 setlist.fm: *Enable on setlist.fm*, on by default.

</details>

<details>
<summary>The 🖼 gallery on these sites</summary>

On springsteenlyrics.com, jungleland.it, brucespringsteen.it, Brucebase and
discogs.com, a table with pictures (the Cover, Art, Photo and Image columns,
Brucebase's ringed Media icons, the 🖼 after a song's title) has a **🖼**
right after its row count, as MusicBrainz tables do. It opens a window with
every image of the rows that have already been read — by pointing at a row,
clicking it, or on an earlier visit. **Opening it asks the site for
nothing**: the rows read before come from this browser.

- **The rest** are one button away, and the button says what it costs:
  "Load the other 32 (about 35 s)". The pages are read one at a time, as
  pointing at each row would (about a second apart; on Discogs 2.5 s, 1 s
  with a token, and the button says both). A run of more than five minutes
  asks first. **Stop**, ✕ or Esc end the run; what has been read stays read,
  and the window says where it stopped when you open it again.
- **While it runs**, a bar shows the rows from this browser (hatched), read
  now, failed and still to go, with the counts under it and the last few
  pages in *Recent*. A page that could not be read says why and offers
  *Try again* (or *Retry N failed* at the end).
- **Type chips** (Front, Back, Booklet; Cover, Scan; Photo, Ticket, Setlist,
  News, Memorabilia; primary, secondary …) narrow the images; pick several to see
  any of them. **Compare two** puts two read rows side by side, one line per
  type.
- **A click on an image** opens the artwork viewer; ← → step through that
  row's images, Shift+← → through the gallery's rows. Esc closes the viewer,
  then the window. On a touch screen a tap outside the window closes it.
- **Move it** by its title bar (by touch too) and **resize it** from its
  lower-right corner. It opens there again, at that size, the next time;
  until you have moved or resized it once, it opens under its 🖼. It always
  stays inside the browser window, so the corner is always within reach.
- With a filter typed, the window covers only the rows the filter shows, and
  says so.

</details>

<details>
<summary>Titles in MusicBrainz style</summary>

On springsteenlyrics.com, jungleland.it, brucespringsteen.it and Brucebase
the tables write titles the way MusicBrainz writes English titles rather
than each site's own way — the collection, bootleg, record and lyrics
titles, the Brucebase song titles, and on a Brucebase year page the venues,
cities, countries (a country of USA stays as it is) and every song of
Soundcheck and Setlist. Two settings,
both **on** by default, under ⚙️ Settings → *🔤 Titles on the other sites*:

- **Write titles in MusicBrainz style:** capitals as MusicBrainz uses them:
  every word capitalised except, inside the title, *a, an, the, and, but, or,
  nor* and the short prepositions (*as, at, by, for, in, of, on, to, …*).
  "BORN IN THE USA" and "Born In The U.S.A." read "Born in the USA" and "Born
  in the U.S.A."; "(Version 2)" reads "(version 2)"; brucespringsteen.it's
  "BOSS AT HIS BEST (THE)" reads "The Boss at His Best". Acronyms keep their
  capitals (USA, NJ, MTV, U.S.A., and MusicBrainz's own list: YMCA, USSR,
  NBA, …), and a few names are always written MusicBrainz's way (iTunes,
  YouTube, TikTok, DJs). Version words such as "official video", "slowed",
  "sped up" or "reverb" in "( … )" are lower case, like "(version 2)". On a setlist only the song titles change:
  "(with Patti Scialfa)", set labels and bold or italic songs stay as they
  are. State stays as the wiki writes it, and so does a placeholder such as
  "[no title]".
- **Write typographic punctuation in titles:** ’ for an apostrophe ("Don’t",
  "Rock ’n’ Roll"), “double” and ‘single’ quotation marks, … for "...", — for
  "--", an en dash for a range ("1975–1985") and between the songs of a
  medley, a hyphen ‐ inside a word ("Freeze‐Out") and a date, ″ for inches.
  Brucebase Relations names get this too. **A filter then has to use the same
  characters:** "don't" no longer finds "Don’t".

Rest the pointer on a title that changed to see it as the site writes it,
above the title as shown, with the letters and marks that changed marked.
When the cell is also flagged as a ⚠️ warning or ❌ error (double-encoded
text on springsteenlyrics.com, say), the flags come first, above the
site's text. The rules are applied by machine, so a title that needs judgement — a word
used as part of a verb ("Stand on It"), an acronym nobody listed — can still
come out differently from MusicBrainz; "up" is always capitalised ("Held Up
Without a Gun"), and so is "on" in "Come On", "Hang On" and the like. A change
of either setting shows the next time a table is built.

</details>

<details>
<summary>Previewing the detail pages</summary>

Each row of these tables links to a page with more detail: a bootleg's
tracklist and scans or a song's lyrics on springsteenlyrics.com, an artwork
page's scans on jungleland.it, a record's tracklist on brucespringsteen.it, a
song's history on Brucebase. The preview shows that detail without leaving
the table.

It is **on unless you switch it off**, for each site separately, right under
that site's own switch in ⚙️ Settings:

| Site                     | Setting                                                      | The card shows                                                                                                                                              |
|--------------------------|--------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 🎸 springsteenlyrics.com | *Preview item and song pages on springsteenlyrics.com lists* | the tracklist by disc, the notes (lineage, edition), the artwork scans; on the lyrics index, the version and its type and date, the first lines of the lyrics, the song's info, its versions by type and how many releases, live releases and covers the page lists (a live version: its show, its release and that release's tracklist) |
| 🌴 jungleland.it         | *Preview artwork pages on the jungleland.it list*            | the uploader and the scans (front, back, discs, booklet)                                                                                                    |
| 💿 brucespringsteen.it   | *Preview record pages in the brucespringsteen.it database*   | the tracklist, the show each track comes from, the notes, the photo; on a record page also its songs (lyric versions) and shows (setlist, the records it is on) |
| 📚 Brucebase             | *Preview song pages on the Brucebase song list*              | the album it comes from, how often and when last it was played live, releases, the graph and lyric sheets                                                   |
| 📚 Brucebase             | *Preview event, venue, people, release and bootleg pages on hover* | when it was scheduled, who was on stage, the setlist, the images; a release's or bootleg's facts and tracks; Space: the whole setlist, the other shows there, the recording |

**Rest the pointer on a title** for a moment and a card opens beside it. If
you would rather move the pointer across the table without opening cards or
reading pages, switch off *Show every preview on a plain hover (without
Ctrl)* under ⚙️ Settings → *🔎 EVERY PREVIEW* (it covers the MusicBrainz link
previews too): then **hold Ctrl and rest the pointer on a title**, or rest the
pointer on the title first and then press **Ctrl**, and the card opens at
once.
This works on the page as the site shows it too, before you press any
button: rest the pointer on a song in Brucebase's own song list ("1945" on
*stats:songs*), a title on a springsteenlyrics.com or jungleland.it list, and
its card opens the same way (on a touch screen, a tap there still opens the
page; only the script's table opens the window).
The first time, it shows "Loading the detail page…" while the page is read in
the background. The script reads at most one page a second, and a page you
have already seen comes back at once: it is kept for 30 days (half a year on
jungleland.it and brucespringsteen.it, which barely change). The card's last
line says whether the page was fetched now or saved earlier. Moving the
pointer away closes the card, and so does **Esc**.

**Press Space** while the card is open to pin it into a window. A Space you
type into the filter box stays in the filter box. In the window:

- **‹ ›** or the **← →** keys step to the previous or next row of the table,
  in the order the table shows them; from a title on the site's own page, to
  the previous or next title you can see there (a hidden tab's are skipped).
- **Extracted** shows what the script read from the page, laid out for
  reading: the fields, the scans, the notes and the whole tracklist. Click
  the cover or a scan (or point at it and press **Space**) to open it in the
  artwork viewer (the same one as the
  release page's Cover art: zoom, ← → through every image of the page, grid,
  download; **Esc** returns to the window). Ctrl-click opens the image in a
  new tab instead. On Brucebase it also has the credits, the studio
  versions and the lyrics (each version followed by its "Visit
  SpringsteenLyrics.com …" link), and lists the releases one per line, the
  live releases apart; the song's intro under the title keeps its links (the
  writers, the original artist, the album), the card shows it as words. A
  link to the page you are on that only adds an `#anchor` (a jump within the
  page) shows no preview. A **springsteenlyrics.com song** has a window of its own,
  described next.

<details>
<summary>The springsteenlyrics.com song window</summary>

A song from the springsteenlyrics.com lyrics index (or any link to a song's
page) opens in a window laid out for reading:

- **On the left, what the version is.** The title, a coloured pill with the
  version's type (Album, Unofficial studio, Live, …) and **‹ N of M ›** to
  step through the song's other versions in the window. Below that are
  cards: the version (type, release, when and where it was recorded), or for
  a live version the show (date and weekday, venue, place, tour) and the
  release it came out on. More cards show how many versions the site has
  (with a bar by type) and how many releases, live releases, covers and
  movies. Then Info, the studio facts (the band with their instruments), the
  pictures, Credits and Request.
- **On the right, what you read.** A row of chips jumps to a section and
  opens it. Below the chips come the lyrics (a live version shows its show's
  tracklist above them), then each release with its tracklist, the other
  releases, singles, live releases, Live History, covers, movies and
  Available Versions.
- **Every section folds.** Click its heading to open or close it; Ctrl+click
  opens or closes all of them. Your choice is kept while the page is open.
- **The lyrics** are set as a lyric sheet, with a gap between verses and stage
  notes such as *[Spoken:]* in grey small capitals. A run of identical lines
  folds to one line with "× 9" (click it, or untick *fold repeats*, to see
  them all). **Copy** copies the lyrics as plain text.
- **Compared with the album version.** On any other version the window also
  reads the album version's page (once, when the window opens) and marks
  the lyrics: changed lines yellow (the changed words picked out, the album
  line in the tooltip), added lines green, and, if you tick the box, the
  album's missing lines crossed out. A chip says how many lines differ.
  **Side by side** shows both sheets; **Lyrics** shows them plain.
- **Tables** for Available Versions, the tracklists, the release, single and
  cover rows, and the live releases: type into the filter (what you typed
  is marked), click a header to sort (a third click restores the site's
  order), click a chip to keep one type or edition (Ctrl-click adds another).
  This version is marked with a ●. A song title opens its page in the same
  window, and **Backspace** comes back.
- **Live History** is one row per tour, its dates as small chips; a blue date
  opens that show's version in the window.
- **Double-encoded text.** springsteenlyrics.com serves some names
  double-encoded, such as "CalexÃ³ns" for "Calexóns". The window shows them
  repaired and marked (a light red tint, a wavy line and a small 🔤; in a
  table, a red edge on the cell), and the tooltip gives the site's text.
  A red banner lists the spots: the section and where in it ("Covers ·
  7 Lvvas · Note", "Lyrics · line 12"), and the garbled word over the
  repaired one. It lists three, then "and N more · show all". A click on a
  spot opens its section and scrolls to it, which flashes. A section's
  heading says how many it holds ("🔤 1 encoding error"), and its chip at the
  top carries a red count; a click on that chip goes to the section's first
  spot. **Copy report for the site maintainer** copies a list of every spot.
  The rows are also flagged as an ❌ ERROR (see
  [Warnings and errors](#warnings-and-errors)).

</details>
- **Live page** shows the site's own page inside the window. *Hide the site's
  navigation* removes the site's menus, header and footer so only the content
  is left. The page's own scripts do not run there: on Brucebase every tab is
  shown, one under the other, and an embedded video is a "▶ Watch on YouTube"
  link instead of a player (an embedded playlist links the playlist). A page you have just hovered opens without being
  read again. The page is trimmed as soon as its text is in, without waiting
  for its pictures.
- **⟳** reads the page again instead of using the saved copy.
- **↗** opens the page in a new tab.

Drag the window by its title bar and resize it from its lower right corner;
it reopens where you left it. **⤢** beside ✕ (or a double-click on an empty
part of the title bar) makes it fill the screen, **⤡** gives it its size
back, and the next window opens the same way. On a touch screen, where the
browser's corner cannot be dragged, a grip in that corner resizes it with a
finger. **Esc**, **✕** or a click outside closes it.

On a **touch screen**, there is no pointer to rest, so tapping a title opens
the window directly. Use **↗** to go to the page itself.

</details>

---

## On a phone or tablet

The script runs in any mobile browser that runs Tampermonkey (Firefox for
Android, for example), with or without that browser's *Desktop site* mode.
MusicBrainz itself has no mobile layout, so either way you get the desktop
page, zoomed out to fit the table, and you pinch to zoom in. A few things
behave differently from a desktop, on purpose:

- **Hover tooltips do not open on a tap.** A tap would open them but nothing
  could close them again, so they would stay over the page. That covers the
  rich tooltip on the action buttons, the artwork preview and its type tooltip,
  the Relationships tooltips and every "Liner notes" hover card. The buttons
  themselves work as usual.
- **The keyboard appears only when you tap a filter.** On a desktop the
  global filter is focused after the table renders, so you can type right
  away; a filter's ✕ puts the cursor back into it; and a column's 📊 dropdown
  opens with the cursor in its quick filter. On a phone each of these would
  raise the keyboard over the page, so none of them happens there.
- **Sticky Page Headers is off.** Pinch-zoom moves what you see independently
  of what the browser pins, so the bars cannot reliably stay in view. To try it
  anyway, tick *Sticky Page Headers on touch devices* in 📌 Table stickiness.
- **On springsteenlyrics.com a table you have shown cannot be zoomed out
  below 100 %.** That site is set up for phones, and with a table wider than
  the screen the browser would otherwise let what you see slide around inside
  a much larger page area: the heading with the buttons, the section bar and
  the column headers would stay behind instead of at the top. Zooming in still
  works, but while you are zoomed in those bars can slide out of view. When
  the table fits the screen again (turn the phone, or on a tablet), zooming
  out works as before.
- **The detail window can be made bigger.** Tap **⤢** beside its ✕ to fill
  what the screen shows (it follows when you zoom or pan; **⤡** gives it its
  size back, and the next window opens filled too), or drag the grip in its
  lower-right corner with a finger: the browser's own resize corner does not
  answer a finger.
- **The sidebar's ▶/◀ handle stays where you can tap it**, at the right edge
  of what you see, also when the page is wider than the screen and you have
  scrolled or zoomed.
- **A tap on a title opens the detail preview's window** on the sites where
  you switched the preview on (*Previewing the detail pages* under
  [Page-specific behaviour](#page-specific-behaviour)), instead of the page
  itself; the window's ↗ opens the page. The same goes for a link in a
  MusicBrainz table when *Preview linked entities on hover* is on (*Link
  previews on MusicBrainz* under [Page-specific behaviour](#page-specific-behaviour)),
  and for a link to another site when *Preview external links on hover* is on
  (*Previews of links to other sites*, same place).

Keyboard shortcuts need a keyboard, and dragging a column edge to resize it
needs a mouse.

## Troubleshooting

**The action button does nothing / the table never appears.** Check whether a
dialog is waiting for you — a large listing asks before fetching, and the answer
is a plain-DOM dialog rather than a browser one, so it may be behind something.

**Filtering stopped responding after a while.** Press the action button again;
it reloads the page and runs again from a clean start. That is what the second
press is for.

**The Relationships column is empty and nothing is loading.** It is collapsed —
large tables start that way on purpose. Press **▶🔗** in its header, or click a
single cell to load just that row.

**Cover art is missing for some rows.** "No artwork" and "the request failed"
look identical. The **⚠⟳** button's count tells you how many failed; pressing it
retries only those.

**A setting I changed had no effect.** A few settings only decide a *starting*
state — whether a column begins collapsed, whether strips begin closed — and do
not change a table already on screen. Reload the page.

**⚙️ Settings does nothing, and every setting seems to be back at its default.**
That is what a failed shared-library load looks like, and it is deliberately
quiet — nothing errors, the script falls back to built-in values and carries on.
The Settings Manager belongs to the library, so it is the visible symptom.
Reinstall `VZ_MBLibrary.user.js` from the same repository as this script.

---

*Found something this page gets wrong? The script's changelog is in the
Tampermonkey menu under 📜 ChangeLog, and issues belong in the
[repository](https://github.com/vzell/mb-userscripts).*
