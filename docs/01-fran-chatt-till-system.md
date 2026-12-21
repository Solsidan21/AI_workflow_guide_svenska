---
granskad: 2026-12-21
---

# Kapitel 01: Från chatt till system

*Varför samma modell ger så olika resultat, och vad som skiljer en chatt från ett system.*

!!! abstract "Kort version"
    - Modellen är densamma för alla. Skillnaden är vad den får arbeta med: regler, material och verktyg.
    - En kort fråga i ett projekt med rätt material slår en perfekt prompt i en tom chatt.
    - En stor PDF är dyr och läses sämre än samma innehåll som Markdown.
    - Börja där det skaver, inte med ett verktyg.

    Vill du först se skillnaden i praktiken? [Skillnaden: lösa chattar eller ett system](skillnaden.md).

---

<div class="ordning" markdown="0" role="img" aria-label="Samma information, först utspridd i chattar, sedan sorterad i ett projekt under regler, material och minne">
<span class="lbl">Utspritt i chattar</span>
<div class="projekt"><b>Projekt</b></div>
<span class="sort" style="left:55%">regler</span><span class="sort" style="left:68.6%">material</span><span class="sort" style="left:82.2%">minne</span>
<i style="left:55.0%;top:84px;--c:var(--proj-t);--dx:-41.1cqw;--dy:-33px;--r:5deg;animation-delay:0.38s"></i>
<i style="left:68.6%;top:84px;--c:var(--proj);--dx:-60.8cqw;--dy:-47px;--r:25deg;animation-delay:0.73s"></i>
<i style="left:82.2%;top:84px;--c:#7d9cec;--dx:-44.6cqw;--dy:72px;--r:-17deg;animation-delay:0.42s"></i>
<i style="left:57.7%;top:84px;--c:var(--proj-t);--dx:-38.6cqw;--dy:75px;--r:-32deg;animation-delay:0.21s"></i>
<i style="left:71.3%;top:84px;--c:var(--proj);--dx:-27.7cqw;--dy:-46px;--r:37deg;animation-delay:0.65s"></i>
<i style="left:84.9%;top:84px;--c:#7d9cec;--dx:-47.3cqw;--dy:-19px;--r:-6deg;animation-delay:0.23s"></i>
<i style="left:60.4%;top:84px;--c:var(--proj-t);--dx:-20.0cqw;--dy:104px;--r:2deg;animation-delay:0.07s"></i>
<i style="left:74.0%;top:84px;--c:var(--proj);--dx:-44.6cqw;--dy:57px;--r:19deg;animation-delay:0.20s"></i>
<i style="left:87.6%;top:84px;--c:#7d9cec;--dx:-73.2cqw;--dy:-5px;--r:25deg;animation-delay:0.67s"></i>
<i style="left:63.1%;top:84px;--c:var(--proj-t);--dx:-58.8cqw;--dy:-3px;--r:45deg;animation-delay:0.71s"></i>
<i style="left:76.7%;top:84px;--c:var(--proj);--dx:-37.1cqw;--dy:31px;--r:7deg;animation-delay:0.34s"></i>
<i style="left:90.3%;top:84px;--c:#7d9cec;--dx:-74.2cqw;--dy:22px;--r:-16deg;animation-delay:0.24s"></i>
<i style="left:55.0%;top:104px;--c:var(--proj-t);--dx:-16.9cqw;--dy:-63px;--r:-40deg;animation-delay:0.37s"></i>
<i style="left:68.6%;top:104px;--c:var(--proj);--dx:-22.7cqw;--dy:13px;--r:37deg;animation-delay:0.38s"></i>
<i style="left:82.2%;top:104px;--c:#7d9cec;--dx:-63.8cqw;--dy:90px;--r:-20deg;animation-delay:0.05s"></i>
<i style="left:57.7%;top:104px;--c:var(--proj-t);--dx:-15.3cqw;--dy:32px;--r:11deg;animation-delay:0.22s"></i>
<i style="left:71.3%;top:104px;--c:var(--proj);--dx:-52.4cqw;--dy:50px;--r:-4deg;animation-delay:0.51s"></i>
<i style="left:84.9%;top:104px;--c:#7d9cec;--dx:-72.6cqw;--dy:-18px;--r:-38deg;animation-delay:0.57s"></i>
<i style="left:60.4%;top:104px;--c:var(--proj-t);--dx:-44.7cqw;--dy:23px;--r:-15deg;animation-delay:0.10s"></i>
<i style="left:74.0%;top:104px;--c:var(--proj);--dx:-30.7cqw;--dy:-23px;--r:-42deg;animation-delay:0.03s"></i>
<i style="left:87.6%;top:104px;--c:#7d9cec;--dx:-54.3cqw;--dy:73px;--r:-9deg;animation-delay:0.59s"></i>
<i style="left:63.1%;top:104px;--c:var(--proj-t);--dx:-18.8cqw;--dy:-67px;--r:-9deg;animation-delay:0.26s"></i>
<i style="left:76.7%;top:104px;--c:var(--proj);--dx:-66.3cqw;--dy:34px;--r:34deg;animation-delay:0.54s"></i>
<i style="left:90.3%;top:104px;--c:#7d9cec;--dx:-83.0cqw;--dy:29px;--r:11deg;animation-delay:0.23s"></i>
<i style="left:55.0%;top:124px;--c:var(--proj-t);--dx:-40.5cqw;--dy:6px;--r:-25deg;animation-delay:0.27s"></i>
<i style="left:68.6%;top:124px;--c:var(--proj);--dx:-64.2cqw;--dy:-83px;--r:-24deg;animation-delay:0.29s"></i>
<i style="left:82.2%;top:124px;--c:#7d9cec;--dx:-44.4cqw;--dy:70px;--r:28deg;animation-delay:0.08s"></i>
<i style="left:57.7%;top:124px;--c:var(--proj-t);--dx:-12.5cqw;--dy:-22px;--r:-19deg;animation-delay:0.09s"></i>
<i style="left:71.3%;top:124px;--c:var(--proj);--dx:-64.7cqw;--dy:28px;--r:31deg;animation-delay:0.54s"></i>
<i style="left:84.9%;top:124px;--c:#7d9cec;--dx:-74.6cqw;--dy:-83px;--r:17deg;animation-delay:0.47s"></i>
<i style="left:60.4%;top:124px;--c:var(--proj-t);--dx:-42.9cqw;--dy:-84px;--r:22deg;animation-delay:0.23s"></i>
<i style="left:74.0%;top:124px;--c:var(--proj);--dx:-28.1cqw;--dy:14px;--r:-20deg;animation-delay:0.38s"></i>
<i style="left:87.6%;top:124px;--c:#7d9cec;--dx:-73.4cqw;--dy:-24px;--r:-41deg;animation-delay:0.18s"></i>
<i style="left:63.1%;top:124px;--c:var(--proj-t);--dx:-40.5cqw;--dy:14px;--r:9deg;animation-delay:0.66s"></i>
<i style="left:76.7%;top:124px;--c:var(--proj);--dx:-51.8cqw;--dy:-85px;--r:-13deg;animation-delay:0.20s"></i>
<i style="left:90.3%;top:124px;--c:#7d9cec;--dx:-64.2cqw;--dy:34px;--r:8deg;animation-delay:0.70s"></i>
</div>
<p class="diagram-kalla">Samma information i båda fallen. I chattarna ligger den utspridd, i projektet har den en plats.</p>

