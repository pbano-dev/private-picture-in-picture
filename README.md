# Private Picture-in-Picture

A privacy-minimized fork of Google's Picture-in-Picture Chrome extension.
Picture-in-Picture is activated only after the user clicks the extension icon
or presses the configured keyboard shortcut.

## Privacy properties

- No persistent access to websites.
- No `host_permissions`, `content_scripts`, or optional host permissions.
- No telemetry, analytics, advertising, remote code, network requests, storage,
  cookies, identifiers, or background page scanning.
- No automatic Picture-in-Picture mode.
- No execution until an explicit user action.
- Script injection is limited to the active tab's main frame and uses Chrome's
  isolated world.
- Incognito use is disabled in the manifest.

The extension needs exactly two Chrome permissions:

- `activeTab`: temporary access to the current tab after a click or shortcut.
- `scripting`: injects the local `script.js` file during that temporary access.

These permissions are necessary for an extension button to control a video in
a webpage. They do not grant permanent access to browsing activity.

## Install locally

1. Open `chrome://extensions`.
2. Enable **Developer mode**.
3. Select **Load unpacked**.
4. Choose the `src` directory.

The default shortcut is `Alt+P`. Change it at
`chrome://extensions/shortcuts`.

## Package for Chrome Web Store

Run:

```sh
./scripts/package.sh
```

The installable ZIP is written to `dist/private-picture-in-picture.zip`.
Upload the ZIP itself to Chrome Web Store. Do not upload the repository ZIP,
because the extension manifest must be at the root of the submitted archive.

## Verify the privacy boundary

Run:

```sh
python3 scripts/audit_privacy.py
node --check src/background.js
node --check src/script.js
```

The audit rejects broad site access, persistent content scripts, storage,
network APIs, remote-code mechanisms, and unexpected runtime JavaScript files.

## Functional trade-off

For stricter privacy, the fork injects only into the active tab's main frame.
Videos located exclusively inside a cross-origin iframe may therefore not be
found. Protected browser pages such as `chrome://` and the Chrome Web Store do
not allow extension script injection.

## Origin and license

Based on
`GoogleChromeLabs/picture-in-picture-chrome-extension`, version 1.14.
Licensed under Apache License 2.0. See `LICENSE`, `NOTICE`, and
`MODIFICATIONS.md`.

This fork is not endorsed by or affiliated with Google.
