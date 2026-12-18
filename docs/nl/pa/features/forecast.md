---
app: pa
---

# De prognose en de status

In stap 5 staat één bedrag: wat iemand naar verwachting bijbetaalt of terugkrijgt bij de
jaarafrekening.

![De pagina Uw belastingprognose: € 10.635,49 te betalen met het label INDICATIEF, de redenen waarom het een schatting is en een tabel met de opbouw van het bedrag](/images/pa/prognose.png){ width="640" loading="lazy" }

*De voorbeeldpersoon, na het toevoegen van een lijfrente en het bevestigen van de inkomsten.*

## De opbouw van het bedrag

| Regel op de pagina | Wat het is |
| --- | --- |
| `Verwachte belasting en premies` | Belasting en premies volksverzekeringen over het verwachte inkomen van heel 2026 |
| `Heffingskortingen` | De kortingen waar iemand recht op heeft. Die gaan eraf |
| `Verwachte bijdrage Zvw` | De inkomensafhankelijke bijdrage voor de zorgverzekering |
| `Ingehouden loonheffing en Zvw` | Wat de instanties het hele jaar inhouden, al ingehouden en nog verwacht. Dat gaat eraf |
| `Voorlopige aanslag betaald` | Wat al is betaald op een voorlopige aanslag. Dat gaat eraf |
| `Verwacht saldo` | De uitkomst: bijbetalen, terugkrijgen of geen van beide |

## De status

De status zegt hoe zeker het bedrag is. De reden staat er altijd in woorden bij.

| Status | Wanneer | Wat de pagina's tonen |
| --- | --- | --- |
| `BEREKEND` | Alle verplichte gegevens zijn er en de cijfers voor 2026 zijn bevestigd | Het bedrag |
| `INDICATIEF` | Het bedrag is te berekenen, maar er is nog iets onzeker | Het bedrag, met `Waarom is dit een schatting?` |
| `NIET BEREKENBAAR` | Er ontbreken verplichte gegevens, of iemand hoort niet bij de groep waar PA voor is | Nergens een berekend bedrag, wel wat er ontbreekt en wat iemand kan doen |

De status is `INDICATIEF` als de cijfers voor 2026 niet zijn bevestigd, als iemand zelf een lijfrente
heeft opgegeven, als onbekend is of een instantie de loonheffingskorting toepast, als de lijst met
inkomsten niet is bevestigd, of als er gegevens ontbreken die niet verplicht zijn.

!!! note "`BEREKEND` ziet u nog niet"

    De Belastingdienst heeft de cijfers voor 2026 in PA nog niet bevestigd. Daarom is `INDICATIEF`
    in deze release de hoogst haalbare status.

![Dezelfde pagina met het label NIET BEREKENBAAR: de ingehouden loonheffing van Metabo BV ontbreekt, dus er staat geen bedrag, wel twee acties](/images/pa/niet-berekenbaar.png){ width="640" loading="lazy" }

*Eén instantie gaf niet door hoeveel zij inhield. PA gokt dan niet.*

## De waarschuwing over de loonheffingskorting

Staat de korting bij meer dan één instantie aan, dan melden stap 3 en stap 5 dat, met het aantal.
Een instantie waarvan PA het niet weet, wordt apart genoemd en telt niet als "nee".

![De pagina Controleer uw loonheffingskorting: drie instanties passen de korting toe, de lijfrente niet, en een waarschuwing meldt dat dit maar bij één instantie mag](/images/pa/loonheffingskorting.png){ width="640" loading="lazy" }
