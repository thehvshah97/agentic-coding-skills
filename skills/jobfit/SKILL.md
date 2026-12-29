---
name: jobfit
description: >-
  Runs zero-hallucination resume tailoring, grounded cover letter and cold
  outreach drafting, honest gap reporting, and job search triage from a master
  experience bank. Use when asked to build or update an experience bank, match
  projects and bullets to a job description, draft a grounded cover letter or
  cold email, or run the jobfit CLI.
---

# jobfit

Treats job tailoring as a **selection, ranking, and verification problem** over a user-supplied master experience bank—never inventing skills, metrics, projects, or recruiter emails.

## CLI Detection

If the [`jobfit` CLI](https://github.com/thehvshah97/jobfit) is installed (or `.venv/bin/jobfit` exists in the workspace), prefer it for deterministic validation, ATS job search, deduplication, automated anti-hallucination verification, and Markdown/HTML/Typst rendering. Otherwise, execute the exact same workflow directly using the rules below.

## Procedure

1. **Build or validate the master experience bank**
   - Gather ground-truth facts only from user-provided sources (resume, portfolio, local project READMEs).
   - Assign globally unique IDs to every summary, skill, role, bullet, project, education entry, and achievement; see [experience-schema.md](./references/experience-schema.md).
   - Record real metrics verbatim (never extrapolate or round up).
   - With CLI: run `jobfit validate experience.yaml`.

2. **Search and triage roles (when requested)**
   - With CLI:
     ```bash
     jobfit search --role "<Role>" --city "<City>" --days 7 --country in \
       --companies companies.yaml --profile experience.yaml --out jobs.json
     ```
   - Without CLI: inspect only public job postings or user-pasted JDs.
   - Filter out false positives before presenting results:
     - Drop non-matching titles (e.g., recruiting roles matching keywords in descriptions).
     - Verify remote postings allow the candidate's target country/region.
     - Always surface the direct company/ATS apply link rather than an aggregator redirect when available.

3. **Select and rank strictly by ID**
   - Parse the JD into: `must_have_skills`, `nice_to_have_skills`, `domain_keywords`, explicit emails, and named poster/hiring manager (if stated verbatim).
   - Select **only existing IDs** from the master bank (summary, top roles/bullets, most relevant projects/bullets, matched skills, relevant achievements).
   - Record every JD requirement absent from the master bank under **Honest Gaps**—explain that it was omitted rather than fabricated.
   - With CLI: run `jobfit tailor <job_id_or_jd> --profile experience.yaml --out applications/`.

4. **Draft grounded cover letter & cold outreach**
   - Ground every factual claim in the selected IDs plus explicit details from the JD.
   - Keep cold emails/DMs brief and draft-only (never auto-send).
   - Use an email address **only** if it appears verbatim in the JD, is explicitly provided by the user, or is returned verified by an optional enrichment tool (e.g., `jobfit enrich --name "<Name>" --domain "<company.com>"` with a user-supplied Hunter.io key).

5. **Verify before handoff**
   - Every referenced ID exists in the master experience bank.
   - Every number, percentage, currency amount, latency, or count in generated drafts appears verbatim in the selected source items, education/dates, or the JD.
   - No skill listed under **Honest Gaps** is claimed in the resume, cover letter, or cold email.
   - With CLI: confirm `Verification: PASSED` in `gap_report.md`.
   - Deliver: direct apply URL, selected items + rationale, honest gaps, verified contact(s) if any, tailored resume, cover letter, and cold email draft.

## Guardrails

- **Zero hallucination:** Never invent experience, metrics, proficiency levels, job titles, or missing skills.
- **No guessed emails:** Never fabricate `first.last@company.com` addresses as facts.
- **No bypassing access controls:** Never attempt to bypass logins, bot checks, or CAPTCHAs on gated job boards; ask the user to paste the JD text instead.
- **Protect personal data:** Keep `experience.yaml`, `companies.yaml`, `jobs.json`, `applications/`, and `.env` local and gitignored—never commit PII or API keys.
