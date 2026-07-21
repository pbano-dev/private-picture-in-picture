# Security policy

The privacy boundary is part of the security model. Releases should be built
from reviewed source with `scripts/package.sh`, and the resulting SHA-256 hash
should be published alongside the ZIP.

Do not commit Chrome extension private keys (`*.pem`). A private key gives its
holder control over updates for an extension ID.

Security reports should describe the affected version, reproduction steps, and
whether the issue permits data access, code execution, or permission expansion.
