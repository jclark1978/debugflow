# Publishing The Debug Flow

Instructions for drafting the next issue. Jeff reviews and merges. Nothing is published until he merges the PR.

## Schedule

- An issue goes out every other Tuesday. Send dates: Dec 29 2026, then every 14 days (Jan 12, Jan 26, Feb 9, Feb 23, ...).
- The draft is due as a PR a few days before the send date, so Jeff has time to review, and gets a send-day recheck on the Tuesday.
- Skip a cycle only if Jeff says so.

## Steps

1. Find the newest issue number in `issues.json`. The new issue is the next whole number (after 0.5 comes 1). Half numbers like 0.5 are for short in-between editions Jeff asks for, and they skip the seven-stop format.
2. Research (see below). Only use public sources and link every claim.
3. Copy the previous issue folder to `<new number>/index.html` and replace the content. Keep the GoatCounter visitor-count script at the bottom of the page, the design, the light/dark switch, the SE note panel, the route map and the slim sticky navigator that replaces it once you scroll past (both read the same `stops` list in the script, so update the labels there), the info tooltip and the footer disclaimer.
4. Give the issue a short title about what it covers (issue 0 is "Something New"). Put it in the `<title>`, og:title and the issue line (`Issue N: Title · date`). Update the meta description, the date, and the "Next issue" date in the last stop.
5. Add the issue to `issues.json` (`number`, `date`, `title`, `spotlight`, `summary`).
6. Run `python3 scripts/build.py`.
7. On a branch named `issue-<number>`, commit and open a PR to `main`. In the PR body: the teaser email text (see below), a list of every source used, and anything Jeff must verify by hand (CLI tips, anything with mixed sources).

## Before opening the PR (must pass every time)

- [ ] The new issue page has the GoatCounter script just before `</body>`: `<script data-goatcounter="https://debugflow.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>`. `scripts/build.py` refuses to run if any issue is missing it.
- [ ] The teaser email link is tagged: `https://debugflow.fortijeff.com/<number>/?campaign=issue<number>&ref=email`.
- [ ] No em dashes anywhere on the page or in the email.

## Right before Jeff sends

Drafts are written days ahead, so recheck on send day:

- Swap out any event that will have already happened by send time.
- Check the FortiGuard PSIRT feed and CISA KEV for anything new or revised since the draft (new advisory, KEV listing, new IoCs).
- Confirm every item has a working source link and a date that matches the source.

## A note from your SE (top of every issue)

Every issue opens with a short personal note from Jeff, in the panel titled "A note from your SE," signed "Jeff." It's Jeff's personal note, so never publish one he hasn't shaped:

- Draft two to four short paragraphs on the issue's biggest theme, or something Jeff saw in the field. Conversational, first person, one point of view.
- In the PR body, put "SE note: needs Jeff" at the top, and offer two or three other angles he could take.
- Ask Jeff what's on his mind this cycle and offer the same angles, so he can answer in a sentence or two.
- When Jeff sends his own wording, use it nearly word for word, only tightening and keeping the no-em-dash rule.

## Sections (same seven stops every issue, after the note)

1. **Since last time.** Three items max from the last two weeks, in date order, oldest first, so an upcoming event lands last, each with a date and a plain-English "so what." Anything not GA is "plan for," never "deploy."
2. **Patch notes, translated.** Only criticals and anything known exploited, in the order to patch. Include fixed versions, a quick check command if the advisory gives one, and the stopgap. FortiGuard PSIRT is the source of truth.
3. **Spotlight.** One product: the problem it solves, six capability cards, a demo video card linking to video.fortinet.com, two to five links (videos, hands-on labs, data sheet), and an "honest take" box with real caveats. One soft offer at most.
4. **From the headlines.** One story from the wider security news cycle (government guidance like NSA or CISA advisories, a major breach, new regulation) and where Fortinet fits. Explain what happened and why it matters in plain English, then cards on the Fortinet products and versions that already address it, a "My take" box with a practical first step, and links to Fortinet's own coverage (blog, FortiGuard Threat Signal, docs). Ground every Fortinet claim in a Fortinet source.
5. **CLI corner.** One Fortinet Community tip for gear customers already own, copyable, with the source linked. Flag it in the PR for Jeff to test on a current FortiOS build.
6. **Did you know?** Two to four sourced fun facts. Heading is always "Did you know?".
7. **Your turn.** Ask for replies and spotlight requests, and give the next issue date.

## Where to research

| Section | Sources |
|---|---|
| Since last time | Fortinet newsroom and investor releases, the Fortinet blog, FortiGuard Labs threat research |
| Patch notes | FortiGuard PSIRT RSS (`https://filestore.fortinet.com/fortiguard/rss/ir.xml`) and each advisory page, CISA KEV |
| Spotlight | Product page, data sheet, video.fortinet.com, docs.fortinet.com, Fortinet workshops at fortinetcloudcse.github.io, the latest "what's new" |
| From the headlines | NSA, CISA and NCSC advisories, major security news outlets, then Fortinet's blog, FortiGuard Threat Signal reports and docs.fortinet.com for the Fortinet angle |
| CLI corner | community.fortinet.com technical tips, the FortiOS CLI troubleshooting cheat sheet |
| Did you know? | fortinet.com About Us, company history, FortiGuard reports |

Spotlight backlog, in rough order: FortiAIGate, FortiAnalyzer features people own but don't use, FortiSASE, FortiNDR, FortiDeceptor, FortiSwitch and FortiLink tricks, FortiSIEM. Skip one that was already covered.

## Voice and rules

- Jeff's voice: peer to peer, short paragraphs, a point of view, light humor. Plain English.
- No em dashes anywhere. No "leverage," "robust," "seamlessly," "game-changing," "dive into," and no "not X, but Y" framing.
- No salesy pitch. Not official: no Fortinet logo, no pricing, no roadmap or NDA material, nothing unconfirmed presented as fact.
- Product names exactly: FortiGate, FortiManager, FortiAnalyzer, FortiOS, and so on.
- Don't put Jeff's or John's names on the page unless Jeff asks. Readers already know Jeff, so never introduce him.
- The page starts in the visitor's device light/dark setting and remembers their switch choice. Keep it that way unless Jeff says otherwise.
- The GoatCounter campaign tag is always `issue<number>`, even though issues have titles.

## Teaser email (goes in the PR body)

Plain text, sent by Jeff from Outlook. Subject line plus three or four one-line teasers (patch alert, spotlight, CLI tip) and the link `https://debugflow.fortijeff.com/<number>/?campaign=issue<number>&ref=email` (the tags let GoatCounter count email clicks separately). Under 120 words. No em dashes.

## Links rule

Every item that references an outside announcement, article, report or fact gets a link to its source, preferably Fortinet's own page (newsroom, blog, FortiGuard, docs). Check the source's date matches the date on the item. Did you know? facts get a Sources line under them.
