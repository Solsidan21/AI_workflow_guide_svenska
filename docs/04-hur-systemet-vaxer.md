---
granskad: 2026-12-21
---

# Kapitel 04: Hur systemet växer

*Ingen bygger allt på en gång. Varje steg tas först när det förra skaver.*

!!! abstract "Kort version"
    - Alla börjar med **ett projekt**. Det räcker länge.
    - När samma sak behövs i två projekt flyttar den till ett gemensamt **second brain**.
    - Så fort det finns ett second brain behöver det **en förvaltare** som äger det.
    - Valfritt: **ett eget projekt för ombyggnader**, när förvaltaren gör för mycket.

---

--8<-- "stegen/allman.html"

Mellan stegen går du varv. Varje varv har fyra delar: du sätter upp något, använder det, ser vad som skaver och städar. De två sista måste du bestämma dig för, se [Varven](05-varven.md). Avsnitten nedan tar stegen i den ordning de brukar behövas, och ett fjärde som är valfritt: ett eget projekt för ombyggnader, när förvaltaren gör för mycket.


<p class="diagram-kalla">Tjock orange linje: äger och skriver. Grå streckad linje: läser. Tunn orange prickad linje: lämnar förslag.</p>

Ett stort system som byggs på en gång blir nästan alltid fel, eftersom reglerna skrivs innan du vet hur du arbetar. Inom systemteori heter det Galls lag: ett komplext system som fungerar har vuxit fram ur ett enkelt som fungerade.

Se det i ett exempel: [Plugget](kursprojekt.md) · [Jobbet](jobbprojekt.md) · [Eget företag](eget-bolag.md) · [Privatlivet](privatliv.md). Där syns hela systemet som diagram som du kan zooma i.


## Steg 1: ett projekt

Ett projekt i Claude-appen, eller en mapp med CLAUDE.md, har allt inuti: regler, material, resultat och minne. Många behöver aldrig mer. Hur du sätter upp det står i [kapitel 07](07-satta-upp-ett-projekt.md).

??? begrepp "Begrepp: Projekt"
    --8<-- "projekt.md"

    [Se alla begrepp i ordlistan](ordlista.md#projekt)

## Steg 2: ett second brain

Med två projekt märker du att samma sak behövs i båda: hur du vill ha förklaringar, vad du håller på med, vad som ska göras. Skriver du det två gånger glider versionerna isär. Flytta det i stället till ett gemensamt ställe, ett second brain (efter Tiago Forte), med profil, gemensamma regler, uppgifter, läge och anteckningar.

Projekten läser därifrån och skriver bara sina egna delar. Jag rekommenderar några Markdown-filer i ett privat repo på GitHub, se [varför](06-var-saker-ligger.md#varfor-ett-repo-for-second-brain) och [GitHub från noll](github.md) om det är nytt för dig. En mapp på datorn fungerar också.

??? begrepp "Begrepp: Second brain"
    --8<-- "second-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#second-brain)

## Steg 3: en förvaltare

Utan en ägare lägger varje projekt till det det behöver, och snart står samma sak på tre ställen. Förvaltaren är ett vanligt projekt som äger strukturen och städar. De andra projekten lägger förslag, och förvaltaren fastställer eller avvisar, ungefär som en pull request. Inom datahantering heter rollen data steward.

??? begrepp "Begrepp: Förvaltare"
    --8<-- "forvaltare.md"

    [Se alla begrepp i ordlistan](ordlista.md#forvaltare)

## Ett valfritt fjärde steg: ett projekt för ombyggnader

Drift ska vara förutsägbar, ombyggnad behöver pröva saker. Märker du att förvaltaren mest bygger om kan ombyggnaderna få ett eget projekt, som lämnar ändringar i andra projekt som förslag eller prompter att klistra in. De flesta behöver det inte.

## Hur du vet att det är dags

Varje steg har sina tecken. Känner du igen ett av dem är det dags för steget. Känner du inte igen något kan du stanna där du är.

### Dags för ett första projekt

- Du laddar upp PDF:er, i chatten eller i ett projekt, och inget har gjort om dem till text som Claude läser bra. Det kan vara kursboken, en rapport, ett avtal eller en offertmall. Bara det här tecknet räcker.
- Du förklarar vad uppsatsen handlar om, vad kunden vill eller hur ni gör på jobbet, i början av varje chatt.
- Du klistrar in samma offertmall, prislista eller riktlinjer i chatten varje gång.
- Du letar efter "den där chatten" där det bra svaret fanns.
- Du stannar i samma chatt i veckor, och användningsgränsen tar slut tidigare än förr.

**Steget:** ett projekt för det du gör mest, med materialet som Markdown. Det finns färdiga vägar för [en kurs](kursprojekt.md), [ett jobb](jobbprojekt.md) och [ett bolag](eget-bolag.md).

### Dags för ett second brain

- Du har ett projekt per kurs eller kund och skriver hur du vill ha hjälp i vart och ett.
- Samma regel, till exempel "skriv aldrig text åt mig", står i flera projekts instruktioner, och de har börjat skilja sig åt.
- Tentor, inlämningar, jobbpass och privata ärenden ligger i olika projekt, och ingen ser hela veckan.

**Steget:** ett gemensamt second brain med en profil, gemensamma regler och en uppgiftslista. Pluggar du finns en lätt version för flera kurser, med prompt: [Har du flera kurser?](kursprojekt.md#har-du-flera-kurser)

### Dags för en förvaltare

- Samma sak står på flera ställen i second brain.
- Projekten skriver i varandras delar, och du vet inte vilken version som gäller.
- Listan växer men ingen städar.

**Steget:** en förvaltare som äger second brain.

### Dags för ett projekt för ombyggnader

- Förvaltarens chattar handlar mer om att bygga om än om att sköta.

**Steget:** ett eget projekt för ombyggnader.

Ett steg som tas för tidigt blir en struktur som ingen använder.

## Så växte mitt fram

1. **Ett projekt per kurs.** Där kom det mesta av nyttan.
2. **Ett projekt för helheten**, med att göra-lista och morgonbrev. Det gjorde snart för mycket.
3. **Jobbet och ombyggnaderna bröts ut** till egna projekt.
4. **Ett riktigt second brain** i december 2026: ett ark med en flik per sort och en förvaltare som bara förvaltar.
5. **Från ark till repo** senare samma månad: samma innehåll som Markdown-filer i ett privat repo på GitHub, med uppgifterna som ärenden.

Varje steg blev rätt först när jag hade märkt problemet själv. Mer i [Mitt system](09-mitt-system.md).

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller i förvaltaren om du har en.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/04-hur-systemet-vaxer.md
    Guiden beskriver en persons AI-system och är inget facit. Ta det som passar mig.
    Utgå från det du vet om mig och mina projekt, och fråga bara om det som saknas.
    Säg vilket steg jag är på, och om något av tecknen under "Hur du vet att det är dags" stämmer på mig.
    Föreslå ett nästa steg bara om det löser ett problem jag redan har. Annars säg att jag kan stanna här.
    Ställ en fråga i taget.
    ```

??? info "Källor"
    - John Gall, *Systemantics: How Systems Work and Especially How They Fail* (1975). Ursprunget till Galls lag.
    - Tiago Forte, *Building a Second Brain* (2022). Begreppet second brain.
    - DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan (2017). Dataförvaltare och ägarskap av gemensam information.

Nästa: [Kapitel 05: Varven](05-varven.md)
