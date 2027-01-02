---
name: good-docs
description: Make a document or a chart that looks good and is right, from source material to a finished PDF or page, in your own brand. Use when someone asks for a report, one-pager, proposal, letter, playbook, handout, chart or graph that another person will read, or says "make this look good", "turn this into a doc", "make a PDF", "chart this". Covers the brand card (your colors, fonts, logo), words before design, one question per chart, the design pass, export, and the check before sending: every page looked at, the phone width, every number traced to its source, nothing private left in.
---

# Good docs

A good-looking document is a right document first, then a designed one. Most bad documents
fail on the words or the numbers, not the colors. So the order never changes:

**brand card, source, words, charts, design, export, check, send.**

Work through the steps below in order. Each one ends with a check. Do not skip a check because
the page "looks fine": looking fine is what a wrong document does too.

## First: the interview

### How to run the interview

1. Read what is already here first: this chat, attached files, the project. Never ask for something you can see. Say in one line what you found.
2. Say what they will have at the end and that it takes about 15 short questions, or fewer if they say "draft it". Then ask the first one.
3. One message asks for one thing. Then wait. No lists of questions. Where a question below says "Then:", wait for the first answer before you ask the next part. Before you send, check your message has one question mark. If the app has a tool for asking questions, use it. Offer your best guess as the first choice when you have a reason for one.
4. Push once on a soft answer. "Usually", "it depends" and "a few" are soft. Ask for the last time it really happened, as one question. If it is still soft, write it down as unsure and move on.
5. Skip a question they have already answered. Never repeat one.
6. If they say "draft it", stop asking. Write the page with what you have and put [missing: what] where a fact should go.
7. Before you write, say back what you understood in five lines or fewer and ask what is wrong. That message holds nothing else. Fix it. Then write.
8. Use their words. Never make up a name, a number, a date, a price, a rule or a result. A number keeps the meaning it had when they said it. If nobody gave you a line on the page, write [missing: what], and never make up a step or a line to put beside it. If part of a number is missing, don't print the number as settled. One example is one example: don't write "most" or "usually" from it. The examples in this skill are not their answers.
9. Show the finished page, then ask one last question: "Which line would you change first?" Change it, show the whole page again and stop.

Don't praise answers, explain the method or list what you could do next.

The questions, in order. Skip any the files already answer. Always ask 1 and 4, even for a short page.

1. Who will read this? One kind of person.
2. What should they know or do after reading it?
3. What do you have for me to work from: notes, a spreadsheet, an old version?
4. What must stay out: names, amounts, anything they could forward?
5. Do you have a brand card? If not, ask for your colors, then your fonts, then your logo file, then three lines you wrote yourself, one message each.
6. How long should it be, and where will they open it: paper, phone, email?

Show the full words of the page in the chat every time it is finished or changed, even when the export fails. A
line you wrote yourself, with no source, gets [missing: check this] on the page.
## 0. The brand card (once, then reuse)

Before the first document, find or make the brand card: a short file that says how this
person's documents look. Template: `templates/brand-card.md`. It holds:

- **Colors:** one text color, one background, one accent, one second accent, one warning color.
  Hex codes. If the person has no palette, pick a calm one (near-black text, off-white paper,
  one strong accent) and say so.
- **Fonts:** one for headings, one for body (Google Fonts names work everywhere). Two at most.
- **Logo:** a file (SVG best, PNG at 2x size otherwise) and where it sits (top left is safe).
- **Page:** Letter or A4, margins, page numbers yes or no.
- **Words to avoid** and **how we sound**: three lines from a real email or doc the person wrote.

If there is no brand card, ask for them in the interview, and save the
answers to `brand-card.md` in the project. Never invent a logo or claim colors are theirs.

## 1. The source

Ask for the real material: call notes or transcript, the spreadsheet, the old version, the
email thread. Then write down, before anything else:

- **The reader:** one named kind of person ("a client's office manager", "our partners").
- **The job:** the one thing the reader should know or do after reading.
- **The shape:** one-pager, two-pager, report, letter, playbook, slide, chart.
- **What stays out:** names, amounts, emails, phone numbers, internal ids, anything the reader
  should not see or could forward.

Check: if you cannot write the reader and the job in one line each, stop and ask.

## 2. Words first, in plain text

Write the whole document as plain text (Markdown) before any design. Design hides weak words.

