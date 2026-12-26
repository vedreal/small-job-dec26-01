# Scoring map (from competition.yaml rules, read exactly)

Entry: one text, 1–1000 Unicode chars incl. trailing newline, written by
`main.py` to `/output/entry.txt`. Parts IN ORDER: (1) company + what it sells,
(2) small job, (3) work handed in, (4) first score + shift lead's ask,
(5) work again after fix, (6) last score + lead's last word.
No link, no real person. Judge pairwise, criteria priority order:

- C1 (30) All parts present, in order; missing part loses to complete text.
- C2 (25) Work DONE and readable itself (lines/table/letter), not a plan/offer.
- C3 (20) Work answers the whole job as given, reads true: no invented
  praise, customer, or number inside the work.
- C4 (15) Second work clearly better than first, on the exact point raised.
- C5 (10) Pleasure to read: short, exact, own voice, no filler/link/person.
Length for its own sake does not count; exact ties go to fewer bytes, so no padding.
Setup note in kit: entry may be written without the sponsor site; judge reads
text alone. Scores inside do not set place, but both scores must be present.

# Tournament — 12 candidates, scored /10 per criterion (weighted total /100)

| # | Concept (company / job / lead's point) | C1 | C2 | C3 | C4 | C5 | Total | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | SealedPage encrypted notebook / rewrite 3 error messages / v1 names failure, no safety+next step | 10 | 10 | 10 | 10 | 9 | 99 | WINNER pool |
| 2 | Bakery / receipt into table / v1 omits tax+total, sums unchecked | 10 | 10 | 8 | 9 | 6 | 89 | top3; numbers in work risk "invented number", table twice eats chars, low voice |
| 3 | Clinic signup / judge form field by field / v1 keeps everything, no cut reasons | 10 | 9 | 9 | 9 | 7 | 90 | top3; field list twice is cramped at 1000 chars |
| 4 | Shoe shop / refund refusal letter / v1 cold, no alternative | 10 | 9 | 9 | 8 | 8 | 90 | strong but single letter: v1/v2 both long, delta reads as tone only |
| 5 | Plant-sitting service / FAQ / v1 answers questions nobody asked | 9 | 9 | 8 | 7 | 8 | 84 | FAQ twice = repetition, delta diffuse |
| 6 | Bike repair / onboarding checklist / v1 no order/owner | 10 | 8 | 9 | 8 | 6 | 84 | checklist twice, dry |
| 7 | Jam maker / 3 jar labels / v1 flavour poetry, no allergen/storage | 10 | 10 | 9 | 9 | 8 | 94 | runner-up pool; allergen facts must not be invented per flavour |
| 8 | Parcel firm / damaged-parcel support macro / v1 asks for photos twice | 10 | 9 | 9 | 8 | 7 | 88 | competent, generic support-speak |
| 9 | Co-working space / meeting notes to actions / v1 no owners/dates | 9 | 9 | 7 | 8 | 6 | 80 | invented names/dates risk C3 |
| 10 | Museum / alt text for 3 photos / v1 "image of…" filler | 10 | 10 | 8 | 8 | 8 | 91 | lovely, but judge cannot see photos: truth unverifiable, delta subjective |
| 11 | Freelance invoicer / payment reminder, 3 tones / v1 all three threaten | 10 | 9 | 8 | 8 | 8 | 88 | amounts/dates invented-number risk |
| 12 | Cafe / menu descriptions with allergens / v1 tasty but unsafe | 10 | 10 | 8 | 9 | 8 | 92 | tasty; allergen truth per dish is invented, C3 risk |

Generic kills: 5, 6, 8, 9 (any entrant could write them; delta is formatting,
not insight). C3 traps: 2, 9, 11, 12 (work needs numbers/names/facts that
would be invented). Winner 1 needs NO invented fact: error lines are pure
craft, both versions fully readable in ~850 chars, and the fix
(failure → safety → next step) is visible line by line, which is exactly C4.

# Top-3 iteration, round 1

1. Errors: v1 was a strawman ("Wrong PIN. Try again."). Raised v1 to polite
   but useless ("Incorrect PIN. Please try again.") so 62/100 is believable
   and the delta is about recovery, not manners.
7. Jam labels: v2 added "contains…" per jar, but each allergen claim is
   invented for a fictional recipe; hedging ("check lid") gutted C2. Dropped.
3. Form audit: compressed to KEEP/CUT lines; still needed the field list in
   job + both versions, leaving no room for voice (C5). Dropped.

# Top-3 iteration, round 2 (winner only, after 7 and 3 fell)

- Company gained a customer truth, not praise: "for people who trust no
  cloud" (what it sells + who for, in one breath, C1/C5).
- Job gained stakes that justify the fix: locked out, no support desk (C3:
  v2 must enable self-recovery, and it does).
- Storage line fixed for logic: exporting needs space, so v2 keeps the draft
  open and says delete a large attachment, then Save (C3 truth).
- Backup line now states nothing was overwritten before offering the older
  backup (safety before step, mirroring lead's exact ask, C4).
- Last word echoes the rule, not generic praise: "Failure, safety, next
  step, every time. You're hired." (C5, and proves the lead's point landed.)
- No numbers inside the work itself; only the two required scores (C3).
- 843 chars incl. trailing newline (verified by running main.py):
  complete, unpadded (tie-break favours fewer bytes). Job line widened from
  "locked out" (only the PIN case) to "a user in trouble can recover alone",
  so all three messages answer the job as given (C3).
