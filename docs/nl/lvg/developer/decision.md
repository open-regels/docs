---
app: lvg
---

# De beslissing wijzigen

Het advies komt uit één beslissing, `bereken_isolatie_opties`, in
`dmn/bereken_isolatie_opties.dmn`. Wat die berekent, staat in [de naslag](../reference/decision.md).

## Een wijziging maken

1. Wijzig het DMN-bestand.
2. Zet het op de lokale Operaton: `bash scripts/deploy-dmn-local.sh`. Het script toont de
   deployment en de versie van de beslissing; een ongewijzigd bestand wordt overgeslagen.
3. Controleer de uitkomst: `bash scripts/evaluate-dmn-local.sh 2.8 120`, met de huidige R-waarde en
   de dakoppervlakte.
4. Draai `npm run test:api`, en de doorloop `dakisolatie`.

De beslissing op de openbare rekenkern zetten, `operaton.open-regels.nl`, is een stap voor de
eigenaar van LVG. Beide sites en de doorlopen in de pijplijn gebruiken die rekenkern, dus een nieuwe
versie bereikt beide sites tegelijk.

## Een nieuwe invoer of een nieuw cijfer

De cijfers, zoals de gasprijs, staan niet in de beslissing: de API stuurt ze bij elke evaluatie mee.
Een nieuwe invoer betekent dus ook een wijziging in `api/src/operaton/parameters.js`, het type van de
variabele in `api/src/operaton/client.js`, en de lijst cijfers die de pagina toont onder
`Hoe hebben we dit berekend?` (`api/src/resources/dakisolatie.js`).

## Hoe de API de beslissing aanroept

Voor elk van de vier doelen, R 3,0, 4,0, 6,0 en 8,0, stuurt de API één evaluatie naar
`/decision-definition/key/bereken_isolatie_opties/evaluate`, alle vier tegelijk, elk met een
grens van 10 seconden. Hij gebruikt de nieuwste versie op de rekenkern. Een antwoord zonder getal
voor de extra dikte, de kosten, de subsidie, de nettokosten of de besparing telt als mislukt, en het
hele advies is dan `niet-beschikbaar`.
