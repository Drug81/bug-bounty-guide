# Changelog

All notable changes to this project are documented here.

---

## [Unreleased]

---

## [1.3.0] — 2026-05-07

### Changed
- README: corrected section numbering (WAF Bypass is §10, Resources is §11)
- README: added PDF files to contents table
- README: completed vuln→tool map with Open Redirect and Path Traversal (previously missing)
- README: expanded section descriptions; reformatted vuln list into two-column layout

---

## [1.2.0] — 2026-05-07

### Added — `summary.md`
- Vulnerability cheatsheet: 4 new rows — CSRF, CORS, Insecure Deserialization, Prototype Pollution
- Tools by Vulnerability table: matching rows for all 4 new classes
- **WAF Bypass Quick Reference** — encoding tricks, whitespace alternatives, XSS/SQLi bypass patterns, sqlmap tamper flags
- **Mobile Testing Quick Reference** — Android (apktool, apk-mitm, Frida) and iOS (frida-ios-dump, plist inspection) one-liners

---

## [1.1.0] — 2026-05-07

### Added — `bug_bounty_guide.md`
- **§5.11 CSRF** — flow diagram, bypass techniques (method override, content-type swap, Referer bypass), HTML auto-submit PoC template, tool table
- **§5.12 CORS Misconfiguration** — vulnerable header patterns, curl test commands, JS exploit PoC, tool table (corsy)
- **§5.13 Insecure Deserialization** — where to find serialized objects, Java gadget chains (ysoserial), PHP gadget chains (PHPGGC), OOB blind detection, tool table
- **§5.14 Prototype Pollution** — `__proto__` mechanics diagram, detection payloads, server-side RCE via `NODE_OPTIONS`, client-side XSS chains, tool table (ppfuzz)
- **§6 Mobile Testing** — Android workflow (apktool, jadx, Frida, adb logcat) and iOS workflow (frida-ios-dump, plist inspection, SSL kill switch); SSL pinning bypass script; tool table
- **§10 WAF Bypass** — encoding/obfuscation reference, SQLi comment injection, XSS tag/event variation, IP-bypass headers, chunked transfer smuggling, timing techniques
- **§11 Resources & Practice** — practice lab table (PortSwigger, HackTheBox, PentesterLab, DVWA, etc.), writeup aggregators, communities, beginner→advanced learning path, methodology frameworks
- Updated table of contents to reflect all new sections

### Added — `README.md`
- Project overview and authorization notice
- Contents table, guide structure map, quick-start commands
- Vulnerability→tool map covering all 14 vuln classes

### Added — `build_pdf.py`
- PDF build script using weasyprint with styled CSS (dark code blocks, colored headings, print-optimised A4 layout)

### Added — `bug_bounty_guide.pdf`, `summary.pdf`
- Styled PDF exports of both markdown files

---

## [1.0.0] — 2026-05-07

### Added — `bug_bounty_guide.md`
- **§1 Mindset & Setup** — hunter workflow diagram, platform comparison table, workspace directory layout
- **§2 Reconnaissance** — passive recon (WHOIS, Shodan, crt.sh, FOFA), Google dork cheatsheet, active recon pipeline
- **§3 Subdomain & Asset Enumeration** — full discovery pipeline diagram (subfinder → dnsx → httpx → gowitness), one-liner, subdomain takeover detection
- **§4 Web Application Testing** — attack surface map, Burp Suite workflow and extensions
- **§5 Vulnerability Classes** — 10 initial classes, each with ASCII diagram, payloads, techniques, and tool table:
  - 5.1 XSS (reflected/stored/DOM, CSP bypass, impact escalation)
  - 5.2 SQL Injection (detection, sqlmap, manual union/blind/OOB)
  - 5.3 SSRF (cloud metadata targets, filter bypass)
  - 5.4 IDOR (two-account testing method)
  - 5.5 XXE (file read, blind OOB exfiltration)
  - 5.6 Open Redirect (OAuth chaining)
  - 5.7 SSTI (per-engine RCE payloads)
  - 5.8 Authentication & JWT (alg:none, kid injection, brute force, password reset flaws)
  - 5.9 Path Traversal / LFI (encoding bypasses, high-value target files)
  - 5.10 RCE (file upload bypass, command injection, filter bypass)
- **§6 API Testing** — REST attack surface, verb tampering, mass assignment, rate limit bypass, GraphQL (introspection, batch, alias attacks)
- **§7 Business Logic Flaws** — negative quantity, price manipulation, coupon reuse, workflow bypass, race conditions, privilege escalation; Turbo Intruder race condition script
- **§8 Reporting** — CVSS severity table, full report template, do/don't writing tips
- **§9 Tools Reference** — categorised toolkit, Nuclei quick reference, custom Nuclei template example
- Legal & ethics reminder checklist

### Added — `summary.md`
- Vulnerability cheatsheet (10 vulns) with key test, payload, impact, and top tools columns
- Severity reference table
- IDOR two-account method diagram
- Top recon commands
- SSRF high-value metadata targets
- XSS payload progression
- JWT quick attacks
- Report checklist
- Tools by vulnerability table (detection / exploitation / support)
- Essential tools by phase
- Top platforms table
