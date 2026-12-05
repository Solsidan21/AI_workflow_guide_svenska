# Kapitel 02 — Byggstenarna

*Ett AI-system består av samma få delar oavsett verktyg: regler, material, minne och automatisering. Här går jag igenom vad de är, var de finns i Claude-appen och i en mapp på datorn, och hur reglerna lägger sig i lager.*

!!! abstract "Kort version"
    - Fyra byggstenar: **regler**, **material**, **minne** och **automatisering**. De finns i Claude-appen, i Claude Code och hos ChatGPT under andra namn.
    - Ett projekt i Claude-appen och en lokal mapp med en CLAUDE.md är samma byggstenar. Jobbar du redan i mappar har du inte gjort fel.
    - Regler gäller i lager: kontot, sedan projektet eller den överordnade mappen, sedan undermappen. Var du startar avgör vilka lager som gäller.
    - En återkommande uppgift beskriver du en gång, som en skill.
    - Minnet är ett komplement. Det som måste gälla varje gång står i reglerna.

---

## Byggstenarna

Jag tänker på det som fyra byggstenar. Ingen av dem hör till ett visst verktyg. De finns i Claude-appen, i Claude Code och i motsvarande form hos ChatGPT, bara med olika namn.

**Instruktioner.** Regler som gäller varje gång, så att du slipper skriva dem i varje chatt. I ett projekt i Claude-appen heter de projektinstruktioner. I en mapp på datorn ligger de i en fil som heter CLAUDE.md (AGENTS.md hos flera andra verktyg). Jag kallar alla tre för regelfiler, eftersom de gör samma sak. Hos mig är projektinstruktionerna för en kurs en kort beskrivning av kursen och hur jag vill ha hjälp, till exempel att Claude ska förklara varför innan den ger mig en regel. Vill du lägga en återkommande uppgift i ett fast format kan du dessutom skriva en skill, som Claude laddar när uppgiften passar. Båda kommer längre ned i kapitlet.

