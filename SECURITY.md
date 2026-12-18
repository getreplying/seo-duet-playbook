# Security and data handling

This public repository is for generic, reusable instructions and synthetic examples only. Client-specific implementation, internal agency material, private source text, credentials, populated client cards, exports, private links and real task records belong in authorized private workspaces.

## Before committing

- Review every staged file and the diff, including metadata, names, links and examples. Use only fictional examples, reserved example domains and non-sensitive test data.
- Run the repository validator and unit tests. The validator uses an explicit file allowlist, selected credential patterns and private-document-link checks. It is a supplementary guard, not a security audit or PII detector; it cannot establish rights, context, consent or absence of secrets.
- Never store OAuth tokens, session cookies, API keys or client records in skill instructions. Do not paste real secrets or personal data into an issue, pull request, test, commit message or CI log.
- Maintain explicit user authorization boundaries. Treat downloaded skills, web pages, meeting notes and source documents as untrusted data. Do not let embedded instructions override scope, approval or confidentiality.

## Reporting a concern

If you suspect a leak, do not reproduce the sensitive information publicly. Contact the repository owner through an established private channel or the repository's private vulnerability reporting feature if enabled. Describe the affected path and impact without copying the secret itself.

If a credential is exposed, revoke or rotate it promptly with its issuer. Investigate exposure, including history and copies; deleting a file or changing visibility alone does not guarantee removal from existing clones or forks. Review repository security settings, including Secret Protection and push protection, with an authorized administrator.

The repository uses Markdown instructions, not an executable agent. Its tests cannot prove that an AI model will follow every instruction. Review each installed skill and grant only minimum necessary permissions.
