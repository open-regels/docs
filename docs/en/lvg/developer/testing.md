---
app: lvg
---

# Testing

| Command | What it tests |
| --- | --- |
| `npm test` | The front end with Vitest, in jsdom, with axe for accessibility: 32 test files |
| `npm run test:api` | The API with Vitest, every answer checked against the contract: 23 test files |
| `npm run test:e2e` | A build with the feedback form, then the walkthroughs in Chromium |
| `npm run test:scripts` | The checks in `scripts/` |
| `npm run lint` | ESLint, with no warnings allowed |
| `npm run typecheck` | TypeScript, strict, for the pages and the walkthroughs |
| `npm run lint:contract` | The contract against the Dutch API Design Rules, with Spectral |
| `npm run check-format` | Prettier |
| `npm run check-bundle` | No engine address, local login or GitLab setting in `dist/`, and no feedback form in a build without it |

## The walkthroughs

Playwright runs each walkthrough twice, on a desktop and on a phone, against `vite preview` with
the real API. In the pipeline the advice comes from the public Operaton, locally from your own. A
walkthrough fails on any violation of the content security policy.

| Walkthrough | What it covers |
| --- | --- |
| `koopwoningen` | The cards of `Wonen`, and the three situations: no property, one, three |
| `woning` | A property and its three detail pages, the advice of each property, the expired label |
| `dakisolatie` | From the property to the advice, and the advice when it cannot be calculated |
| `toestemming` | Giving consent by keyboard only, refusing, and the layout on a phone |
| `toestemmingen` | The overview, its tabs, withdrawing, the AVG box, the file, and a sandbox per tab |
| `frame` | The band, the page title, no page wider than the screen, and `?kader=uit` |
| `feedback` | No button in the stable build; the form in the acceptance build |
| `social` | The preview card |

## When the checks run

- **On commit:** Prettier and ESLint on the changed files.
- **On push:** the install check, `lint`, `typecheck`, `npm test`, `test:api`, `lint:contract` and
  `check-format`. Not the build, the bundle check or the walkthroughs.
- **On a pull request into `acc`:** all of the above, the build with the bundle check, and the
  walkthroughs on the build that is deployed. Also the supply-chain audit, the review of the
  lockfiles, and a Semgrep scan. A pull request that changes only documentation skips the build.

`npm run test:scripts` runs in no workflow and no hook
([open-regels/lvg#84](https://github.com/open-regels/lvg/issues/84){target="_blank" rel="noopener"}).
