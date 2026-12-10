# masinci.org: design

How the site looks and behaves, and the rules behind it. Read this before any UI work here, or on a site that
should look like this one.

Where it comes from: the comments and repeated patterns in `pages/static/style.css`, the comments in `site.js`,
`head.js`, `pismo.js` and the templates, `verzije.md`, and the user's own feedback in past sessions: their
messages, their answers to questions, and the session summaries (quoted where it was said in so many words). Nothing here is new: if a rule is here, the site already follows it.

**The code is the source of truth.** `pages/static/style.css` has every value; its sections are marked
`/* ---- Name ---- */`. `/stil/` (built from the files) shows the logo, every colour, the fonts and the icons. When
this doc and the code disagree, ask the user which is right and fix the other. A case not covered here: find how
the site handles the nearest thing and do the same. Don't invent a new pattern.

## Character

- **The board's layout in the Mašinci colours.** It started as the forum (nastava.mas.bg.ac.rs, phpBB
  prosilver): tables of forums, topics and posts, title bars, striped rows. Light theme: prosilver's blues with
  its red. Dark: ink blue with bordeaux.
- **Dense, like the forum** ("Sve je gušće kao na forumu"). Small text, tight rows, cards close together. Wasted
  vertical space is a bug ("this feels wasteful… take up less vertical space, but keep the intuitiveness").
