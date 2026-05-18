# E2E Tests

The starter ships with a generic Playwright smoke test.

Run it with:

```bash
npx playwright test --project=chromium
```

The current smoke test validates the local file-based preview in `site/index.html`.
Replace or extend `smoke.spec.ts` with project-specific scenarios once the main user flows are known.
