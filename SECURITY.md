# Security Policy

## Supported Versions

| Version | Supported |
| ------- | --------- |
| `stable` (latest release) | Yes |
| `main` (development) | Yes (security fixes only) |
| Older releases | No |

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

Report vulnerabilities privately using one of the following channels:

1. **GitHub Security Advisories**: Open a private security advisory in this repository's Security tab.
2. **Direct Maintainer Contact**: Reach out to the repository maintainer with full reproduction details.

### What to Include

- Description of the vulnerability and affected component (backend API, Flutter client, CI/CD).
- Step-by-step reproduction instructions.
- Potential impact assessment.
- Suggested mitigation or patch, if available.

### Response SLA

- **Acknowledgment**: Within 48 hours of report receipt.
- **Triage & Assessment**: Within 5 business days.
- **Fix & Disclosure**: Coordinated disclosure once a patch is released on `stable`.

## Security Architecture

- **Authentication**: JWT-based authentication with bcrypt password hashing (`passlib[bcrypt]`) and `python-jose`.
- **Client Storage**: Authentication tokens stored in hardware-backed `flutter_secure_storage` gated by `local_auth` biometrics.
- **Input Validation**: Pydantic v2 schema validation on all FastAPI endpoints.
- **Static Analysis**: Automated CodeQL scanning and Dependabot dependency updates.
