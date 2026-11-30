---
name: Visites
description: A private visiting rota stitched like a shared crochet blanket.
colors:
  wool: "#2b2140"
  wool-2: "#3a2d55"
  wool-ink: "#f4eff8"
  ground: "#efeaf3"
  card: "#fff"
  ink: "#2b2140"
  muted: "#675b78"
  line: "#e3dcea"
  mustard: "#e3a52b"
  mustard-soft: "#fbedd0"
  mustard-ink: "#6b4a0c"
  teal: "#1f7a74"
  teal-soft: "#d5ecea"
  teal-ink: "#0f4f4a"
  plum: "#8d5aa8"
  plum-soft: "#ecdff3"
  plum-ink: "#55296a"
  cherry: "#c8324b"
  cherry-soft: "#f9dfe3"
  cherry-ink: "#8a1d30"
typography:
  display:
    fontFamily: "'Bricolage', ui-rounded, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "clamp(2rem, 9vw, 2.8rem)"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "-0.02em"
    fontVariation: "'opsz' 96"
  headline:
    fontFamily: "'Bricolage', ui-rounded, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "clamp(1.55rem, 5.6vw, 2.4rem)"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "-0.02em"
    fontVariation: "'opsz' 96"
  title:
    fontFamily: "'Bricolage', ui-rounded, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "1.3rem"
    fontWeight: 800
    lineHeight: 1.1
    fontVariation: "'opsz' 96"
  numeral:
    fontFamily: "'Bricolage', ui-rounded, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "1.15rem"
    fontWeight: 800
    lineHeight: 1
    fontFeature: "tnum"
  body:
    fontFamily: "'Bricolage', ui-rounded, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.45
    fontVariation: "'opsz' 16"
  label:
    fontFamily: "'Bricolage', ui-rounded, system-ui, -apple-system, 'Segoe UI', sans-serif"
    fontSize: "0.85rem"
    fontWeight: 700
    lineHeight: 1.45
rounded:
  cell: "12px"
  rs: "14px"
  r: "22px"
  sheet: "28px"
  shell: "30px"
  pill: "99px"
spacing:
  cell-gap: "6px"
  stack: "12px"
  panel: "18px"
  page-x: "16px"
  page-x-wide: "24px"
components:
  button-primary:
    backgroundColor: "{colors.wool}"
    textColor: "#fff"
    rounded: "{rounded.pill}"
    padding: "10px 20px"
    height: "46px"
  button-primary-hover:
    backgroundColor: "{colors.wool-2}"
  button-primary-sm:
    backgroundColor: "{colors.wool}"
    textColor: "#fff"
    rounded: "{rounded.pill}"
    padding: "8px 14px"
    height: "40px"
  button-teal:
    backgroundColor: "{colors.teal}"
    textColor: "#fff"
    rounded: "{rounded.pill}"
    padding: "10px 20px"
    height: "46px"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "10px 20px"
    height: "46px"
  button-ghost-hover:
    backgroundColor: "{colors.ground}"
  button-danger:
    backgroundColor: "{colors.cherry}"
    textColor: "#fff"
    rounded: "{rounded.pill}"
    padding: "10px 20px"
    height: "46px"
  month-nav:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.ink}"
    rounded: "{rounded.rs}"
    size: "46px"
  day-square:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.ink}"
    rounded: "{rounded.cell}"
  day-square-full:
    backgroundColor: "{colors.wool}"
    textColor: "{colors.wool-ink}"
    rounded: "{rounded.cell}"
  tag-mustard:
    backgroundColor: "{colors.mustard-soft}"
    textColor: "{colors.mustard-ink}"
    rounded: "{rounded.pill}"
    padding: "5px 12px"
  tag-teal:
    backgroundColor: "{colors.teal-soft}"
    textColor: "{colors.teal-ink}"
    rounded: "{rounded.pill}"
    padding: "5px 12px"
  tag-plum:
    backgroundColor: "{colors.plum-soft}"
    textColor: "{colors.plum-ink}"
    rounded: "{rounded.pill}"
    padding: "5px 12px"
  tag-mine:
    backgroundColor: "{colors.cherry}"
    textColor: "#fff"
    rounded: "{rounded.pill}"
    padding: "5px 12px"
  badge:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.muted}"
    rounded: "{rounded.pill}"
    padding: "7px 12px"
  badge-in:
    backgroundColor: "{colors.cherry-soft}"
    textColor: "{colors.cherry-ink}"
    rounded: "{rounded.pill}"
    padding: "7px 12px"
  chip:
    backgroundColor: "rgba(255,255,255,.1)"
    textColor: "{colors.wool-ink}"
    rounded: "{rounded.pill}"
    padding: "8px 14px"
    height: "40px"
  panel:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.r}"
    padding: "{spacing.panel}"
  shell:
    backgroundColor: "{colors.wool}"
    textColor: "{colors.wool-ink}"
    rounded: "{rounded.shell}"
  sheet:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sheet}"
    padding: "22px 20px"
  input:
    backgroundColor: "#fff"
    textColor: "{colors.ink}"
    rounded: "{rounded.rs}"
    padding: "11px 14px"
    height: "48px"
  note-mustard:
    backgroundColor: "{colors.mustard-soft}"
    textColor: "{colors.mustard-ink}"
    rounded: "{rounded.rs}"
    padding: "10px 12px"
  info-teal:
    backgroundColor: "{colors.teal-soft}"
    textColor: "{colors.teal-ink}"
    rounded: "{rounded.rs}"
    padding: "12px 14px"
  mine-date:
    backgroundColor: "{colors.cherry-soft}"
    textColor: "{colors.cherry-ink}"
    rounded: "{rounded.cell}"
    size: "44px"