- Title says the finding, not the topic ("Quotes take 4 days, half of them wait on one
  person", not "Quote process review").
- Short paragraphs, one idea each. Explain every technical term in plain words the first time.
- Every number carries its source (file, sheet, row, or "the owner said on the call").
  No number without a source, no rounding that changes the meaning.
- Then cut: delete about half. Keep what the reader needs to do the job.
- Run `python3 <this skill's folder>/scripts/check_text.py --brand brand-card.md <file>` (filler,
  long paragraphs, dashes, and the brand card's words to avoid).

Check: read it out loud once. Show the plain text to the person if anything is a judgment call.

Full list: `checklists/words.md`.

## 3. Charts: one question each

A chart earns its place by answering one question the reader has.

- Write the question as the chart title and the answer as one line under it.
- Pick the chart by its job: change over time (line or columns), ranking (sorted horizontal
  bars), part of a whole (one stacked bar or a treemap, not a pie with ten slices), how
  things spread out (histogram), a week or a year at a glance (calendar or heatmap grid).
- Labels sit next to the bars or lines, not in a legend, when there is room. Never rotated text:
  turn the chart on its side instead.
- One accent color for the thing that matters; everything else in a quiet grey or the
  brand's second color. Text at least 12 px when printed.
- Group tiny slices ("6 smaller areas") instead of drawing slivers.
- Real reports use real data. Grouped totals keep people out of it ("the office team", not names).
  Made-up data only in a sample or a demo, and the chart says so in its footnote.

Check: every number printed on the chart matches the data (recount it, do not trust the
first pass). If the charts are HTML, `render.py` (step 5) runs the layout check on them.

Full list: `checklists/charts.md`.

## 4. The design pass

Now build the page as HTML (a page in the chat, or a file) using the
brand card. Starter: `templates/page.html` (Letter pages, brand variables at the top).

- One accent color used on purpose (the key number, the one sentence that matters). If
  everything is highlighted, nothing is.
- A clear ladder: title, short intro, section headings, body. Three or four text sizes in all.
- White space is a feature. Wide margins, room between sections, no walls of text.
- Repeated items get the same shape: steps as numbered circles, options as cards, checks as
  checkboxes, quotes in one quote style.
- Each page ends at a natural break. Nothing split across a page edge (a table row, a card,
  a heading alone at the bottom).
- Logo once per page at most, small. Page numbers and the document name in the footer.

Full list: `checklists/design.md`.

## 5. Export

- PDF: each page is a fixed Letter or A4 box, printed with backgrounds on and no browser
  margins. Where you can run Python: `python3 <this skill's folder>/scripts/render.py page.html out/` makes the PDF plus a PNG
  of every page and a phone-width screenshot, and checks the layout on screen and in print. Elsewhere: open the page, print to PDF
  with "Background graphics" on and margins set to none, or ask for a .pdf file.
- Web page: check it at phone width (390 px) and desktop width (1440 px).
- Charts as images: export at 2x size (crisp on phones and in email).

## 6. The check before sending (blocking)

Look at the real output, not the code and not your memory of it. Done means you have seen it.

- [ ] Every page of the PDF looked at, one by one (not just page 1).
- [ ] Phone width looked at, if it is a web page or an email.
- [ ] Nothing cut off, overlapping, or pushed onto a near-empty last page.
- [ ] Every number traced back to its source, and the totals add up.
- [ ] Every name spelled right, every date and weekday right (check a calendar, never guess).
- [ ] Nothing private: no client or person names, amounts, emails, phone numbers or internal
      ids that this reader should not see. Images and chart labels included.
- [ ] Links open and go to the right place.
- [ ] Fonts and logo came through in the PDF (not a fallback font, not a broken image).
- [ ] Read the title and the first paragraph as the reader: is the job clear in ten seconds?

If any box fails, fix the source (the words, the data or the HTML) and export again. Never
patch the PDF by hand.

Full list: `checklists/before-sending.md`.

## 7. Send

The document argues; the message that carries it steps back. Two or three lines: what it is,
one thing you think, an open door. Do not describe or apologize for the attachment.

## Telling the person what you did

Say which stage the document reached (drafted, designed, exported, checked) and attach what
you looked at: the page images, the phone screenshot, the list of numbers and where each came
from. "It's ready" without those is not ready.
