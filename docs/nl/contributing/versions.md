# Het versieoverzicht

De pagina's over een applicatie beschrijven één release, op één omgeving. Welke dat is, staat
in één bestand: `docs/data/versions.json`. Op de site ziet u het op twee plekken:

- op de [startpagina](../index.md), in een tabel met alle applicaties;
- bovenaan elke pagina over een applicatie.

## De omgevingen

| Label | Wat het betekent |
| --- | --- |
| <span class="or-badge or-badge--acc">ACC</span> | De release op de acceptatiesite, uit de branch `acc` van de applicatie |
| <span class="or-badge or-badge--stable">STABLE</span> | De release op de stabiele site, uit de branch `main` van de applicatie |

Er staat "stable" en niet "productie", omdat de applicaties proefomgevingen zijn.

## De velden

Elke applicatie heeft een eigen onderdeel in `apps`:

| Veld | Wat erin staat |
| --- | --- |
| `id` | Een korte naam in kleine letters, zoals `pa`. Pagina's verwijzen hiernaar |
| `name` | De naam zoals de site die toont |
| `icon` | Een emoji (niet verplicht) |
| `version` | De versie uit `package.json` van de applicatie |
| `environment` | `acc` of `stable` |
| `commit`, `commit_date` | De commit waarop de pagina's zijn gebaseerd, als volledige hash, en de datum ervan |
| `build` | `sha`, `run` en `run_url` van de build die toen op de site stond (niet verplicht) |
| `repo_url` | De repository op GitHub |
| `site_url` | Het adres van de site op die omgeving |

In `last_patch` staat wanneer deze pagina's voor het laatst zijn gewijzigd (`date`) en wat er is
gewijzigd (`summary`). De samenvatting is er in beide talen, en staat op de startpagina achter
`Laatste wijziging`. Zet in `summary` geen datum en geen versie van een applicatie: de bouwdatum staat
al in de titel van het kader en de versies staan in de tabel. De bouwdatum staat niet in het bestand.
Die wordt bij het bouwen toegevoegd.

`commit` en `build.sha` kunnen verschillen. Een wijziging die de site niet raakt, levert geen
nieuwe build op. De build is daardoor soms ouder dan de nieuwste commit.

Na een release toont `python scripts/release_evidence.py pa` de nieuwe gegevens. Daarvoor moet u bij
`gh` en `glab` zijn ingelogd. Het script verandert `environment` niet, want de eigenaar bepaalt welke
site de pagina's beschrijven.

## De release op een pagina tonen

Zet de `id` van de applicatie bovenaan het bestand:

```yaml
---
app: pa
---
```

Het bouwen stopt als het overzicht niet compleet is of een onbekend veld bevat, en als een
pagina een applicatie noemt die er niet in staat.
