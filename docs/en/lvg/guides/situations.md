---
app: lvg
---

# Try other situations

The list `Scenario` in the yellow band changes the example homeowner. The choice holds for the
browser tab. See [the example situations](../features/sandbox.md#the-example-situations).

## What to look for

- **`Geen woning`**: `Koopwoningen` says `U heeft geen koopwoning op uw naam staan.`, with a link
  to contact the Kadaster. `Toestemmingen` is empty.
- **`Drie woningen`**: `Koopwoningen` shows a list under `Uw gebouwen:`, and going back from a
  property returns to that list.
- **An expired label**: with `Drie woningen`, open `Regenboogweg 9` and its energy label. The page
  says `Dit energielabel is niet meer geldig.`
- **A flat roof**: the advice for `Regenboogweg 9` uses `Plat dak`.
- **Without the frame**: add `?kader=uit` to the address.

`Opnieuw beginnen` empties the sandbox of the tab, but keeps the situation.
