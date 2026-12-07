---
hide:
  - navigation
  - toc
---

# Min setup

*Min egen setup i december 2026, som den ser ut medan jag bygger den. Ingen mall: vill du välja vad du ska bygga, utgå från [exemplen](index.md#valj-ditt-exempel).*

!!! abstract "Kort version"
    - Innanför systemgränsen ligger **Second Brain**, ett Google-ark med en **förvaltare**, och de som arbetar: fyra projekt och tre schemalagda uppgifter.
    - Utanför ligger tjänsterna (Gmail, Kalender, GitHub, Drive, webben, trafikverktygen). Varje tjänst nås genom en **koppling**.
    - Inga linjer går från tjänsterna in i Second Brain. Arket får bara det projekten och uppgifterna skriver dit.
    - Den är under arbete. Vardag och Privatekonomi är planerade projekt och står streckade.
    - Jag kom dit genom en gapanalys, och schemalagda uppgifter hittar aldrig på.

## Så ser det ut

Scrolla, så zoomar diagrammet in en nivå i taget: hela setupen, ett kursprojekt, arbetsytan i kursprojektet. Det är mitt eget upplägg, ritat i samma form som exemplen.

<div class="zoom" markdown>

<div class="zoom-steg" id="min-setup" markdown>

<p class="niva">Nivå 1 · hela setupen</p>

### Hela setupen som system

Second Brain ägs av en förvaltare (Second Brain Admin), som fastställer de förslag som kommer från andra projekt. Fyra projekt och tre schemalagda uppgifter arbetar mot arket: de läser, skriver sina egna rader eller lämnar förslag. Till höger kopplingarna till tjänsterna utanför.

Arket får bara det som projekten och uppgifterna skriver dit. Det är skillnaden mot ett upplägg där allt som kommer in landar i mitten. De streckade rutorna, **Vardag** och **Privatekonomi**, är projekt jag ska skapa. De passar in som de andra: de läser profilen och reglerna i Second Brain, skriver sina egna rader och lämnar förslag till förvaltaren. Hur sådana projekt kan se ut visar exemplet [Mitt privatliv](privatliv.md).

Hur systemet växer steg för steg: [kapitel 04](04-hur-systemet-vaxer.md).

--8<-- "min-setup/n1.html"

</div>

<div class="zoom-steg" id="min-kursprojekt" markdown>

<p class="niva">Nivå 2 · ett projekt</p>

### Ett kursprojekt

Kursprojektet är systemet här. Det har instruktioner, minne med kursfakta, en arbetsyta och en kursmapp i repot Plugg. Det läser Läs först, Regler, Profil och pluggplanen i Second Brain, och skriver tillbaka läge och logg. Canvas nås inte genom en koppling, så den vägen går genom mig.

Mer om delarna: [Byggstenarna](02-byggstenarna.md).

--8<-- "min-setup/n2.html"

</div>

<div class="zoom-steg" id="min-arbetsyta" markdown>

<p class="niva">Nivå 3 · arbetsytan</p>

### Var arbetet sker

Två spår, från pågående arbete till slutprodukt. Etiketten på varje del säger var den ligger: i en tråd, som artefakt eller som fil i kursmappen. Tentaplugget är som i Matematiska metoder. Inlämningen med presentation är en skiss av hur det skulle se ut i Ekonometri, som inte har något projekt än. Var utkasten och slutprodukten ska ligga är inte bestämt.

Mer i [Var saker ligger](06-var-saker-ligger.md).

--8<-- "min-setup/n3.html"

</div>

</div>

*Underlag: flikarna Läs först och Regler i Second Brain (7 december) och min inventering av projekten (3 december). Vilka kopplingar varje projekt använder kan ha ändrats sedan dess.*

## Delarna

- **Projekten** äger varsitt område: Second Brain Admin (arket), AI-System (ombyggnader och den här guiden), Karriär, Plugg Admin och ett kursprojekt.
- **Second Brain** har en flik per sort. Fliken Läs först säger vem som skriver var. Andra projekt lägger förslag, förvaltaren fastställer.
- **Globala instruktioner** är en kort karta till arket, så att jag kan spara en uppgift från vilken chatt som helst.
- **De schemalagda uppgifterna** (morgonbrev, eftermiddagskoll, mejlkoll) ligger utanför projekten eftersom de visar alla områden.
- **Datorn** har allt kursmaterial i ett repo med en mapp per kurs.

## Hur jag kom dit

| Gap | Hur det var | Vad jag bestämde | Begrepp |
|---|---|---|---|
| Ett projekt hade flera roller | Hjärnan skötte vardagen, jobbsöket, idéerna och förvaltade arken | Second Brain Admin äger bara arket. Vyerna flyttar ut | Separation of concerns |
| Uppdelat efter plats, inte sort | Ett ark om mig rymde profil och regler, ett annat uppgifter, läge, logg och vy | Ett ark med en flik per sort | Normalisering |
| Ingen ägde skrivandet om mig | Två projekt skrev i arket, fast det sa att bara jag fick ändra | Förslag som rader, förvaltaren fastställer | Dataförvaltare, en skrivare per dokument |
| Samma regel på tre ställen | Instruktioner, minne och arket sa samma sak i alla projekt | Ett original, resten pekar dit. Minnet bara för det som saknar annat hem | Single source of truth |
| Utvärdering och städning saknade plats | Gjordes när jag kom att tänka på det | Självvärdering i varje projekt, förvaltaren städar det gemensamma | Balanserande återkoppling |
| Projektregler på två ställen | Instruktioner och CLAUDE.md sa delvis samma sak | CLAUDE.md beskriver materialet, instruktionerna arbetet | Samlokalisering |
| Plugget i flera repon | Kursprojekt pekade på flera repon | Ett repo med en mapp per kurs | Monorepo |

Allt gjordes i åtta steg på en dag, Second Brain först eftersom resten bygger på det.

## Regeln "hitta aldrig på"

Alla schemalagda uppgifter får bara påstå det som syns i källorna. Har en kursrad inte uppdaterats står det så. Ett morgonbrev som ibland ljuger om läget är värre än inget brev, eftersom jag då måste kontrollera allt.

## Det som inte är klart

Flera projektinstruktioner upprepar fortfarande arket, planen för plugget saknar ett bestämt hem och jobbet när alla har egna system är bara skissat. Nästa varv börjar där.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i förvaltaren, eller i ditt viktigaste projekt om du bara har ett.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/09-mitt-system.md
    Guiden beskriver en persons upplägg och är inget facit. Mitt system ska inte se ut som det i guiden.
    Hjälp mig att göra en liten gapanalys: rita upp vilka projekt, ark och schemalagda uppgifter jag har och vem som skriver var.
    Jämför sedan med kapitel 03 till 06 och visa de två eller tre största skillnaderna. Ändra inget förrän jag sagt ja.
    Ställ en fråga i taget.
    ```

??? info "Källor"
    - Stevens, Myers och Constantine, "Structured Design", *IBM Systems Journal* (1974). Separation av ansvar.
    - E. F. Codd, "A Relational Model of Data for Large Shared Data Banks" (1970). Normalisering.
    - DAMA International, *DAMA-DMBOK* (2017). Dataförvaltare.
    - Herbert Simon, "The Architecture of Complexity" (1962). Hur system delas i delar som kan ändras var för sig.

## Exemplen i samma form

Exemplen är byggda på samma sätt, med samma zoom: [Jag pluggar](kursprojekt.md), [Jag jobbar](jobbprojekt.md), [Jag driver eget företag](eget-bolag.md) och [Mitt privatliv](privatliv.md).

Nästa: [Kapitel 08: Individanpassad inlärning](10-individanpassad-inlarning.md)