## Samma modell, olika förutsättningar

Alla som betalar för samma plan pratar med samma modell. Ändå får vissa ut mycket mer. Skillnaden ligger nästan alltid i vilka regler modellen följer, vilket material den ser och vilka verktyg den får använda. Allt det tillsammans kallas kontext.

??? begrepp "Begrepp: Kontext"
    --8<-- "kontext.md"

    [Se alla begrepp i ordlistan](ordlista.md#kontext)

Tänk på en konsult. Med bara orden "analysera bolaget" blir svaret generiskt. Med årsredovisningen, en branschrapport och en mall blir det ett helt annat. Konsulten blev inte smartare, förutsättningarna blev bättre.

Samma sak gäller ordet agent. En vanlig chatt som läser en PDF eller söker på webben arbetar redan som en agent: den använder verktyg för att nå ett mål. Alla med ett abonnemang har alltså en agent. Det som skiljer ett enkelt system från ett avancerat är inte hur många agenter som arbetar, utan det som finns kvar mellan chattarna: regler, minne, ordnat material och uppgifter som körs av sig själva. Det kallar jag ett **personligt AI-system**. Fackordet för arbetet bakom är [context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents): att välja och ordna det modellen har framför sig, inte bara att formulera frågan.

??? begrepp "Begrepp: Personligt AI-system"
    --8<-- "ai-system.md"

    [Se alla begrepp i ordlistan](ordlista.md#ai-system)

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

Det mesta som för två år sedan krävde en terminal går i dag i Claude-appen. Förmågan fanns redan. Det som saknades var vägen in. Du behöver alltså inte vänta på nästa modell, bara ge den du har bättre förutsättningar. Min tes om det står i [kapitel 09](11-modellerna-och-troskeln.md#min-tes-om-troskeln).

## Börja där det skaver

- Upprepar du dig? Skriv instruktioner.
- Laddar du upp samma filer? Lägg materialet där Claude når det.
- Vill du att något händer utan att du ber om det? Schemalägg en uppgift.
- Vet du inte? Låt [set-up-sessionen](kom-igang.md) ta reda på det.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [set-up-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/01-fran-chatt-till-system.md
    Guiden beskriver en persons AI-system och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Fråga vad jag upprepar i mina prompter i dag och vad som skaver mest.
    Hjälp mig sedan att flytta det till projektinstruktioner eller material, så att mina frågor kan bli kortare.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 02: Byggstenarna](02-byggstenarna.md)
