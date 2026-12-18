# Controles en afhankelijkheden

## Controles bij elke pull request

Vier controles moeten slagen voordat een pull request naar `acc` of `main` kan worden
samengevoegd.

| Controle | Waar die naar kijkt |
| --- | --- |
| `build` | De tests, de twee talen naast elkaar, de afbeeldingen, kapotte links en de hele site |
| `audit` | De workflows, de vaste versies van alles wat de pipeline gebruikt en de lijst met pakketten |
| `scan` | Bekende beveiligingsproblemen in de code en de pakketten (Semgrep) |
| `requirements-review` | Wat er in de pakketten verandert en of een nieuw pakket is beoordeeld |

Twee andere controles draaien volgens een schema. Elke dag worden de pakketten vergeleken met
de bekende beveiligingsmeldingen. Elk kwartaal wordt bekeken of elk pakket nog wordt
onderhouden. Komt daar iets uit, dan wordt er een issue aangemaakt.

Wilt u de snelle controles vóór elke push op uw eigen computer draaien? Zet de hook dan
eenmalig aan:

```bash
git config core.hooksPath .githooks
```

## Een pakket bijwerken

[Renovate](https://docs.renovatebot.com/) opent pull requests voor nieuwe versies. Een versie
moet eerst 14 dagen oud zijn, behalve als het om een beveiligingsupdate gaat.

Wilt u zelf een pakket bijwerken? Pas het dan aan in `pyproject.toml` en genereer de
requirements opnieuw. Het script doet dat op Linux, in Docker. Zorg dus dat Docker draait:

```bash
sh update-requirements.sh
```

Versies jonger dan 14 dagen slaat het over. Commit `pyproject.toml` en
beide requirements-bestanden samen. Pas `requirements.txt` en `requirements-dev.txt` niet met
de hand aan: `audit` genereert ze opnieuw en keurt elk verschil af.

## Een pakket toevoegen

Elk pakket dat deze site rechtstreeks gebruikt, staat in `dependency-register.json`. Daar
staan de antwoorden op zes vragen: wordt het pakket onderhouden, door wie, onder welke
licentie, hoe komen er nieuwe versies uit, wat brengt het mee, en hebben we het nodig? Voeg
de beoordeling toe in dezelfde pull request. `requirements-review` vergelijkt uw antwoorden
met wat PyPI en GitHub erover zeggen.

## Meer weten

De precieze versies, de uitzonderingen en de bekende beperkingen staan in
[SECURITY-PIPELINE.md](https://github.com/open-regels/docs/blob/acc/SECURITY-PIPELINE.md)
(in het Engels).
