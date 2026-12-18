---
app: pa
---

# PA, the Persoonlijke Assistent

PA gives people with an AOW pension and several sources of income an indicative forecast of
their income tax for 2026. It brings the income and the withheld amounts together, shows
whether there may be something left to pay, and explains how it got there.

The case it is built around is common. Someone receives AOW and two pensions, and each payer
applies the `loonheffingskorting`. That is allowed at one payer only, and each payer sees only
its own payments. Too little tax is withheld, and the bill comes a year later. PA shows it
during the year, with what the person can do about it.

!!! warning "A sandbox, with example data"

    There is no login and no real data. PA shows the invented data of an example person, and
    the tax figures have not been confirmed by the Belastingdienst. Do not enter your own data,
    and do not use an outcome as advice.

## The two sites

| Site | Branch | What is different |
| --- | --- | --- |
| [acc.pa.open-regels.nl](https://acc.pa.open-regels.nl){target="_blank" rel="noopener"} (acceptance) | `acc` | Has the scenario switch and the feedback form |
| [pa.open-regels.nl](https://pa.open-regels.nl){target="_blank" rel="noopener"} (stable) | `main` | Has neither |

These pages describe the release on the acceptance site, shown at the top of each page. What
the stable site does not have is marked **acceptance only**. The app itself is in Dutch, so its
screens, buttons and messages are quoted in Dutch, and amounts are written as the app writes
them: `€ 10.635,49` is a little over ten thousand euros.

## Where to go

- **Features**: [the eight steps](features/index.md), and what PA does and does not do.
- **User Guides**: [make a forecast](guides/forecast.md) with the example person.
- **Developer Docs**: [the architecture](developer/index.md) and how to run PA yourself.
- **Reference**: [the API](reference/api.md), [the decisions](reference/decisions.md) and
  [the Dutch terms](reference/glossary.md).
