---
name: create-verify-skill
description: Create a project-specific verification recipe that tells agents how to run, test, build, smoke-check, and prove the real artifact works. Use during bootstrap, audit safety-net work, or when agents keep claiming done without proof.
---

# Create Verify Skill

Discover and record:

- Install command
- Dev command
- Test command
- Lint command
- Type command
- Build command
- Smoke flow
- Browser flow
- API flow
- Database check
- Cleanup command

Verify recipe must be executable. If a command fails on clean checkout, record it as a finding instead of pretending it works.
