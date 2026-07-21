# Contributing

Changes should preserve the extension's narrow privacy boundary.

Before submitting a change, run:

```sh
python3 scripts/audit_privacy.py
node --check src/background.js
node --check src/script.js
```

Any new permission, host access, persistent content script, storage mechanism,
network API, remote resource, externally connectable interface, or additional
runtime JavaScript file requires explicit security justification and review.

Modified files must retain applicable upstream copyright and license notices.