- **Calm, not busy.** Few frames, few colours, no decoration. Pages that came out busy were calmed down ("upis
  pages look really busy, could you help calm them?", "looks too busy"). Calming the upis pages meant: fewer
  boxes, less bold, dates merged into one timeline, no duplicate table. Several marks of the same kind become one
  button that lists them ("remove the izvor marks, make just one button listing them").
- **Everything in the house style.** Content from elsewhere (cent, department sites, the faculty's wiki, news,
  mails, Teams) is redrawn in the site's own components. It must never look like raw HTML ("predmeti pages still
  look like raw html", "all pages are just rips from the website. make them beautiful like the rest"). Mails and
  Teams posts become board posts, replies as replies ("shouldnt look like emails"). The
  exception: an archived page keeps the original's *layout* (memory: match the source layout), but still in the
  site's fonts, colours and controls.
- **One site.** Anything new, or a sibling site, should feel like part of this one: same header, frame, cards,
  controls and footer.

## Tokens

All in `style.css` → "Colours" (`light-dark(light, dark)` pairs) and the first `:root`.

| role | token | light | dark |
|---|---|---|---|
| header, footer, title bars | `--head`, `--head-2` | #0076b1 | #011321, #0f2a3d |
| header text | `--head-fg`, `--head-dim` | #fff, #f2f7fa | #f0ebe7, #8ea4b5 |
| page | `--paper` | #f5f7fa | #010c15 |
| card | `--card` | #fff | #061826 |
| striped row, tinted box | `--alt` | #ecf3f7 | #0a2233 |
| hover / tap | `--hover` | #f6f4d0 | #0f2c42 |
| card edge / line inside | `--line` / `--line-2` | #cadceb / #e1ebf2 | #21394b / #17303f |
| headings / body / dim | `--fg` / `--text` / `--dim` | #28313f / #333 / #536482 | #f0ebe7 / #dcd6d1 / #8ea4b5 |
| links | `--link` | #105289 | #f0ebe7 |
| accent (lines, marks) / as text | `--accent` / `--accent-t` | #bc2a4d / #bc2a4d | #c22a4a / #f0ebe7 |
| big red fills | `--red`, `--red-2` | #bc2a4d, #9e1f3e | #8e0926, #c22a4a |
| buttons in the header (Traži, theme) | `--go`, `--go-2` | #105289, #0d4473 | #8e0926, #c22a4a |
| icons | `--slate` | #5a7a93 | same |
| icon circles, current nav item | `--icon-bg` | #e1ebf2 | #0d2638 |
| fields | `--field` | #fff | #031421 |

- Light on a first visit, whatever the system's scheme. Dark only once the theme button sets
  `html[data-tema="dark"]` (saved in localStorage `tema`, applied by `head.js` before the first paint).
- Old Safari (no `light-dark()`, before 17.5 / iOS 16) gets the light values from an `@supports not` block and no
  theme button. Keep that block in step with every colour change.
- **Fonts**: IBM Plex Sans (self-hosted variable, 400–700) for text, numbers and dates; IBM Plex Mono (400, 700)
  only for usernames, keys, the theme/script buttons and title bars. Both have Serbian Latin and Cyrillic. Plex
  Sans stops at 700: the `800` written in the CSS renders as 700, on purpose. No other fonts on the site ("include
  only fonts that are on the page").
- **Sizes**: body `400 .875rem/1.45` (14px). Page title `.mh h1` `800 1.25rem` (1.375rem when `.main` ≥ 700px).
  Card and section titles `800 1.125rem`/`.9375rem`. Secondary `.8125rem`, small `.75rem`. Title bars mono
  `.65625rem` uppercase, letter-spacing .12em. Labels uppercase `.6875–.71875rem`, .06–.08em. Numbers
  `tabular-nums`. Sizes match across places that sit side by side ("make the font the same size as forum
  buttons").
- **Spacing**: `--gap` 12px, 16px from 900px. `--r` 6px.
- **Radii**: cards `var(--r)`. Buttons and fields 8px; buttons inside a header card 7px. Small cards (`.rs-card`)
  10px. Badges and tags 4px. Round pills (`.chip`, the order buttons, stat pills) 11–14px. Icon circles 50%.
  Dialogs 14px. A new control takes the radius of the control it is most like. The user has rejected roundings
  that didn't fit twice ("i dont like how rounded the filter and group buttons are… make them fit the website",
  "make all the pills… have the rounding fit the website").
- **Breakpoints**: 420 (no Traži button), 760 (header: name and subtitle, labels on the buttons), 900 (side panel
  vs. tab bar; `--gap` 16). Content inside `.main` changes with `@container main`, not the viewport. Mobile
  first.

## Layout

- **Header** (`.hd`, base.html): sticky, `--head` with a 3px `--head-line` bottom border. Left the brand: the logo
  mark (a button, not a link; a tap redraws it and reloads) and the name with its subtitle "Mašinski fakultet, na
  jednom mestu" (subtitle on wide screens; on a phone the name slides in over the bar for 3 s after a tap).
  Middle the search (`.cmd`, white card with the Traži button). Right the Lat/Ćir and theme buttons in a card
  that has the same corners, colour, height and padding as the search bar. Wide screens: equal side columns so
  the search is centred.
- **Frame** (`.frame`): max 1560px, `--gap` around and between. From 900px a 280px side panel (`.side`, one card,
  sticky under the header) plus `.main`. Content is cards, `--gap` apart.
- **Side panel**: page links (`.snav`: 40px rows, current page `--icon-bg` and bold), then the followed subjects
  and the teacher of the day, all fitting the screen. On a phone the panel is not one box: the links become a
  fixed **bottom tab bar** (5 tabs, 22px icons, short labels, current tab in the accent) and the other parts
  become blocks of the page, shown only where they help.
- **Crumbs** (`.crumbs`) above the page title: Početna › … › the page (bold). Under them "Nazad: <page>" to the
  page this one was opened from. Neither on a phone: the phone's Back and the tab bar do it ("remove the
  breadcrumb back buttons on phones, looks goofy"). The home page has no title and no crumbs.
- **Page heading** (`.mh`): title and a dim subline; or as a card with an icon tile, the name and counts as pills.
- **Footer** (`.ft`): the header's blue with a 3px top line. Links left (Statistika, O sajtu, Šta je novo,
  Privatnost, Kontakt, Uklanjanje), the "Provereno…" note under them, the waving credit on the right. On a phone:
  the credit on top, the links in a 2–3 column grid, the note under a line.

## Components

- **Card**: `--card`, 1px `--line`, radius `var(--r)`. A list card (`.fb`) has a **title bar** (`.fb__h`: `--head-2`,
  white mono uppercase) and rows (`.fr`: 36px icon column, striped `--alt`, `--hover` on hover, `--line-2`
  between). Every table uses the same columns, so icons line up from one table to the next.
- **Row icon** (`.fr__i`): 32px circle, `--icon-bg`, `--slate` icon. As far from the row's left edge as from its
  top and bottom.
- **Buttons**: `.btn` (38px, 8px radius, `--card`, `--line` edge; hover `--accent` edge and text). `.btn--pri`
  filled `--red`. A red *outline* means "selected" or "needs you": never on an ordinary button ("the button is
  red with a red outline, looks like its selected"). An action is a real button, not a small text link ("put
  'original' link button as a real button… instead of a little link").
- **A way in, and a second one beside it**: the main way into a list (Arhiva on /nastavnici/) is filled in the
  header's blue, with its count; a second way beside it (Katedre) is the same size, a plain white `.btn`.
- **Pager** (`.lp`): low-key. Plain numbers, a tint on hover, the current page in the accent, bold, with a line
  under it. No boxed buttons.
- **Divider with text** (the archive's milestones): the text centred, a horizontal line on each side ("text should
  be centered with two horizontal lines left and right"), the lines `--slate` so they show on a phone.
- **Pills**: `.chip` (accent outline, filled on hover), `.order button[aria-pressed]` (filled accent when on),
  stat pills in `--icon-bg`.
- **Tags and marks**: outlined, never filled red (filled red reads as a warning). `.src` per source in its own
  colour (cent red, Teams purple, Moodle orange, webmail slate), `.gone`, `.ext`; `.tag` is the one filled mark.
  Badges 4px radius.
- **Tabs**: plain, the current one underlined; the accent is for what is picked.
- **Folds**: the house fold (`<details>`, a chevron turning right → down, height easing via
  `::details-content` + `interpolate-size`, a clip margin so focus rings aren't cut). Long lists show the first
  5 (or 10) and a toggle; the toggle is a checkbox, no script.
- **Dialogs** (`.leave`): 14px radius, `--card`, backdrop `rgba(1,19,33,.5)`. They leave the way they came, faster;
  the backdrop fades with them.
- **Fields** (`.field`, every text box and select): 36px tall, `--field`, 1px `--slate` edge (an input's edge
  needs 3:1; `--line` is ~1.4:1), 8px radius, the edge `--accent-t` on focus. Text 16px, `.875rem` from 900px,
  but 16px again on any touch screen.
- **Notes and warnings**: a tinted box (`.rs-note`: `--alt`, `--line` edge) or plain text in a heavier weight.
  Never a stripe ("i dont like these cards with vertical red lines on the left, make them follow website
  aesthetics"), never a decorative red line or drop shadow ("remove the red line and dropshadow").
- **Text from elsewhere** (`.prose`, max 78ch): paragraphs with gaps, headings `800 1.0625rem` as the wiki
  pages', tables with row lines only. Photos spaced from the text and rounded; a caption small under its photo;
  galleries as a grid (2 a row on a phone); YouTube and Facebook videos as link cards.
- **Photos of teachers**: 300px wide, JPEG quality 85, 4:2:2. They fade in once loaded, and a photo seen before
  doesn't fade again. No photo: the silhouette icon, faint, not initials.
- **Empty states**: an icon, the text and where to go instead. Not a grey one-liner. An empty subject gets a card
  as tall as four rows with a line from `QUIET`.
- **Icons**: one sprite, `icons.svg`, inline in every page (`<svg class="i"><use href="#i-…">`). 24px grid, line
  icons, `stroke-width 2`, round caps and joins, `currentColor`. Letters inside icons (MI, ITM) are drawn in the
  same lines, not set in a font, and in proportion ("MI and ITM letters shouldnt be font, they should be drawn like
  others"). Every katedra, smer and subject gets its own icon; none: the book. Sizes: 15px in buttons and crumbs,
  16px in small controls, 19px in the side panel, 20px for a phone's control icons, 22px in the tab bar. Icons
  are centred in their box (checked more than once).
- **Logo**: the faculty's mark redrawn in the icons' line (frame, diagonal, M, horizontal; masks leave gaps where
  lines cross). White on the light header, slate with a `--wave` M on the dark. Its draw animation: 1.65 s,
  reversed then forward on a tap.

## House rules

**Edges and lines**
- A card's edge has one line: its own border. Dividers go *between* items (`border-top` plus
  `:first-child { border-top: 0 }`, about 15 places in style.css). No line doubling a card's edge, no lone line
  left at a card's top or bottom.
- No one-sided lines on boxes: no side stripes, no top or bottom rule used as decoration. A box has a full border
  or none. Full-width bars (header, footer, tab bar) are not boxes.
- Tables: row lines only, no grid of boxes. Only the board's own count columns have a rule before them.
- Shadows only on what floats above the page: the header's search and button cards (`0 1px 3px`), the search's
  dropdown (`0 8px 24px`), the slim bars over the tab bar, an Izdvojeno card lifting on hover. Never on a card,
  a notice or the tab bar ("remove dropshadow from behind bottom bar on mobile", "remove the red line and
  dropshadow").
- Inside a card the lines are `--line-2`; a card's edge is `--line`; with `prefers-contrast: more` the hairlines
  become `--slate`. A separator that already exists is copied for a new one ("separate the section with a
  horizontal line, like there is one under the notifications thing").

**Corners and scrollbars**
- Rounded corners stay rounded while something scrolls. The scrolling part sits inside a rounded box with
  `overflow: hidden`, so the box clips the scrollbar; a fixed top or bottom part stays outside the scroller, so
  the bar runs between them, clear of the corners (`.cmd__list` + `.cmd__scroll`, `.side` + `.filters`). A missed
  case was a bug report ("right side of search results card doesnt have rounded corners").
- A rounded end is never cut off ("why the bottom cutoff to the rounded end?").
- Scrollbars in the site's colours: thumb `--scroll`, inset 3px, 6px radius; transparent track in boxes; thin in
  the side panel. The page's bar starts under the header and stops above the footer ("make the scroll bar not go
  through the header and footer"), and changes colour with the theme circle.
- The page never changes width when a scrollbar appears, anywhere ("make it so the website doesnt change width
  when the scrollbar appears, anywhere"): Chromium always shows the bar; Firefox lays the page out at 100vw and
  pads by the measured bar width (`--sbw`).

**Spacing and alignment**
- One gap everywhere: between cards across and down, and from the header, the window's sides and the footer
  ("make the padding between the cards uniform on all axis, and make the padding from the sides of the window and
  the header equal too", "make the final gap between cards on main page the same as on the rest of the website").
- Padding is even: a box's sides as its top and bottom unless there is a reason ("padding from the left and right
  edge are bigger than top and bottom. make the padding uniform", "the same padding on the right as top and
  bottom").
- Things in a row are centred on each other vertically ("the button and text in that card arent aligned to middle
  properly"). Controls that sit together share height, radius, colour and padding.
- Cards in one grid are the same width; small cards as wide as big ones ("why are the small cards not the same
  width as the big ones? come on man").
- Matching columns line up from card to card down the page (Kontakt's e-mail and phone columns, the tables'
  icons).
- Rows of a list are the same height; a short one is as tall as a two-line one, its content centred.
- Text never runs into an icon or a badge, at any length ("fix this for good"): reserve the room.
- A count goes inside its button, not as a bubble on the corner.

**Overflow and text**
- Wrap rather than scroll sideways ("a sideways scroll looked cut off"). A table wider than a phone scrolls inside
  its card, never the page.
- On a phone, shorten labels rather than wrap them: MI, ITM, Ind. 4.0, "Uklanjanje", "Osnovno" (the full text on
  wide screens or when opened).
- Long names end with an ellipsis and keep the full text in `title`; the page's own name gives way first. E-mails,
  phone numbers and dates never wrap.
- Dates as the board writes them: `08.11.2026.`; times in the reader's own zone.

**Colour use**
- The accent marks what is picked, current or new (the red dot). Hover turns text `--accent-t`.
- No red on the light theme's blue (header, calendar banner): hovers there stay white or go to `--go`. Hover
  colours are checked in both themes ("white text on dark blue background becomes dark red?").
- Dark theme: small text is never red; `--accent-t` is the text colour there.
- Contrast: text ≥ 4.5:1, lines and marks ≥ 3:1 on `--card`, in both themes.

**Touch**
- Hover effects (lift, border) only in `@media (hover: hover)`: on a phone a tap leaves `:hover` stuck. A tap shows
  the hover colour on `:active` instead of the browser's grey flash (`-webkit-tap-highlight-color: transparent`;
  iOS needs a touchstart listener for `:active`).
- Finger targets ≥ 44px. Fields 16px on touch screens, or iOS zooms in.
- On a phone, show only what helps on that page: no teacher of the day under a post, no Moji predmeti card where
  it pushes the page down. Check every change on a phone for crowding ("now audit it on mobile, feels very
  crammed").

## Motion

- Everything pressable presses: `scale(.97)` over 100ms. Small cards lift 1px with an `--accent` edge on hover
  (hover devices only).
- Fade, don't resize or slide: rows fade out and back in where they land, nothing slides past anything ("make the
  icons fade too instead of resizing"). The card's height moves one way, with the fade.
- The fade runs *with* the movement, not after it ("looks stupid, it fades out almost when the animation is already
  done").
- Smooth on a mid-range phone (the user's Nothing Phone): no stutter, no lag. Animations wait for frames, not
  timers; heavy ones get their own layer; the footer wave pauses off screen ("on mobile, the going down animation
  lags", "oas itm has a stutter").
- The page never freezes for an animation ("make the day night theme not pause the whole page").
- Theme switch: a screen-sized circle on a valley's path (view transition, 650 ms, `cubic-bezier(.65,0,.35,1)`);
  the scrollbar changes as the circle crosses it.
- Between pages: the old page stays until the new one can paint (`@view-transition`, `rel=expect` blocking
  render), so there is never a blank or half-built frame.
- Teachers' photos fade in once loaded; one seen before doesn't fade again.
- The footer credit waves letter by letter (3.2 s, as valjdakosta.com's header), forever: it never winds down
  (paused only while off the screen). The same wave on the failed-update banner at half height.
- The Android app's overscroll stretches the content only; the header and the tab bar stay put. A fling into the
  top or bottom gives a short stretch at its speed.
- Everything off under `prefers-reduced-motion`.
- Before calling any animation done, look at it: a slowed Playwright frame sheet (memory:
  check-animations-visually). The user reviews logo and animation changes before anything is rebuilt.

## The first frame

- No flash and no jump: saved choices (theme, script, followed subjects, the picked schedule, the star, the teacher
  of the day, "Nazad") are set before the first paint by inline calls after their elements (`head.js`), not after
  load.
- The first frame waits for the page (by default the footer; a long list names its 20th row, so it waits for a
  screen only).
- Content that comes later takes its room from the start, so nothing under it moves.

## Without JavaScript, and old browsers

- Every page works without `site.js`. What needs a script is not shown (search, script and theme buttons, the
  star, grouping), folds are open, and a box that can't search says why. It must not look broken while the
  script is loading either.
- iOS 16 / Safari before 17.5 work, in the light theme.

## Words

- UI text: casual Serbian, Latin by default (Cyrillic through the Lat/Ćir button). English tech words as people
  say them: browser (never pregledač), fajl, link, update, scroll, thread, footer, side panel.
- Short labels.
- Patch notes (`verzije.md`): its own rules at the top of that file.

## Working on the design

- Plan with the user first, one question at a time. Show Serbian UI text before committing it.
- Check every change in both themes, on a phone width and a wide one, in the local preview (never build into
  `pages/.build`). Compare with a screenshot, not from memory.
- "Looks bad" is about the look, not the form. Ask what looks bad and change only that. The calendar card was once
  turned into a section on "looks bad", and the user wanted the card back ("i liked it being a card"): only its
  dark colours were wrong.
- A new colour or size comes from one already on the site ("much lighter grey please, like the columns of stats
  card").
- Numbers the user gives (timings, sizes, distances) are exact. Don't round them or reinterpret them.
- Before replacing a logo, an icon or an animation, show it and let the user review it.
- A rule the user gives that isn't here yet: add it here, in this file, with the user's words.
