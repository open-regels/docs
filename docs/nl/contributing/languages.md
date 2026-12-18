# Twee talen

De Engelse pagina's staan in `docs/en/`, de Nederlandse in `docs/nl/`. Een pagina heeft in
beide mappen hetzelfde pad, met een Engelse bestandsnaam:
`docs/en/contributing/building.md` en `docs/nl/contributing/building.md`. Op de site worden
dat `/contributing/building/` en `/nl/contributing/building/`.

Titels en menuteksten zijn wel vertaald. Het menu is de lijst `nav` in `zensical.en.toml` en
`zensical.nl.toml`.

## Altijd beide talen

Voeg een pagina in beide talen toe, in dezelfde pull request. Dat geldt ook voor een
wijziging. `scripts/parity.py` vergelijkt de twee talen. Het bouwen stopt als:

- een pagina maar in één taal bestaat;
- de twee menu's niet dezelfde pagina's hebben, in dezelfde volgorde en op hetzelfde niveau;
- een pagina in het menu ontbreekt, of het menu een pagina noemt die niet bestaat.

De controle kijkt naar bestanden en menu's. Of de teksten hetzelfde zeggen, beoordeelt de
reviewer.

## Schrijven in twee talen

Schrijf de Nederlandse pagina als een Nederlandse tekst, niet als een woordelijke vertaling.
Neem de tekst op het scherm van een applicatie letterlijk over, op beide pagina's in het
Nederlands. Zet namen uit de code tussen `backticks`.

## Bestanden die in beide talen gelijk zijn

Stylesheets die beide talen gebruiken, staan één keer in `overrides/`. Ook
afbeeldingen staan er maar één keer, in `docs/images/`. Beide pagina's tonen hetzelfde bestand, met een
beschrijving in de eigen taal. Bij [Schermafbeeldingen](screenshots.md) leest u hoe dat werkt.
