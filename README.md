# AI Chef Job Hunter — Sami Chebbi

Autonomous recruitment assistant for Sam's private-chef search.
Goal: hired as Private Chef / Assistant Private Chef by June 30, 2027.
Milestone: first interview booked by January 31, 2027.

## Rules (Sam's, enforced in code)
- Only roles with a **direct email + direct phone, no login**. Exceptions are flagged, never auto-sent.
- Roles: Private Chef, Personal Chef, Assistant Private Chef, household Sous Chef, Lead Cook, Event Chef.
- Pay target $100,000–$150,000; above $150,000 leads the list. Assistant/Sous $100,000+ or $500+/day.
- Nationwide, multiple residences, overseas travel with a US-based family. **No UK-based roles** (no UK right to work).
- Flag: Michelin-essential, local-only, junior, part-time/seasonal, stale, below target, missing phone.
- **Never send anything without Sam approving exact recipient and wording.**
- Application packet: healthy/restricted-dietary resume + Jessica Siddo recommendation letter + 9 favorite food photos.
- Driver's license and yacht cooking confirmed — state where relevant.
- Never claim Michelin experience, nutrition degree, or unconfirmed qualifications.

## How it works
1. `hunter.py` reads job listings from `jobs.json` (fed by the daily 10 AM search).
2. Scores each job against Sam's profile, filters duplicates/already-applied (`applied.csv`).
3. Writes ranked `shortlist.md` with watch-outs and ready-to-approve draft emails in `drafts/`.
4. Sam approves in chat; only then is an application sent, and logged in `applied.csv`.

## Run
```bash
python3 hunter.py
```

Daily operation is already scheduled: 10 AM job list + ~6:10 PM Gmail summary.
Next follow-up check: December 16, 2026.
