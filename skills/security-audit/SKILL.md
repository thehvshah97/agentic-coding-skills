---
name: security-audit
description: >-
  Audits code, configuration, authentication/authorization flows, secrets
  handling, and third-party dependencies for security vulnerabilities. Use when
  asked to perform a security review, harden an app, check dependencies for
  CVEs, or review auth, crypto, input handling, or deployment configs.
---

# Security Audit

Identify concrete, exploitable security risks and provide actionable remediations ranked by severity.

## Procedure

1. **Map the attack surface**
   - Identify trust boundaries: public endpoints, webhooks, CLI inputs, file uploads, background jobs, IPC, database/cache layers, and external API calls.
   - Locate authentication/session handling, authorization checks, secrets loading, and sensitive data flows (PII, credentials, payment data).

2. **Inspect code and configuration**
   - Work through [checklist.md](./references/checklist.md) systematically across the in-scope files.
   - Verify suspected issues along actual code paths (source -> transformation -> sink) to avoid false positives.
   - Check configs for overly permissive defaults (debug flags, wildcard CORS, disabled TLS verification, broad IAM/container permissions).

3. **Check secrets and dependencies**
   - Scan tracked files and recent history (if relevant) for accidental credentials, API keys, private keys, or `.env` files. Never print full secret values in output — redact them.
   - Run the project's native audit tooling when available (e.g., `npm audit`, `pip-audit`, `cargo audit`, `govulncheck`, `trivy`) and distinguish reachable runtime dependencies from dev-only warnings.

4. **Prioritize & report findings**
   - Classify each finding as **Critical**, **High**, **Medium**, **Low**, or **Info** based on exploitability and impact.
   - For each finding include:
     - Location (file path and line range)
     - Attack scenario / vulnerability class (e.g., CWE or OWASP category where helpful)
     - Impact
     - Concrete remediation (and patch if fixes were requested)
   - Clearly separate **confirmed vulnerabilities** from **defense-in-depth recommendations**.

5. **Verify remediations (if fixing)**
   - Add targeted tests for fixed security bugs (e.g., unauthorized access denied, malformed input rejected, path traversal blocked).
   - Re-run tests and relevant audit checks to confirm the finding is resolved without breaking normal flows.

## Guardrails

- Never run destructive exploits or test against production systems without explicit authorization.
- Never reveal raw secret values in reports, logs, or commits.
