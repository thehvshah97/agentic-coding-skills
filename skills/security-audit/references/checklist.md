# Security Audit Checklist

Use this reference during step 2 of `security-audit`. Skip areas not present in the target codebase.

## Injection & Input Handling
- **SQL / NoSQL**: Parameterized queries everywhere; no string interpolation of untrusted data into queries or `$where`/filter operators.
- **Command injection**: Avoid shell execution (`shell=True`, `exec`, `sh -c`) with untrusted input; pass argv arrays directly.
- **Path traversal**: Canonicalize resolved paths and verify they stay inside the intended base directory before reading/writing/deleting.
- **XSS / Template injection**: Context-appropriate output escaping; avoid `dangerouslySetInnerHTML`, `innerHTML`, `v-html`, or unsafe template rendering of untrusted strings.
- **SSRF**: Validate outbound URLs against scheme/host allowlists; block loopback, link-local, and cloud metadata IPs when fetching user-supplied URLs.
- **Deserialization & XXE**: Avoid unsafe loaders (`pickle`, `yaml.load`, Java `ObjectInputStream`, eval); disable external entities in XML parsers.
- **Prototype pollution / Mass assignment**: Explicitly allowlist assignable fields when binding request payloads to models/objects.

## Authentication & Authorization
- AuthN checked on every non-public route, mutation, and WebSocket/GraphQL resolver.
- AuthZ checked **object-level** (tenant/owner scoping) and **function-level** (role/permission) — never trust client-supplied `user_id`, `role`, or `is_admin`.
- Password hashing uses a strong adaptive algorithm (Argon2, scrypt, or bcrypt); never MD5/SHA1/SHA256 alone.
- Sessions/JWTs: verify signatures and algorithms explicitly (no `alg: none`), enforce expiration, use `HttpOnly` + `Secure` + `SameSite` cookies, and protect cookie-based state changes against CSRF.
- Rate limiting and brute-force protection on login, OTP, password reset, and expensive public endpoints.

## Secrets, Crypto & Data Exposure
- No hardcoded API keys, tokens, private keys, database passwords, or committed `.env` files.
- Use CSPRNG (`crypto.randomBytes`, `secrets`, `crypto/rand`) for tokens, nonces, and reset codes — never `Math.random()` or `random`.
- TLS certificate verification enabled everywhere (no `rejectUnauthorized: false` or `verify=False`).
- Constant-time comparison (`timingSafeEqual`, `hmac.compare_digest`) for signatures, webhook secrets, and tokens.
- Sensitive data (tokens, passwords, PII) excluded from logs, analytics, URLs, and verbose client error responses.

## Supply Chain & Deployment Config
- Lockfiles committed and dependency versions pinned/audited for known CVEs.
- CI/CD workflows avoid untrusted script injection (`${{ github.event... }}` interpolated directly into shell commands) and pin third-party actions where appropriate.
- Containers run as non-root with minimal base images and no baked-in secrets.
- Overly permissive CORS (`*` with credentials), open redirects, missing security headers, or debug mode left enabled in production configs.