---

# Design System: Visites

## Overview

**Creative North Star: "The Shared Blanket"**

Every visit is one more stitch in a blanket that everyone is crocheting together. The month is laid out as a blanket of rounded granny squares on a heather-lilac ground; each square gains yarn-coloured rings as its afternoon fills, and the days you have signed up for carry a dashed cherry stitch drawn around them. The interface is warm, chunky and tactile, never clinical: an aubergine wool shell at the top, white cards resting softly on the lilac ground, and pill-shaped name tags in yarn colours so you can see who else is going.

Density is low and touch-first. Tap targets sit at 40 to 48px, type is set at a 17px base in a single heavy-capable grotesque, and the layout is one column on phones and two columns from 900px. Colour always works with a second signal (rings stack in count and thickness, closed days are hatched and struck through, full days invert to aubergine), so meaning never depends on hue alone.

The world rejects the white booking calendar with a single blue accent and a list of identical "Reserve" buttons. Yarn colours here have jobs; none are decoration.

**Key Characteristics:**
- Aubergine wool shell with rounded bottom corners, carrying title, photo ring and the week's companionship count.
- The calendar as a 7-column blanket of rounded squares that fill with stacked inset rings.
- Mustard, teal and plum as the three working yarns; cherry as the colour of "you".
- One family, Bricolage Grotesque, used heavy (800) for headings and numerals.
- Pills everywhere a person or an action appears: buttons, tags, badges, chips.
- Soft, low lift on cards; no hard edges, no hard shadows.

## Colors

A dark aubergine wool and a pale heather ground, worked with three yarn colours and one cherry thread, each with a soft fill and a deep ink partner for text.

### Primary
- **Aubergine Wool** (wool): the shell behind the header and the join screens, the primary button, a full day's square, the toast and the selected-day outline. It is also the body text colour (ink shares its value), so the world reads as one dyed fabric.
- **Lighter Wool** (wool-2): hover state of the primary button, the photo placeholder and the squares of the decorative blanket on join screens.
- **Wool Ink** (wool-ink): text on the aubergine shell and on full day squares.

### Secondary
- **Mustard Yarn** (mustard): the first ring a day gains, the highlight number in the companionship line, text selection and the keyboard focus outline. Its soft fill (mustard-soft) with deep ink (mustard-ink) carries the day note and the first colour of name tags.
- **Teal Yarn** (teal): the second ring, the "free places" hint, the teal action button (notifications, WhatsApp invite, export) and checkbox accents. teal-soft / teal-ink carry info panels and the second tag colour.
- **Plum Yarn** (plum): the third ring and the ring around a full day, input focus border and the scrollbar thumb. plum-soft / plum-ink carry the third tag colour.

### Tertiary
- **Cherry Thread** (cherry): your own visits. The dashed stitch ring on your days, your name tag, the "you're in" badge, the date tile in "My visits" and the legend swatch. Also the confirm button of destructive dialogs. cherry-soft / cherry-ink carry the badge and date tile; cherry-ink colours inline error text.

### Neutral
- **Heather Ground** (ground): page background, unfilled day squares, month arrows, neutral badges and ghost-button hover.
- **Card White** (card): panels, the bottom sheet and the "mine" legend swatch.
- **Muted Heather** (muted): secondary text, weekday labels, legend, fine print, slot end times.
- **Stitch Line** (line): slot dividers, input borders, ghost-button inset outline and the outline of out-of-range days.

### Named Rules
**The Yarn Has a Job Rule.** On the calendar and in day lists, mustard, teal and plum mean occupancy, in that order: one ring per third of a day's capacity (up to one third, up to two thirds, more), and the same three cycle through visitor name tags by seat position. Elsewhere they appear as the blanket's own yarn (the portrait ring, the companionship knots, the join-screen blanket) or in the fixed functional roles listed above (mustard focus, selection, day note and count highlight; teal utility actions, info and free-place hints; plum input focus and scrollbar).

