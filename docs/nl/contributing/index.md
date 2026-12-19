# Bijdragen aan deze site

De bron van deze site staat op GitHub, in
[`open-regels/docs`](https://github.com/open-regels/docs). Wilt u iets toevoegen of
verbeteren? Dan leest u hier hoe het werkt.

- [De site bouwen](building.md): wat u nodig hebt en wat er bij het bouwen gebeurt.
- [Twee talen](languages.md): waar de Nederlandse en Engelse pagina's staan, en de controle
  die ze bij elkaar houdt.
- [Schermafbeeldingen](screenshots.md): hoe de afbeeldingen worden gemaakt en hoe u er een
  toevoegt.
- [Het versieoverzicht](versions.md): hoe een pagina laat zien welke release ze beschrijft.
- [Controles en afhankelijkheden](checks.md): wat de pipeline controleert en hoe u een pakket
  toevoegt of bijwerkt.
- [Gebouwd met Zensical](zensical.md): wat we over de sitegenerator hebben geleerd.

## Hoe een wijziging op de site komt

1. Maak een branch vanaf `acc`.
2. Pas de pagina in beide talen aan en [bouw de site](building.md) om het resultaat te
   controleren.
3. Open een pull request naar `acc`. [Vier controles](checks.md) moeten slagen.
4. Een pull request van `acc` naar `main` publiceert de wijziging. Zo'n pull request krijgt
   een eigen voorbeeldadres, zodat u het resultaat vooraf kunt bekijken.

Zonder pull request komt er niets in `acc` of `main`.

## Na een release van een applicatie

De pagina's over de applicatie, de lijst met feedback en de schermafbeeldingen worden in één keer
bijgewerkt, samen met deze pagina's en de startpagina. Dat gebeurt met `/documentation-patch`, een
skill voor Claude Code. Die maakt eerst een plan, met bij elke wijziging het bewijs. Pas als de
eigenaar dat plan heeft goedgekeurd, verandert er iets. De stappen staan in
[`SKILL.md`](https://github.com/open-regels/docs/blob/acc/.claude/skills/documentation-patch/SKILL.md).

## Wat we opschrijven

De pagina's beschrijven wat de code van een applicatie doet, in de release die bovenaan de
pagina staat. In ontwerpen en plannen staat wat de bedoeling was. Verschillen die twee, dan
geldt de code. Wat wel gepland is maar nog niet gebouwd, laten we weg, of we zetten er
duidelijk bij dat het er nog niet is.
