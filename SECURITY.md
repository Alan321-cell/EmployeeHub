# Security Policy

## Supported Versions

| Version | Supported |
|---|---|
| 1.x | Yes |
| < 1.0 | No |

## Reporting a Vulnerability

Please do not open a public issue for a security vulnerability.

Report security issues privately to the project maintainer through the repository's private security advisory feature or the security contact listed in the repository profile. Include:

- A clear description of the vulnerability.
- Steps to reproduce the issue.
- The affected version or commit.
- The potential impact.
- A suggested fix, if available.

You should receive an acknowledgement as soon as practical. The maintainer will investigate, coordinate a fix, and publish a security notice when appropriate.

## Security Practices

- Keep `DJANGO_SECRET_KEY` and database credentials out of source control.
- Use a strong, unique password for administrative accounts.
- Set `DJANGO_DEBUG=False` in production.
- Configure `DJANGO_ALLOWED_HOSTS` and HTTPS correctly.
- Keep Django and all dependencies updated.
- Do not place real employee information in demo data, screenshots, issues, or pull requests.
- Review the production deployment settings before exposing the application publicly.
