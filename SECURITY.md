# Security policy

## Supported versions

This project publishes generated data and a build engine. Security fixes are
applied to the current `main` branch and the current published lists. Older
commits and forked builds are not supported.

| Version | Supported |
| --- | --- |
| Current `main` / latest `dist` | Yes |
| Older commits or tags | No |

## Reporting a vulnerability

Please **do not open a public issue** for a security problem.

Use GitHub's private vulnerability reporting:

1. Open the repository's **Security** tab.
2. Choose **Advisories → Report a vulnerability**.
3. Include the affected version/commit, a description, reproduction steps and
   the impact you believe it has.

If private reporting is unavailable, contact the maintainer through their GitHub
profile and ask for a private channel before sharing details.

Please include only the minimum data needed. Do not attach live malware, stolen
credentials or personal data. A malicious domain sample can be defanged
(`example[.]com`) in the report.

## What is in scope

- The Python build engine (`dnsblocks/`) and CLI.
- The source registry and build configuration.
- The GitHub Actions workflows and supply-chain configuration.
- Generated output that is malformed in a way that could break a DNS resolver
  (for example invalid RPZ syntax or a rule that escapes its intended scope).
- A source that is published despite non-commercial or unknown licensing.

## What is not in scope

- **False positives or false negatives in upstream data.** These are data-quality
  issues, not code vulnerabilities. Report them with the false-positive form or a
  normal issue.
- The security of upstream servers, websites or third-party projects.
- A domain being blocked or not blocked by design (for example an opt-in
  aggressive category).
- Social engineering, physical access or attacks requiring a compromised host.

## Response

Reports are handled on a best-effort basis. The maintainer will aim to
acknowledge a report, confirm the impact, prepare a fix and coordinate disclosure.
Please allow time for a fix before publishing details. There is no bug bounty.

## Supply-chain notes

- The build only fetches URLs listed in `config/sources.yaml`; there is no
  arbitrary URL input in published builds.
- Source data is untrusted input. It is parsed as text, never executed.
- The GitHub Actions workflows use the repository `GITHUB_TOKEN` with
  `contents: write` only for publishing generated files. Secrets are not passed to
  pull-request workflows.
- Downloaded data is size-limited and checked for HTML error pages and unexpected
  shrinkage before it is promoted to the last-known-good cache.
- Generated files include attribution and checksums, but checksums prove integrity,
  not safety.
