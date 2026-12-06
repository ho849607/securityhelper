# Security policy

## Project status

SecurityHelper is a development preview. No installable production release is currently supported by this repository.

## Intended security boundaries

- Defensive, authorized, read-only analysis.
- User-initiated browser inspection.
- No automatic exploitation, arbitrary command execution or system patching.
- Local processing by default, with optional model assistance.
- No intentional collection of passwords, cookies or secret credentials.
- External data transfer and external AI use require separate authorization.
- Findings are advisory and must be interpreted within the inspected scope.

These are design goals and release requirements, not a certification of the unpublished implementation.

## Reporting concerns

For a non-sensitive documentation issue, use the repository issue tracker if available. For a potential vulnerability or sensitive finding, contact the maintainer through a private channel or GitHub private vulnerability reporting if enabled. Do not publish credentials, personal information, exploitable details or private logs in public issues.

A dedicated vulnerability disclosure channel and supported release policy will be established before software release.
