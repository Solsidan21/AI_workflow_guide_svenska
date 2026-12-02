# Kapitel 01 — Från chatt till system

*Du chattar redan med AI och får bra svar. Det här kapitlet går igenom vad som gör att Claude kan minnas, följa dina regler och arbeta åt dig medan du gör annat, och vilka verktyg det finns i.*

!!! abstract "Kort version"
    - Samma modell ger olika resultat beroende på vilka regler, vilket material och vilka verktyg den får arbeta med.
    - Det som gör skillnad är fyra byggstenar: instruktioner, material, minne och automatisering. De finns i flera verktyg.
    - Ett projekt i Claude-appen och en lokal mapp med en CLAUDE.md är samma byggstenar. Jobbar du redan i mappar har du inte gjort fel.
    - Verktygen är olika ingångar, inte steg i en trappa. Hos mig är Claude-appen där jag är mest, och Claude Code använder jag för att utveckla mitt upplägg.
    - Samma funktioner finns under andra namn hos ChatGPT, så det mesta går att flytta mellan dem.

---

## Samma modell, olika förutsättningar

När du öppnar Claude eller ChatGPT pratar du med en modell från ett av de stora labben. Modellen är densamma för alla som betalar för samma plan. Ändå får en person ut mycket mer av den än en annan, och skillnaden ligger nästan alltid i vad modellen får att arbeta med: vilka regler den följer, vilket material den ser och vilka verktyg den får använda.

Exemplen i kapitlet kommer från mina kurser, men plugget är bara ett fall. Samma sak gäller i ett jobb, i en hobby eller när du ska hålla ordning på vardagen.

## Problemet du redan känner till

Tre saker gnager när du bara chattar. Du upprepar dig: vem du är, hur du vill ha svaret, vad som gäller. Varje samtal börjar från noll, så det du lade en timme på igår är borta idag. Och du kopierar material fram och tillbaka mellan dokument och chattfönster.

Det är inget fel på dina prompter. Det är upplägget runt dem som saknar något, och det går att bygga.

## Byggstenarna

Jag tänker på det som fyra byggstenar. Ingen av dem hör till ett visst verktyg. De finns i Claude-appen, i Claude Code och i motsvarande form hos ChatGPT, bara med olika namn.

**Instruktioner.** Regler som gäller varje gång, så att du slipper skriva dem i varje chatt. I ett projekt i Claude-appen heter de projektinstruktioner. I en mapp på datorn ligger de i en fil som heter CLAUDE.md (AGENTS.md hos flera andra verktyg). Jag kallar alla tre för regelfiler, eftersom de gör samma sak. Hos mig är projektinstruktionerna för en kurs en kort beskrivning av kursen och hur jag vill ha hjälp, till exempel att Claude ska förklara varför innan den ger mig en regel. Vill du lägga en återkommande uppgift i ett fast format kan du dessutom skriva en skill, som Claude laddar när uppgiften passar. Kapitel 03 går igenom båda.