**The Cherry Is You Rule.** On the calendar and in day lists, cherry marks the current visitor's own visits and nothing else. Outside that, cherry appears only on the confirm button of a destructive dialog and as one of the yarns in the join-screen blanket motif.

**The Two Signals Rule.** Every state carried by colour also changes form: ring count and thickness, hatching plus strike-through for closed days, inversion for full days, a dashed outline for your days, a check icon in the "you're in" badge.

## Typography

**Display Font:** Bricolage Grotesque, self-hosted variable 400 to 800 with optical size, declared as 'Bricolage' (with ui-rounded, system-ui, -apple-system, 'Segoe UI', sans-serif)
**Body Font:** the same family
**Label/Mono Font:** the same family; no mono

**Character:** One friendly, slightly quirky grotesque does everything. Heavy weight and a large optical size give headings and numerals a chunky, hand-made presence; the small optical size keeps body text open and calm.

The root size is 17px, so every rem and clamp below resolves against 17px, not 16px.

### Hierarchy
- **Display** (800, clamp(2rem, 9vw, 2.8rem), 1.1, -0.02em): the title on the join and admin sign-in screens.
- **Headline** (800, clamp(1.55rem, 5.6vw, 2.4rem), 1.1, -0.02em): the runtime title in the aubergine shell.
- **Title** (800, 1.3rem, 1.1): the selected day's heading and sheet headings. Close relatives: month name 1.25rem (-0.01em), section headings 1.15rem with a leading icon, admin card headings 1.05rem.
- **Numeral** (800, 1.15rem, line-height 1, tabular figures): slot start times. Day squares use 700 at 1rem, tabular.
- **Body** (400, 17px, 1.45, opsz 16): all running text; the shell message is capped at 60ch.
- **Label** (600 to 700, 0.85 to 0.92rem): chips, badges, tags (0.88rem, 700), form labels (0.92rem, 700), weekday headers (0.75rem, 700), legend (0.8rem).

### Named Rules
**The Heavy Numeral Rule.** Numbers that a visitor acts on (day numbers, slot hours, counts) are set heavy and tabular; the companionship count is the one number lifted into mustard.

**The Optical Size Rule.** Headings render at opsz 96, body at opsz 16. Never set a heading with the body optical size.

## Layout

Single column on phones, centred in a 1080px container. The aubergine shell runs edge to edge with rounded bottom corners (30px) and safe-area padding; below it the page pads 18px 16px 40px. From 900px the page becomes two columns (roughly 1.05fr calendar, 0.95fr day and personal panels) with an 18px gap, padding 26px 24px 60px, top-aligned.

The calendar is a 7-column grid with a 6px gap; every day is a square (aspect-ratio 1). Panels pad 18px and stack 14px apart; slot rows are a three-part grid (time, names, action) separated by hairlines with 14px vertical padding. Join screens centre a 480px column on the full-height aubergine shell. The bottom sheet is full-width and anchored to the bottom on phones (max 560px), and centres as a fully rounded dialog from 700px.

Touch targets: primary buttons and month arrows 46px, small buttons, chips and link buttons 40px, inputs 48px.

## Elevation & Depth

Depth is soft and low. White cards sit on the lilac ground with one shared lift; overlays (sheet, toast) cast a slightly deeper, still diffuse shadow. Occupancy rings are drawn with inset shadows, which are structure, not elevation. Hover lifts a day square by 1px; the selected square lifts 2px with an aubergine outline.

### Shadow Vocabulary
- **Lift** (`box-shadow: 0 1px 2px rgba(0,0,0,.05), 0 6px 18px -8px rgba(0,0,0,.18)`): every panel at rest.
- **Sheet** (`box-shadow: 0 -8px 30px rgba(0,0,0,.18)`): the bottom sheet, casting upward. Backdrop is aubergine at 55% (`rgba(27,20,42,.55)`).
- **Toast** (`box-shadow: 0 8px 24px -6px rgba(0,0,0,.3)`): the floating aubergine confirmation pill.

### Named Rules
**The Soft Lift Rule.** Panels share one lift token; there are no hard offset shadows and no borders around cards.

## Shapes

Everything is rounded and soft, scaled to the object: day squares and small tiles 12px, inner surfaces (notes, info boxes, inputs, the companionship strip, month arrows) 14px, panels 22px, the sheet 28px, the shell's bottom corners 30px. Anything a person taps or that names a person is a full pill (99px). The visitor photo sits in a circular ring split into three equal arcs of mustard, teal and plum, with an aubergine gap between ring and photo. The dashed cherry stitch around your days is a rounded rectangle (8 on, 5 off, round caps) drawn just outside the square.

