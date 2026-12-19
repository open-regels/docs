# De site bouwen

## Wat u nodig hebt

Python 3.14 en Git. De rest staat in `requirements.txt`, met een hash bij elk pakket. Zo
installeren uw computer en de pipeline precies dezelfde bestanden.

```bash
# 1. Kloon de repository
git clone https://github.com/open-regels/docs.git
cd docs

# 2. Maak een virtuele omgeving
python -m venv venv

# 3. Activeer die
source venv/bin/activate        # Linux, macOS
source venv/Scripts/activate    # Windows, Git Bash

# 4. Installeer de afhankelijkheden
pip install -r requirements.txt

# 5. Start de voorvertoning
python scripts/serve.py
```

In PowerShell is stap 3 `venv\Scripts\Activate.ps1`.

De Nederlandse site staat nu op `http://localhost:8000/nl/` en de Engelse op
`http://localhost:8000/`. Slaat u een bestand op, dan wordt de site opnieuw gebouwd en de
pagina ververst. Gaat er iets mis, dan ziet u in de terminal wat. Is poort 8000 al in
gebruik? Voeg dan `--port 8001` toe.

De voorvertoning gebruikt dezelfde beveiligingsheaders en dezelfde 404-pagina als de echte
site. Wilt u alleen bouwen? Gebruik dan `python scripts/build.py`. Het resultaat staat in
`site/`.

## Wat er bij het bouwen gebeurt

```mermaid
flowchart TD
  parity["Nederlandse en Engelse pagina's vergelijken"] --> images["Afbeeldingen controleren"]
  images --> record["Versieoverzicht controleren"]
  record --> config["Versieoverzicht aan beide configuraties toevoegen"]
  config --> en["Engels bouwen in site/"]
  en --> nl["Nederlands bouwen in site/nl/"]
```

Klopt er iets niet, dan stopt het bouwen en ziet u om welk bestand het gaat. Dat gebeurt ook
bij een link naar een pagina die niet bestaat, mits u de link schrijft als het pad van het
bestand: `[Twee talen](languages.md)`. Links in de vorm van een webadres, zoals
`/nl/contributing/languages/`, worden niet gecontroleerd.

!!! warning "Gebruik onze scripts, niet `zensical build` of `zensical serve`"

    Zensical werkt met één taal tegelijk en maakt de uitvoermap leeg voordat het begint. Bouwt u alleen de Engelse site,
    dan verdwijnen dus ook de Nederlandse pagina's, want die staan in dezelfde map.

## De tests

```bash
python -m unittest discover -s tests -v
```

Zorg dat de virtuele omgeving actief is. De tests controleren het versieoverzicht, de
vergelijking van de twee talen, de afbeeldingen, de lijst met feedback, de voorvertoning en het
script dat de feiten over een release verzamelt. Ook bouwen ze de hele site in een tijdelijke map en
kijken ze of het resultaat klopt. De tests van de schermafbeeldingen worden overgeslagen als
[Playwright](screenshots.md) niet is geïnstalleerd. De pipeline draait dezelfde tests.