??? begrepp "Begrepp: Projektinstruktioner"
    --8<-- "projektinstruktioner.md"

    [Se alla begrepp i ordlistan](ordlista.md#projektinstruktioner)

??? begrepp "Begrepp: CLAUDE.md"
    --8<-- "claude-md.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-md)

**Material.** Det Claude ska arbeta utifrån: anteckningar, gamla tentor, kurslitteratur, dokument från jobbet. I ett projekt ligger det i projektets kontext, och i en mapp är det filerna i mappen. Formen spelar stor roll. Strukturerad Markdown fungerar mycket bättre än stora PDF:er, vilket kapitel 02 och 03 handlar om. Jag har kursmaterialet i ett GitHub-repo som är kopplat till kursens projekt, så att projektet alltid ser senaste versionen.

**Minne.** Det Claude kommer ihåg mellan samtal. Claude har ett minne för kontot och ett eget minne per projekt, och kan söka i tidigare chattar. Minnet är en sammanfattning som Claude själv gör, så det går inte att styra lika exakt som en fil. Därför lägger jag det som måste vara rätt i instruktioner och material, och låter minnet ta resten. Kapitel 02 går igenom hur det fungerar.

**Automatisering.** Saker som händer utan att du sitter där: en längre uppgift som Claude jobbar med medan du gör annat, eller en schemalagd uppgift som körs vid en bestämd tid. Jag har bland annat ett morgonbrev som sammanfattar läget, en kort koll på eftermiddagen, en mejlkoll som håller min att göra-lista i takt med inkorgen och en nattlig synk av ett hobbyprojekt. De flesta läser dokument och kalender och skickar ett meddelande. Kapitel 06 visar hur det är uppbyggt.

??? begrepp "Begrepp: Schemalagd uppgift"
    --8<-- "schemalagd-uppgift.md"

    [Se alla begrepp i ordlistan](ordlista.md#schemalagd-uppgift)

Byggstenarna hänger ihop. Material utan tydliga regler ger inte mycket, och reglerna blir bra först när du har justerat dem efter att ha använt dem ett tag. Mina instruktioner ser inte ut som de gjorde för tre månader sedan.

Instruktionerna gäller dessutom i lager. Det som står på kontonivå gäller överallt, det som står i ett projekt eller en överordnad mapp gäller där, och en undermapp kan lägga till egna regler ovanpå. Var du startar en chatt eller en session avgör alltså vilka regler som gäller. Det förklaras närmare i [kapitel 04](04-arkitekturen.md#lager-av-regler).

## Verktygen är olika ingångar

Samma byggstenar går att nå på flera sätt. Jag ser verktygen som olika ingångar som passar olika saker, inte som steg där det sista är bäst.

### Claude-appen

Claude-appen finns på webben, på datorn och i mobilen, och det är där de flesta jobbar. Det är där jag är mest av tiden, till exempel när jag pluggar: jag ber om en förklaring, ställer följdfrågor och bollar fram och tillbaka tills jag förstår. Det gör jag inne i kursens projekt, så att Claude redan vet vad kursen handlar om.

??? begrepp "Begrepp: Projekt"
    --8<-- "projekt.md"

    [Se alla begrepp i ordlistan](ordlista.md#projekt)

Appen kan också ta längre uppgifter, arbeta med filer och lämna ifrån sig färdiga dokument. I Claude-appen på datorn kan du koppla en lokal mapp, och då kan Claude läsa och skriva filer i just den mappen och inga andra. Den delen av appen hette först Cowork och blev en del av Claude-appen i september 2026. Resonemanget om varför det spelar roll står i [kapitel 09](09-troskeln.md).

Schemalagda uppgifter skapar du genom att beskriva uppgiften i en chatt. De kan köras i molnet, och då behöver datorn inte vara på, men de når inte dina lokala filer. De kan också köras lokalt i Claude-appen på datorn, och då når de dina lokala mappar men datorn måste vara igång.

Här gäller samma sak som för allt Claude levererar: jag läser resultatet som ett utkast från en snabb medarbetare. Tydliga uppdrag ger bättre resultat än vaga, och det är värt att vara noga med vad som får ändras och vad som bara får läsas.

### Claude Code

Claude Code är Anthropics verktyg för agentisk kodning. Det finns i terminalen, i kodredigerare, i Claude-appen på datorn, på webben och i mobilen. Claude arbetar direkt i en mapp eller ett repo: läser hela strukturen, skapar och ändrar filer, kör skript och följer CLAUDE.md.

??? begrepp "Begrepp: Claude Code"
    --8<-- "claude-code.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-code)

Jag använder Claude Code för att utveckla mitt upplägg: bygga repon, skript och regler, och skriva den här guiden. Jag pluggar inte i det, det gör jag i appen. Du behöver inte kunna programmera för att använda det. Ett sätt som har fungerat för mig är att först prata ut det jag vill bygga i en vanlig chatt, tills jag har en tydlig bild, och sedan be chatten sammanfatta det som en beskrivning som jag klistrar in i Claude Code.

### Projekt eller mapp

Ett projekt i Claude-appen och en lokal mapp med CLAUDE.md är samma byggstenar: regler som gäller varje gång, material som Claude läser och en plats där arbetet hålls samlat. Har du redan ett välordnat mappträd med CLAUDE.md-filer har du inte gjort fel, och det går att bygga vidare på precis som det är.

Det projekt i appen ger utöver en mapp är framför allt tre saker. Varje projekt har ett eget minne, avgränsat till området. Chattarna ligger samlade per område och går att söka i. Och du når allt från mobilen och webben utan att datorn är igång. Det är därför jag har ett projekt per område, men en del av mitt material ligger lokalt eller i repon och kopplas in därifrån. Hur jag har delat upp det står i [kapitel 04](04-arkitekturen.md).

### ChatGPT och Codex

ChatGPT har motsvarigheter till det mesta: projekt, minne, ett agentläge som kan utföra uppgifter åt dig och schemalagda uppgifter. OpenAI har dessutom Codex för samma slags arbete som Claude Code, med regelfilen AGENTS.md.

??? begrepp "Begrepp: Codex"
    --8<-- "codex.md"

    [Se alla begrepp i ordlistan](ordlista.md#codex)

Jag började faktiskt med Codex och bytte senare till Claude Code. Jag kan inte säga att den ena är bäst, och landskapet ändras ofta. Claude är huvudspåret i guiden eftersom det är det jag kan bäst.

## Projekten ser olika ut hos olika användare

Anthropic har gjort om projekten, och den nya vyn rullas ut gradvis. Du kan därför se något helt annat än en vän med samma plan, och du kan ha båda vyerna själv, med nya projekt i den nya vyn och äldre projekt som ser ut som förut. Claude i webbläsaren och Claude-appen på datorn kan också skilja sig åt, liksom olika versioner av appen.

Byggstenarna är desamma i alla vyer: instruktioner som gäller varje gång, material som alla samtal i projektet kan läsa och ett eget minne. Allt i guiden som handlar om vad som ska stå var gäller alltså oavsett vy. Det är namnen och var knapparna sitter som skiljer, och därför skriver jag inte ut knappnamnen här. Setup-sessionen på sidan [Kom igång](kom-igang.md) ber dig i stället berätta vad du ser innan den säger var du ska klicka.

En chatt kan ofta flyttas in i ett projekt i efterhand, men det beror på vyn, så setup-sessionen litar inte på det. När du har skapat ett projekt får du en prompt som du klistrar in i en ny chatt där. Den börjar med samma prompt som står på startsidan och har länken till guiden, så den nya chatten vet vad den bygger oavsett hur din app ser ut.

## Samma ting under olika namn

| Det du vill ha | Claude | ChatGPT |
|---|---|---|
| Samlad kontext för ett område | Projekt | Projekt, Custom GPTs |
| Minne mellan samtal | Minne och sökning i tidigare chattar | Minne |
| Regelfil i en mapp | CLAUDE.md | AGENTS.md |
| Agent som arbetar med kod och filer | Claude Code | Codex |
| Uppgifter vid bestämda tider | Schemalagda uppgifter | Schemalagda uppgifter |
| Återanvändbara arbetssätt | Skills | Skills (främst i jobb- och skolplanerna), Custom GPTs |

Tabellen är en förenkling. Funktionerna är inte identiska, men de löser samma problem, och det du lär dig i det ena verktyget går att ta med till det andra.

## Planer och priser

Priser och gränser ändras ofta, så läs alltid av leverantörens egen sida innan du bestämmer dig.

!!! info "Läget november 2026"
    **Claude** ([claude.com/pricing](https://claude.com/pricing)): Free har begränsad användning och upp till fem projekt. Pro kostar 20 dollar i månaden, eller 17 dollar i månaden vid årsbetalning, och ger mer användning och Claude Code. Max kostar 100 dollar i månaden och ger fem gånger så mycket användning som Pro. Ultra kostar 200 dollar i månaden och ger tio gånger Pro. Dessutom finns Team och Enterprise för organisationer. När Cowork blev en del av Claude-appen rullades det ut till Pro, Max och Ultra först ([claude.com/blog/cowork-is-now-claude](https://claude.com/blog/cowork-is-now-claude)). Anthropic har ingen egen studentrabatt på prissidan, men ditt lärosäte kan ha ett avtal, så fråga.

    **ChatGPT** ([chatgpt.com/pricing](https://chatgpt.com/pricing)): en gratisnivå och flera betalnivåer, där de högre ger mer av agentläge, Codex och djup research.

Min egen bedömning är att Claude Pro räcker långt för det som beskrivs i guiden. Det går att börja på gratisplanen med projekt och chatt och uppgradera när du märker att du vill ha lokala mappar, schemalagda uppgifter eller Claude Code. Kapitel 11 går igenom vad en prenumeration räcker till.

## Börja där det skaver

Jag skulle börja där problemet finns, inte med ett verktyg. Upprepar du dig hjälper instruktioner, i ett projekt eller en CLAUDE.md. Laddar du upp samma filer gång på gång hjälper det att lägga materialet på ett ställe där Claude når det. Vill du att något ska hända utan att du ber om det finns schemalagda uppgifter. Vet du inte var det skaver kan setup-sessionen på sidan [Kom igång](kom-igang.md) ta reda på det tillsammans med dig.

Modellen blir inte smartare av att du byter verktyg. Det som förändras är vad den har att jobba med: egna regler, eget material, egna rutiner. Nästa kapitel handlar om hur jag ger den det.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [setup-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/01-fran-chatt-till-system.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Fråga vad jag använder AI till idag, i vilka verktyg, och vad som skaver mest.
    Hjälp mig sedan att se vilken byggsten som skulle lösa det och att ta det första konkreta steget med de verktyg jag redan har.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 02: Kontext i stället för långa prompter](02-kontext.md)
