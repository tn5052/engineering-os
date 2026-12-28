# Stack Pack: Mobile

## Detection

- `app.json`, `eas.json`, React Native, Expo, Android, iOS folders
- Navigation, screens, native modules, push, camera, storage

## Commands to Discover

- Install, start, Android build, iOS build, web preview if present
- Lint, typecheck, unit test, e2e test
- EAS build, submit, update commands
- Native dependency and permission review

## Architecture Rules

- Screen owns layout and local state. Domain logic lives outside screen.
- API client has one auth refresh path, timeout, retry rule, and error shape.
- Offline state has owner, sync rule, conflict rule, and expiry.
- Secrets never ship in app bundle. Public keys are named public.
- Permission request happens at point of need with fallback UI.
- Measurement, camera, upload, and payment flows handle cancel, deny, retry, and partial failure.

## Verification

- Small Android screen, large Android screen, iPhone size, dark mode if supported.
- Slow network, offline, expired token, denied permission, app background and resume.
- Accessibility labels, touch target size, font scaling.
- Bundle size, startup time, image weight, list rendering performance.
- Store release checklist, privacy labels, permission strings.

## Common Risks

- Business logic copied in screens.
- Token stored in plain async storage.
- Upload without compression, retry, or progress state.
- List renders all items without virtualization.
- Native module added for tiny feature.
- Update breaks old app version API contract.