??? begrepp "Begrepp: Projektinstruktioner"
    --8<-- "projektinstruktioner.md"

    [Se alla begrepp i ordlistan](ordlista.md#projektinstruktioner)

??? begrepp "Begrepp: CLAUDE.md"
    --8<-- "claude-md.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-md)

**Material.** Det Claude ska arbeta utifrån: anteckningar, gamla tentor, kurslitteratur, dokument från jobbet. I ett projekt ligger det i projektets kontext, och i en mapp är det filerna i mappen. Formen spelar stor roll. Strukturerad Markdown fungerar mycket bättre än stora PDF:er, vilket [kapitel 01](01-fran-chatt-till-system.md#pdf-problemet) och [kapitel 07](07-satta-upp-ett-projekt.md) handlar om. Jag har kursmaterialet i ett GitHub-repo som är kopplat till kursens projekt, så att projektet alltid ser senaste versionen.

**Minne.** Det Claude kommer ihåg mellan samtal. Claude har ett minne för kontot och ett eget minne per projekt, och kan söka i tidigare chattar. Minnet är en sammanfattning som Claude själv gör, så det går inte att styra lika exakt som en fil. Därför lägger jag det som måste vara rätt i instruktioner och material, och låter minnet ta resten. Hur det fungerar står längre ned.

**Automatisering.** Saker som händer utan att du sitter där: en längre uppgift som Claude jobbar med medan du gör annat, eller en schemalagd uppgift som körs vid en bestämd tid. Jag har bland annat ett morgonbrev som sammanfattar läget, en kort koll på eftermiddagen, en mejlkoll som håller min att göra-lista i takt med inkorgen och en nattlig synk av ett hobbyprojekt. De flesta läser dokument och kalender och skickar ett meddelande. [Kapitel 09](09-mitt-system.md) visar hur det är uppbyggt.

??? begrepp "Begrepp: Schemalagd uppgift"
    --8<-- "schemalagd-uppgift.md"

    [Se alla begrepp i ordlistan](ordlista.md#schemalagd-uppgift)

Byggstenarna hänger ihop. Material utan tydliga regler ger inte mycket, och reglerna blir bra först när du har justerat dem efter att ha använt dem ett tag. Mina instruktioner ser inte ut som de gjorde för tre månader sedan.

Instruktionerna gäller dessutom i lager. Det som står på kontonivå gäller överallt, det som står i ett projekt eller en överordnad mapp gäller där, och en undermapp kan lägga till egna regler ovanpå. Var du startar en chatt eller en session avgör alltså vilka regler som gäller. Det förklaras närmare i [avsnittet om lager](#lager-av-regler).

## Minne: vad Claude kommer ihåg mellan samtal

Instruktioner och filer i ett projekt är något jag skriver och styr. Minnet är något Claude bygger upp själv av det jag berättar.

??? begrepp "Begrepp: Minne"
    --8<-- "minne.md"

    [Se alla begrepp i ordlistan](ordlista.md#minne)

Så här fungerar det i Claude. På de privata planerna är minnet påslaget som standard. Supportsidorna nämner Free, Pro och Max, och jag utgår från att Ultra fungerar likadant. På Team och Enterprise bestämmer organisationens ägare om minnet finns, och varje medlem slår på det själv. Enligt Anthropics supportsidor sparas personliga och känsliga ämnen, som hälsa, politik och religion, inte som standard, och id-nummer och kontonummer sparas aldrig. På betalplanerna kan Claude dessutom söka i tidigare samtal. Chattar utanför projekt kan sökas överallt, medan projektchattar bara kan sökas inom sitt eget projekt.

Varje projekt har sitt eget minne som inte blandas med andra projekts. Vill man ha full isolering går det att stänga av kontominnet för ett projekt. Inkognitochattar sparas varken i historiken eller i minnet. Själv tittar jag då och då på vad som sparats och rensar det som är fel eller inaktuellt. ChatGPT har också ett minne, med begränsat utrymme i gratisnivån och mer i de dyrare planerna.

För mig är minnet ett komplement, inte grunden. Det är en sammanfattning som modellen själv väljer. Det som måste gälla varje gång lägger jag i projektinstruktioner eller en regelfil, där jag ser exakt vad som står.

En fråga jag ställer mig när något ska bli en regel är var den hör hemma. Gäller den allt jag gör passar den i kontominnet eller kontots inställningar. Gäller den ett område hör den hemma i projektinstruktionerna eller i CLAUDE.md för den mappen, och gäller den bara en del av området i en undermapp. Reglerna ligger alltså i lager, och hur lagren hänger ihop beskriver jag i [nästa avsnitt](#lager-av-regler).

## Lager av regler

Regler gäller i lager. Det generella ligger överst och gäller överallt, och ju längre ned jag kommer desto mer specifikt blir det. Alla lager från toppen ned till där jag startar en chatt eller session gäller samtidigt, och det specifika kompletterar det generella i stället för att ersätta det.

```
  I CLAUDE-APPEN                       I EN MAPPSTRUKTUR

  Kontot                               Användarnivån
  minne och allmänna inställningar     din egen CLAUDE.md för allt
  (gäller i alla chattar)              (gäller i alla sessioner)
        |                                    |
        v                                    v
  Projektet                            Den överordnade mappen
  projektinstruktioner, kontext        CLAUDE.md för området, t.ex. Plugg/
  och projektets minne                 (gäller allt där under)
        |                                    |
        v                                    v
  (projekt kan inte ligga              Undermappen
   i projekt)                          CLAUDE.md för en kurs, t.ex. Plugg/MATB21/
                                       (gäller bara här, utöver det ovanför)
```

Var jag startar avgör vilka lager som gäller. Startar jag en chatt i ett kursprojekt gäller kontots minne och kursens instruktioner, men inget från de andra kursprojekten. Startar jag en session i en kursmapp gäller min egen CLAUDE.md och kursens, och skulle jag lägga en CLAUDE.md i Plugg-mappen för allt plugg gällde den också. De andra kursernas regler gäller inte.

Det ger en enkel fråga när jag ska skriva en ny regel: hur generell är den? Att jag vill ha kort svar på svenska gäller överallt och hör hemma i kontot. Att jag vill förstå varför innan jag tar en regel gäller allt plugg. Att en viss kurs examinerar matematisk kommunikation gäller bara den kursen. Hamnar en regel för högt börjar den störa i områden där den inte passar. Hamnar den för lågt får jag skriva den flera gånger.

Liknelsen med Claude Code gjorde det här tydligt för mig. Tänk dig att du utvecklar tre appar. Varje app får en egen mapp med en egen CLAUDE.md, och de tre mapparna ligger i en gemensam övermapp som också har en CLAUDE.md. I den övre står det som gäller allt: vem du är, hur du vill arbeta och hur apparna hänger ihop. I varje undermapp står bara det som gäller just den appen.

Du utvecklar inte apparna från övermappen. Startar du där har Claude allt framför sig på en gång, och då ökar risken att den arbetar i fel app eller blandar ihop reglerna. När du bygger en viss app startar du i dess mapp. Övermappen använder du till annat: att se helheten, planera mellan apparna och ändra det som gäller alla.

Översatt till Claude-appen är varje projekt en sådan undermapp. Projektinstruktionerna motsvarar undermappens CLAUDE.md, projektets kontext motsvarar filerna och projektets minne en anteckningsfil som Claude själv för. Kontots minne och mina allmänna inställningar motsvarar den CLAUDE.md som gäller överallt. Varje chatt motsvarar en session.

Liknelsen är en tankemodell, inte en beskrivning av hur produkterna byggdes, och allt motsvarar inte varandra exakt. I Claude Code kan Claude själv ändra sin CLAUDE.md, medan jag i appen oftast klistrar in ändringar i projektinstruktionerna själv. Anthropic har också börjat föra in projekt i Claude Code, i beta när jag skriver det här. Som karta tycker jag ändå att den stämmer, och den förklarar varför samma principer fungerar i båda. Det hänger ihop med min tes i [kapitel 11](11-modellerna-och-troskeln.md#min-tes-om-troskeln), att mycket av Anthropics produktutveckling handlar om att sänka tröskeln till det som redan gick att göra.

### Hur projekten hänger ihop

Det finns en skillnad som spelar roll. Projekt kan inte ligga i varandra, och de ser inte varandra. Ett kursprojekt vet inte vad som händer i ett annat, och inget projekt ser in i de andra av sig självt. Chattar och projektdokument stannar i sitt projekt. Artifacts, alltså sidor och dokument som Claude gör åt mig, ligger däremot på kontot.

Att projekten inte ser varandra är för det mesta en fördel, eftersom kontexten blir ren. Men det betyder att det inte finns någon övermapp i appen. Ett gemensamt second brain och en förvaltare, som i [kapitel 04](04-hur-systemet-vaxer.md), är mitt sätt att få en. Förvaltaren ser inte in i projekten, utan alla läser det som projekten själva väljer att dela.

## CLAUDE.md: reglerna som följer med mappen

En mapp med bra struktur är en bra start, men modellen vet fortfarande inte hur jag vill arbeta. Det är regelfilens uppgift.

??? begrepp "Begrepp: CLAUDE.md"
    --8<-- "claude-md.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-md)

Filen ligger i mappens rot, och Claude skriver den gärna om man beskriver vad mappen är till för. Den läses både av Claude Code och av Claude-appen på datorn när mappen är kopplad. Mina filer har fyra delar: vad mappen är till för, vilka regler som gäller för format och språk, var saker ligger och hur återkommande uppgifter ska göras.

Ett utdrag ur en kursfil kan se ut så här:

```markdown
# CLAUDE.md

## Så här arbetar vi
- Visa fullständiga steg, inte bara svar.
- Motivera varje steg och definiera varje ny symbol.
- Läs teorin i 07_fulltext/ innan en uppgift löses.

## Var saker ligger
- 00_index/uppgiftsindex.md: vilken uppgift som finns var
- 05_tentor/: gamla tentor och lösningsförslag
```

Reglerna är kursspecifika, men formen går att kopiera. Ett projekt på jobbet skulle ha regler om språk, tonläge, hur siffror skrivs och vilka mallar som gäller.

OpenAI:s kodagent Codex läser en motsvarande fil som heter AGENTS.md, och flera andra kodverktyg läser den också. Det är en vanlig textfil i repot som agenten läser före arbetet. Idén är densamma, så en tydligt skriven regelfil går att flytta mellan verktygen.

### Flera nivåer

Regler ligger i lager, från det generella till det specifika:

1. Kontot. Det Claude vet om mig överallt, genom minnet och kontots inställningar.
2. Projektet eller den överordnade mappen. Projektinstruktionerna i ett projekt i appen, eller CLAUDE.md i roten av en mapp. Här står det som gäller hela området.
3. Undermappen. En CLAUDE.md i en undermapp gäller dessutom när Claude arbetar där, och där behöver bara det stå som är specifikt för just den mappen.

Alla lager från toppen ner till där jag startar sessionen gäller samtidigt, och det specifika kompletterar det generella. Var jag startar avgör alltså vilka regler som är med. Min tumregel är att det som alltid ska gälla ligger högt upp, det som bara gäller en typ av arbete ligger i en undermapp, och det som gäller en enskild uppgift passar bättre som en skill.

Projektinstruktionerna i ett Claude-projekt är samma lager som CLAUDE.md i en mapp, bara på ett annat ställe. Jag håller mina som en kortversion av CLAUDE.md i kursens repo, så att de viktigaste reglerna gäller direkt i projektet också. Arbetar man bara i lokala mappar räcker CLAUDE.md. Hur lagren hänger ihop står i [avsnittet om lager](#lager-av-regler).

??? begrepp "Begrepp: Projektinstruktioner"
    --8<-- "projektinstruktioner.md"

    [Se alla begrepp i ordlistan](ordlista.md#projektinstruktioner)

## Skills: uppgifter som du bara beskriver en gång

Vissa uppgifter återkommer. Att förklara ett begrepp i ett fast format, att gå igenom en gammal tenta eller att sammanfatta ett kapitel är exempel. Utan hjälp skriver jag om instruktionen varje gång, och den blir lite annorlunda varje gång.

??? begrepp "Begrepp: Skill"
    --8<-- "skill.md"

    [Se alla begrepp i ordlistan](ordlista.md#skill)

En skill är alltså en mapp, till exempel `.claude/skills/forklara/`, med en fil `SKILL.md` i. Överst står ett namn och en kort beskrivning av när skillen ska användas. Därunder står stegen:

```markdown
---
name: forklara
description: Förklara ett begrepp utifrån varför det gäller, med en konkret bild.
---

1. Fråga vilket begrepp det gäller, om det inte är angivet.
2. Slå upp definitionen i 07_fulltext/ och ange avsnittet.
3. Förklara varför definitionen ser ut som den gör.
4. Ge en konkret bild och ett litet exempel.
```

Det går att skriva en skill själv, men jag ber oftast Claude skapa den utifrån en beskrivning av vad jag vill ha. Sedan granskar jag den, eftersom det är jag som vet hur resultatet ska se ut.

## Verktygen är olika ingångar

Samma byggstenar går att nå på flera sätt. Jag ser verktygen som olika ingångar som passar olika saker, inte som steg där det sista är bäst.

### Claude-appen

Claude-appen finns på webben, på datorn och i mobilen, och det är där de flesta jobbar. Det är där jag är mest av tiden, till exempel när jag pluggar: jag ber om en förklaring, ställer följdfrågor och bollar fram och tillbaka tills jag förstår. Det gör jag inne i kursens projekt, så att Claude redan vet vad kursen handlar om.

??? begrepp "Begrepp: Projekt"
    --8<-- "projekt.md"

    [Se alla begrepp i ordlistan](ordlista.md#projekt)

Appen kan också ta längre uppgifter, arbeta med filer och lämna ifrån sig färdiga dokument. I Claude-appen på datorn kan du koppla en lokal mapp, och då kan Claude läsa och skriva filer i just den mappen och inga andra. Den delen av appen hette först Cowork och blev en del av Claude-appen i september 2026. Resonemanget om varför det spelar roll står i [kapitel 11](11-modellerna-och-troskeln.md).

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

Det projekt i appen ger utöver en mapp är framför allt tre saker. Varje projekt har ett eget minne, avgränsat till området. Chattarna ligger samlade per område och går att söka i. Och du når allt från mobilen och webben utan att datorn är igång. Det är därför jag har ett projekt per område, men en del av mitt material ligger lokalt eller i repon och kopplas in därifrån. Hur jag har delat upp det står i [kapitel 09](09-mitt-system.md).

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

## Artifacts

När Claude gör något fristående, som ett dokument, en tabell eller en liten sida, kan det visas som en artifact i ett eget fönster bredvid samtalet. Då kan jag be om ändringar i just det objektet i stället för att leta i ett långt samtal.

??? begrepp "Begrepp: Artifact"
    --8<-- "artifact.md"

    [Se alla begrepp i ordlistan](ordlista.md#artifact)

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [setup-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/02-byggstenarna.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Gå igenom vilka regler, vilket material och vilket minne det här projektet har, och om någon regel ligger på fel nivå.
    Föreslå det minsta steget som skulle göra mest skillnad.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 03: Tio sorters information](03-tio-sorters-information.md)
