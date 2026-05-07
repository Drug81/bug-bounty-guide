# Bug Bounty Hunter's Field Guide

A concise, practical reference for authorized web security research and bug bounty hunting. Covers recon pipelines, 14 vulnerability classes, API/mobile testing, WAF bypass, reporting, and tooling — each with ASCII diagrams, payloads, techniques, and per-vuln tool tables.

> **Authorization required.** Only test systems you have explicit written permission to access. Bug bounty programs define this scope. Violating scope is unauthorized access regardless of intent.

---

## Contents

| File | Description |
|------|-------------|
| [`bug_bounty_guide.md`](bug_bounty_guide.md) | Full field guide — techniques, payloads, diagrams, tools |
| [`summary.md`](summary.md) | One-page quick reference — cheatsheet, commands, report checklist |

---

## Guide Structure

```
1. Mindset & Setup          — platforms, workspace layout
2. Reconnaissance           — passive OSINT, Google dorks, active recon
3. Subdomain & Asset Enum   — pipeline, subdomain takeover
4. Web Application Testing  — attack surface map, Burp workflow
5. Vulnerability Classes    — 14 classes with payloads + tools
   5.1  XSS
   5.2  SQL Injection
   5.3  SSRF
   5.4  IDOR
   5.5  XXE
   5.6  Open Redirect
   5.7  SSTI
   5.8  Authentication & JWT
   5.9  Path Traversal / LFI
   5.10 RCE
   5.11 CSRF
   5.12 CORS Misconfiguration
   5.13 Insecure Deserialization
   5.14 Prototype Pollution
6. API & Mobile Testing     — REST, GraphQL, Android/iOS
7. Business Logic Flaws     — race conditions, workflow bypass
8. WAF Bypass               — encoding, header, timing techniques
9. Reporting                — severity, report template, tips
10. Tools Reference         — toolkit, Nuclei quick reference
11. Resources & Practice    — labs, communities, learning paths
```

---

## Quick Start

```bash
# 1. Subdomain recon
subfinder -d target.com | httpx -title -sc -o live.txt

# 2. Vulnerability scan
nuclei -l live.txt -severity critical,high -o vulns.txt

# 3. Directory fuzz
ffuf -u https://target.com/FUZZ \
  -w /opt/SecLists/Discovery/Web-Content/raft-large-words.txt \
  -mc 200,301,302,403
```

---

## Vulnerability → Tool Map

| Vuln | Detect | Exploit |
|------|--------|---------|
| XSS | dalfox, XSStrike | DOM Invader, XSSHunter |
| SQLi | sqlmap, Nuclei | sqlmap `--dump`, Ghauri |
| SSRF | ffuf, Nuclei | SSRFmap, Gopherus |
| IDOR | Burp Autorize | Repeater (manual) |
| XXE | Burp Suite | XXEinjector |
| SSTI | tplmap, SSTImap | tplmap `--os-shell` |
| CSRF | Burp CSRF PoC | Manual form crafting |
| CORS | Nuclei, corsy | Burp Repeater |
| Deserial. | ysoserial scan | ysoserial, PHPGGC |
| Proto. Poll. | ppfuzz | Manual `__proto__` |
| Auth/JWT | jwt_tool | hashcat, Burp JWT Editor |
| Path Trav. | dotdotpwn, LFImap | LFImap auto-exploit |
| RCE | commix, Nuclei | Metasploit, weevely |

---

## License

Educational and authorized security research use only.