## Components

### Buttons
Chunky, confident pills.
- **Shape:** full pill (99px), 46px tall (40px small), 800 weight.
- **Primary:** aubergine wool with white text, 10px 20px. "M'hi apunto" and every save/confirm action.
- **Hover / Focus:** hover shifts to lighter wool; press scales to 0.97; keyboard focus draws a 3px mustard outline offset 3px.
- **Teal:** utility actions that reach outside the app (notifications, WhatsApp invite, Excel export).
- **Ghost:** transparent with a 2px stitch-line inset outline; cancel, back, edit day, cancel visit.
- **Danger:** cherry; only the confirm button of a destructive dialog.
- **Disabled:** greyed lilac, no hover.

### Chips (shell)
- **Style:** translucent white (10%) on aubergine, wool-ink text, pill, 0.85rem 600, 40px; hover 18%. Used for the language switch and shell controls.

### Name tags
- **Style:** pills, 5px 12px, 0.88rem 700. Visitors cycle mustard, teal, plum soft fills with their deep inks by their seat position within the slot. Your own tag is solid cherry with white text and pops in (scale 0.6 to 1, overshoot) when you book. Admin tags carry a small x to delete.

### Badges
- **Style:** pill, 7px 12px, 0.85rem 700. Neutral (ground / muted) for "full" and admin counts; cherry-soft with a check icon for "you're in".

### Cards / Containers
- **Corner Style:** 22px.
- **Background:** card white on the heather ground.
- **Shadow Strategy:** the Lift token (see Elevation & Depth).
- **Border:** none.
- **Internal Padding:** 18px.
- **Tinted inner boxes:** the day note uses mustard-soft with a note icon; the notifications prompt uses teal-soft; both 14px radius.

### Inputs / Fields
- **Style:** white, 2px stitch-line border, 14px radius, 48px tall, 11px 14px, 1rem.
- **Focus:** border turns plum, no outline.
- **Error:** cherry-ink text below, 0.9rem 600.

### Navigation
- **Month arrows:** 46px rounded squares (14px) on the heather ground, darker line colour on hover, faded to 30% when disabled.
- **Section headings:** heavy 1.15rem text with a leading 20px stroke icon.

### Bottom Sheet
A white sheet that rises from the bottom (40px slide and fade, 0.32s, cubic-bezier(.16,1,.3,1)), top corners 28px, safe-area padding, actions split evenly across the bottom.

### The Blanket Calendar (signature)
The month as granny squares. An empty day is a heather square with a heavy numeral. As it fills it gains stacked 4px inset rings: mustard (up to a third booked), then mustard and teal (up to two thirds), then mustard, teal and plum. A full day inverts to aubergine with a plum ring. Closed days are diagonally hatched and struck through; days outside the bookable range are hollow outlines in light text; today is underlined. Your days are circled with the dashed cherry stitch, drawn in with a 1.1s stroke animation the moment you book. A legend under the grid repeats every state.

### Yarn Ring Portrait and Companionship Strip
The admin-set photo sits in a 72px circle framed by a three-arc yarn ring. Below the title, a translucent strip shows three overlapping yarn knots and the week's count of companions, the number in heavy mustard.

## Do's and Don'ts

### Do:
- **Do** add occupancy as stacked inset rings in the fixed order mustard, teal, plum, one per third of capacity, and invert a full day to aubergine.
- **Do** keep cherry for the current visitor's own visits on the calendar and in day lists, plus the confirm button of destructive dialogs.
- **Do** pair every colour state with a second signal (ring count, hatching, strike-through, dashed outline, icon).
- **Do** set headings in Bricolage at 800 with opsz 96, and actionable numbers heavy (700 to 800) and tabular.
- **Do** shape anything that names a person or triggers an action as a pill (99px).
- **Do** keep tap targets at 40px minimum and primary actions at 46px.
- **Do** rest white panels on the heather ground with the single Lift shadow and 22px corners.
- **Do** honour reduced motion: the stitch, pop and sheet animations switch off entirely.

### Don't:
- **Don't** build the white booking calendar with one blue accent and a column of identical "Reserve" buttons.
- **Don't** use mustard, teal or plum as generic decoration unrelated to the blanket (washes, gradients, random accents).
- **Don't** use cherry for generic emphasis or for ordinary actions such as sign-in.
- **Don't** add hard offset shadows or borders around cards.
- **Don't** bring in a second typeface or a system display face.
- **Don't** let meaning depend on colour alone.
- **Don't** ship a personal name, photo or welcome text in code; they are set by admins at runtime.
