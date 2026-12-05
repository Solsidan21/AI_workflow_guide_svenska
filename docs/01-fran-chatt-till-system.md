# Kapitel 01 — Från chatt till system

*Varför samma modell ger så olika resultat, och vad som skiljer en chatt från ett system.*

!!! abstract "Kort version"
    - Modellen är densamma för alla. Skillnaden är vad den får arbeta med: regler, material och verktyg.
    - En kort fråga i ett projekt med rätt material slår en perfekt prompt i en tom chatt.
    - En stor PDF är dyr och läses sämre än samma innehåll som Markdown.
    - Börja där det skaver, inte med ett verktyg.

---

## Samma modell, olika förutsättningar

Alla som betalar för samma plan pratar med samma modell. Ändå får vissa ut mycket mer. Skillnaden ligger nästan alltid i vilka regler modellen följer, vilket material den ser och vilka verktyg den får använda. Allt det tillsammans kallas kontext.

??? begrepp "Begrepp: Kontext"
    --8<-- "kontext.md"

    [Se alla begrepp i ordlistan](ordlista.md#kontext)

Tänk på en konsult. Med bara orden "analysera bolaget" blir svaret generiskt. Med årsredovisningen, en branschrapport och en mall blir det ett helt annat. Konsulten blev inte smartare, förutsättningarna blev bättre.

## Kontextfönstret är ett skrivbord

Modellen kan bara ha en viss mängd framför sig åt gången, mätt i tokens. Lägger du dit en hel bokhylla hamnar något på golvet, och i ett långt samtal blir de tidigaste detaljerna otydliga. Därför startar jag en ny chatt i samma projekt när en blir lång: instruktionerna och filerna finns kvar, historiken börjar om.

??? begrepp "Begrepp: Kontextfönster och token"
    --8<-- "kontextfonster.md"

    --8<-- "token.md"

    [Se alla begrepp i ordlistan](ordlista.md#kontextfonster)

## PDF-problemet

En PDF är gjord för ögon, inte för en AI. Modellen måste ta in hela dokumentet för att hitta tre rader, och tabeller och formler blir ofta fel. Samma innehåll som Markdown kostar en bråkdel och läses exakt.

??? begrepp "Begrepp: Markdown"
    --8<-- "markdown.md"

    [Se alla begrepp i ordlistan](ordlista.md#markdown)

Jag gör om PDF:erna till Markdown en gång och sparar originalen. Hur, står i [kapitel 07](07-satta-upp-ett-projekt.md#fran-pdf-till-markdown).

## Kort fråga, rätt svar

I en vanlig chatt skrev jag så här varje gång:

```text
Jag läser flervariabelanalys på Lunds universitet, kursen MATB21. Jag är
ekonomistudent och har läst envariabelanalys, så förklara på den nivån.
Använd samma notation som kursboken. Visa varje steg och motivera.
Uppgiften är uppgift 11 i avsnitt 13.5.
```

I ett uppsatt projekt räcker det här:

```text
uppgift 11 i 13.5
```

Instruktionerna säger redan vilken kurs, nivå och notation som gäller, och kursboken ligger i projektet. Jag lägger arbetet en gång, sedan kostar varje fråga nästan ingenting.

## Tröskeln, inte förmågan

Det mesta som för två år sedan krävde en terminal går i dag i Claude-appen. Förmågan fanns redan. Det som saknades var vägen in. Du behöver alltså inte vänta på nästa modell, bara ge den du har bättre förutsättningar. Min tes om det står i [kapitel 11](11-modellerna-och-troskeln.md#min-tes-om-troskeln).

## Börja där det skaver

- Upprepar du dig? Skriv instruktioner.
- Laddar du upp samma filer? Lägg materialet där Claude når det.
- Vill du att något händer utan att du ber om det? Schemalägg en uppgift.
- Vet du inte? Låt [setup-sessionen](kom-igang.md) ta reda på det.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [setup-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/01-fran-chatt-till-system.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Fråga vad jag upprepar i mina prompter i dag och vad som skaver mest.
    Hjälp mig sedan att flytta det till projektinstruktioner eller material, så att mina frågor kan bli kortare.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 02: Byggstenarna](02-byggstenarna.md)
