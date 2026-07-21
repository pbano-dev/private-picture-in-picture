# Modifications from upstream version 1.14

The following changes were made to the upstream project:

- Renamed the extension to avoid implying Google endorsement.
- Removed `host_permissions: ["<all_urls>"]`.
- Removed the `contextMenus` and `storage` permissions.
- Added only `activeTab` and `scripting`.
- Deleted `autoPip.js` and all automatic content-script registration.
- Deleted installation and startup handlers.
- Deleted local preference storage, badges, and action context menus.
- Limited injection to the active tab's main frame after an explicit action.
- Explicitly selected Chrome's isolated execution world.
- Removed the long-lived `ResizeObserver` behavior and DOM marker attributes.
- Added no-op error handling that does not log visited URLs or page titles.
- Disabled incognito operation.
- Added a restrictive extension-page Content Security Policy.
- Added a privacy policy and a reproducible static privacy audit.
