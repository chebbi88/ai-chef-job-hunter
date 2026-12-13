#!/usr/bin/env python3
"""AI Chef Job Hunter for Sami Chebbi. Scores, filters, drafts. Never sends."""
import csv, json, pathlib, re

ROOT = pathlib.Path(__file__).parent
PROFILE = {
    "name": "Sami Chebbi", "email": "chebbi88@gmail.com", "phone": "+1 931 338 5557",
    "roles": ["private chef", "personal chef", "assistant private chef", "sous chef", "lead cook", "event chef"],
    "cuisines": ["mediterranean", "french", "italian", "middle eastern", "asian", "mexican", "american"],
    "strengths": ["healthy", "restricted", "dietary", "allergy", "organic", "anti-inflammatory"],
    "pay_min": 100000, "pay_target_max": 150000, "day_rate_min": 500,
    "exclude_locations": ["united kingdom", "london, uk", "england"],
}

def score(job):
    text = " ".join(str(job.get(k, "")) for k in job).lower()
    s, flags = 0, []
    if any(r in text for r in PROFILE["roles"]): s += 30
    s += 5 * sum(c in text for c in PROFILE["cuisines"])
    s += 5 * sum(w in text for w in PROFILE["strengths"])
    pay = job.get("pay_max") or job.get("pay_min") or 0
    if pay >= 150000: s += 30
    elif pay >= PROFILE["pay_min"]: s += 20
    elif job.get("day_rate", 0) >= PROFILE["day_rate_min"]: s += 15
    elif pay: flags.append("below $100k target")
    if not job.get("email"): flags.append("no direct email")
    if not job.get("phone"): flags.append("no direct phone — breaks Sam's rule")
    if job.get("login_required"): flags.append("login required — excluded")
    if any(x in text for x in PROFILE["exclude_locations"]): flags.append("UK-based — excluded")
    if "michelin" in text: flags.append("Michelin mentioned — not in Sam's profile")
    if "local" in text and "only" in text: flags.append("local-only")
    if "part-time" in text or "part time" in text: flags.append("part-time")
    if "seasonal" in text: flags.append("seasonal")
    return s, flags

def main():
    jobs = json.loads((ROOT / "jobs.json").read_text()) if (ROOT / "jobs.json").exists() else []
    applied = set()
    if (ROOT / "applied.csv").exists():
        applied = {r["email"].lower() for r in csv.DictReader(open(ROOT / "applied.csv")) if r.get("email")}
    ranked = []
    for j in jobs:
        if j.get("email", "").lower() in applied: continue
        s, flags = score(j)
        if any("excluded" in f for f in flags): continue
        ranked.append((s, j, flags))
    ranked.sort(key=lambda x: -x[0])
    (ROOT / "drafts").mkdir(exist_ok=True)
    out = ["# Shortlist\n"]
    for s, j, flags in ranked:
        out.append(f"## {j.get('title')} — {j.get('location')} (score {s})")
        out.append(f"- Pay: {j.get('pay','see listing')} | {j.get('agency','')} | {j.get('email','')} | {j.get('phone','')}")
        out.append(f"- Source: {j.get('url','')} | Posted: {j.get('posted','unknown')}")
        if flags: out.append(f"- Watch-outs: {'; '.join(flags)}")
        slug = re.sub(r"[^a-z0-9]+", "-", j.get("title", "job").lower()).strip("-")
        (ROOT / "drafts" / f"{slug}.md").write_text(
            f"To: {j.get('email')}\nSubject: Application: {j.get('title')} — Sami Chebbi\n"
            f"Attachments: resume, recommendation letter, 9 food photos\n\n"
            f"Dear {j.get('contact','Hiring Team')},\n\nI am applying for the {j.get('title')} role. "
            "Internationally trained chef, 25+ years across luxury hotels, VIP catering, and private households; "
            "Mediterranean-led with French, Italian, Middle Eastern, and Asian strengths, healthy and "
            "restricted-dietary focus. Driver's license; comfortable cooking on a yacht; willing to travel "
            "between residences and relocate for the right role; open to a test cook.\n\n"
            f"Sami Chebbi\n{PROFILE['phone']}\n{PROFILE['email']}\n")
        out.append("")
    (ROOT / "shortlist.md").write_text("\n".join(out))
    print(f"{len(ranked)} jobs ranked -> shortlist.md, drafts in drafts/. Nothing sent.")

if __name__ == "__main__":
    main()
