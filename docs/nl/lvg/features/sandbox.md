---
app: lvg
---

# De proefomgeving

De pagina's van LVG staan in een nagebootst kader van MijnOverheid: de kop met `R. Janssen`, het
menu en de voettekst. In het menu werken alleen `Wonen` en `Toestemmingen`. Het kader hoort niet bij
wat LVG oplevert, en de pagina's zijn er nooit van afhankelijk.

Boven het kader zegt een gele balk dat ook: `Nagebootst MijnOverheid-kader. Geen onderdeel van de
oplevering.` In de balk staan de keuze tussen voorbeeldsituaties, `Opnieuw beginnen`, op de
acceptatiesite de knop voor feedback, en de build, zoals
`acc.lvg.open-regels.nl · v2026.12.1 · build d8f5cea · #117`.

## Wat is echt en wat niet?

| Onderdeel | In LVG |
| --- | --- |
| De eigenaar, de woningen en de gegevens uit de registers | Verzonnen, onder de namen van de BAG, het Kadaster, de WOZ en de energielabels van RVO |
| Inloggen | Is er niet |
| De aannemers en de eerdere toestemmingen | Verzonnen |
| Het advies | Echt: de beslissing draait op een rekenkern, Operaton |
| Een toestemming die u geeft of intrekt | Wordt kort bewaard, alleen in de proefomgeving. Geen bedrijf krijgt iets |
| Teksten die het ontwerp nog als tijdelijk aanmerkt | Voorbeeldtekst |
| Het feedbackformulier (alleen acceptatie) | Echt: wat u verstuurt, wordt bewaard |

## De voorbeeldsituaties

In de balk staat de keuzelijst `Scenario`, op beide sites. Na een keuze opent `Koopwoningen`.

| Keuze | Wat de eigenaar heeft |
| --- | --- |
| `Eén woning` | De standaardkeuze: `Voorbeeldlaan 73 B` in Rotterdam. `Koopwoningen` opent die meteen |
| `Drie woningen` | Ook `Straatnaam 23` met label A, en `Regenboogweg 9`, met een plat dak en een [verlopen label](properties.md#een-verlopen-label) |
| `Geen woning` | Geen woning, en geen toestemmingen |

Bij een woning horen vier eerdere toestemmingen, gedateerd in de dagen voor vandaag: een actieve,
een opgehaalde, een verlopen en een ingetrokken.

## Wat LVG onthoudt

De keuze en de proefomgeving horen bij één tabblad. De browser bewaart de naam van de situatie en
een willekeurig nummer voor het tabblad, verder niets. Toestemmingen die u geeft of intrekt, staan
in het geheugen van de server en niet in een database: ze blijven hooguit tot de volgende dag, en
kunnen ook eerder verdwijnen.

Met `Opnieuw beginnen` krijgt het tabblad een nieuw nummer en gaat u terug naar `Wonen`; de situatie
blijft. Een nieuw tabblad begint met de standaardkeuze.

## Zonder kader

Zet `?kader=uit` achter een adres om de pagina zonder kader en balk te zien, zoals die in
MijnOverheid zou staan.
