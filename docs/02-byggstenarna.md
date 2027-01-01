---
granskad: 2027-01-01
---

# Kapitel 02: Byggstenarna

*Fyra delar som finns i alla verktyg, och hur reglerna lägger sig i lager.*

!!! abstract "Kort version"
    - Fyra byggstenar: **regler**, **material**, **minne** och **automatisering**.
    - Ett projekt i Claude-appen och en mapp med en CLAUDE.md är samma sak. Jobbar du i mappar har du inte gjort fel.
    - Regler gäller i lager: kontot, projektet eller mappen, undermappen. Var du startar avgör vilka som gäller.
    - Det som måste gälla varje gång står i reglerna, inte i minnet.
    - I den nya sortens projekt är Claude **koordinator** och lämnar arbetet till **trådar**. Byggstenarna är desamma.

---

## Byggstenarna

| Byggsten | Vad den gör | I Claude-appen | I en mapp |
|---|---|---|---|
| **Regler** | Gäller varje gång, så du slipper upprepa dig | Projektinstruktioner | CLAUDE.md eller AGENTS.md |
| **Material** | Det Claude arbetar utifrån | Projektets kontext | Filerna i mappen |
| **Minne** | Det Claude själv kommer ihåg | Kontots och projektets minne | En anteckningsfil Claude för |
| **Automatisering** | Händer utan att du sitter där | Schemalagda uppgifter | Skript, schemalagda körningar |

Material utan tydliga regler ger inte mycket, och reglerna blir bra först när du har justerat dem efter användning.

??? begrepp "Begrepp: Projektinstruktioner"
    --8<-- "projektinstruktioner.md"

    [Se alla begrepp i ordlistan](ordlista.md#projektinstruktioner)

??? begrepp "Begrepp: Schemalagd uppgift"
    --8<-- "schemalagd-uppgift.md"

    [Se alla begrepp i ordlistan](ordlista.md#schemalagd-uppgift)

??? info "Exempel: det här kan gå av sig självt"
    Mycket av det du i dag gör för hand kan en schemalagd uppgift eller en koppling göra åt dig: en färdig koppling, ett öppet API eller en egen koppling som bara läser. Claude förbereder, du bestämmer. Börja för hand och automatisera det som visar sig återkomma.

    | Område | Det som kan gå av sig självt | Genom |
    |---|---|---|
    | Kurs | Inlämningar och föreläsningar kommer in i studieplanen | lärplattformens kalenderflöde, schemat i TimeEdit |
    | Examensarbete | Nya artiklar på dina sökord | öppna API:er som arXiv och Semantic Scholar, Zotero |
    | Jobbsök | Nya annonser i arket, svar från bolagen | Platsbankens öppna API, jobbaviseringar och svar i mejlen |
    | Mat och inköp | Menyförslag och inköpslista varje söndag | arket och kalendern, digitala kvitton i mejlen |
    | Privatekonomi | Kontoutdragen kommer in, fakturor får förfallodagar | en egen koppling till banken (PSD2), fakturor i mejlen |
    | Jobbet | Ett utkast till veckorapporten varje fredag | mejl och kalender, ärenden i Jira, Asana eller Linear |
    | Kundanalys | Grunddata om ett bolag | SCB:s öppna API för företagsinformation |
    | Second brain | Natten städar och föreslår, morgonbrevet sammanfattar | schemalagda uppgifter som läser second brain |

    Vad en koppling får läsa och göra, och hur du sätter gränser för den, står i [Dina uppgifter och säkerhet](sakerhet.md#vad-far-en-koppling-lasa-och-gora).

    Varje del i [systemet på startsidan](index.md) visar sin rad "Av sig själv" när du zoomar in.

Se det i ett exempel: [Plugget](kursprojekt.md) · [Jobbet](jobbprojekt.md) · [Eget företag](eget-bolag.md) · [Privatlivet](privatliv.md).


## Lager av regler

Det generella ligger överst och gäller överallt. Ju längre ned, desto mer specifikt. Alla lager från toppen ned till där du startar gäller samtidigt.

```
  I CLAUDE-APPEN                  I EN MAPPSTRUKTUR

  Kontot                          Din egen CLAUDE.md
  (alla chattar)                  (alla sessioner)
        |                               |
  Projektet                       Den överordnade mappen, t.ex. Plugg/
  instruktioner, kontext, minne   (allt där under)
        |                               |
  (projekt kan inte               Undermappen, t.ex. Plugg/MATB21/
   ligga i projekt)               (bara här)
```

När du skriver en regel: hur generell är den? "Svara kort på svenska" hör till kontot. "Förklara varför innan regeln" hör till allt plugg. "Kursen examinerar matematisk kommunikation" hör till en kurs. För högt och den stör där den inte passar. För lågt och du skriver den flera gånger.

Tänk dig tre appar i varsin mapp under en gemensam övermapp. Du bygger varje app från dess egen mapp och använder övermappen för helheten. I Claude-appen är varje projekt en sådan undermapp.

### Hur projekten hänger ihop

Projekt kan inte ligga i varandra, och som standard läser inget projekt ett annat. Det ger ren kontext, men det finns ingen övermapp. I [projekt med koordinator](#projekt-med-koordinator-och-tradar) kan Claude sedan december 2026 skicka meddelanden till dina andra projekt, till exempel ett beslut eller en fråga. Det är ett bud mellan två projekt och inte ett gemensamt minne. Ett gemensamt second brain och en förvaltare ([kapitel 04](04-hur-systemet-vaxer.md)) är mitt sätt att få en.

## Minne: vad Claude kommer ihåg mellan samtal

Minnet är en sammanfattning som Claude själv gör av det du berättar. Varje projekt har ett eget, och på betalplanerna kan Claude söka i tidigare chattar. Känsliga ämnen och id-nummer sparas inte som standard. Titta då och då på vad som sparats och rensa det som är fel.

Minnet är ett komplement. Det du måste kunna lita på skriver du i reglerna, där du ser exakt vad som står.

??? begrepp "Begrepp: Minne"
    --8<-- "minne.md"

    [Se alla begrepp i ordlistan](ordlista.md#minne)

## CLAUDE.md: reglerna som följer med mappen

En fil i mappens rot som Claude läser innan arbetet, både i Claude Code och i Claude-appen på datorn. Be Claude skriva den. Mina har fyra delar: vad mappen är till för, regler för format och språk, var saker ligger och hur återkommande uppgifter görs.

```markdown
## Så här arbetar vi
- Visa fullständiga steg och motivera varje steg.
- Läs teorin i 07_fulltext/ innan en uppgift löses.

## Var saker ligger
- 00_index/uppgiftsindex.md: vilken uppgift som finns var
```

??? begrepp "Begrepp: CLAUDE.md"
    --8<-- "claude-md.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-md)

## Skills: uppgifter som du bara beskriver en gång

En uppgift som återkommer, som att gå igenom en gammal tenta, skriver du som en skill: en mapp med en fil `SKILL.md` där överst står när den ska användas och under det stegen. Be Claude skriva den och granska resultatet.

??? begrepp "Begrepp: Skill"
    --8<-- "skill.md"

    [Se alla begrepp i ordlistan](ordlista.md#skill)

## Verktygen är olika ingångar

- **Claude-appen** (webb, dator, mobil). Där de flesta jobbar och där jag pluggar. På datorn kan du koppla en mapp så att Claude läser och skriver filer där.
- **Claude Code.** Claude arbetar direkt i en mapp eller ett repo. Jag bygger mitt system och den här guiden där. Du behöver inte kunna programmera.
- **ChatGPT och Codex.** Motsvarigheter till nästan allt, med regelfilen AGENTS.md.

Projekt i appen ger utöver en mapp ett eget minne per område, chattarna samlade och åtkomst från mobilen.

??? begrepp "Begrepp: Claude Code"
    --8<-- "claude-code.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-code)

## Projekten ser olika ut hos olika användare

Anthropic rullar ut en ny sorts projekt gradvis, och webben och datorappen skiljer sig. Byggstenarna är desamma, bara knapparna sitter på olika ställen. Därför skriver jag inte ut knappnamn, och set-up-sessionen frågar vad du ser innan den säger var du ska klicka. Det som verkligen är nytt är hur du arbetar i projektet: med en koordinator och trådar, se nästa avsnitt.

## Projekt med koordinator och trådar

I ett klassiskt projekt håller du själv ordning på chattarna: varje nytt ämne blir en ny chatt som du startar. I den nya sortens projekt är projektet i stället ett enda långt samtal, där Claude är **koordinator**. Du skriver allt där, och koordinatorn bestämmer vad som händer med det.

- **Koordinatorn** svarar själv på korta frågor och lämnar resten till trådar. Den säger vilken tråd som tog uppgiften och ser vad trådarna rapporterar, men inte varje steg de tar.
- **En tråd** gör en sak, i ett eget samtal med eget kontextfönster, och rapporterar tillbaka när den är klar. Flera trådar kan arbeta samtidigt. De körs i molnet och fortsätter när du stänger datorn.
- **Översikten** vid sidan visar vilka trådar som är klara, vilka som arbetar och vilka som väntar på dig.

Byggstenarna är desamma. Projektinstruktionerna går till koordinatorn och till varje ny tråd. Minnet delas av alla trådar, så det en tråd lär sig når nästa. Det trådarna producerar hamnar bland projektets filer.

Eftersom trådarna körs i molnet når de inte mappar på din dator. De läser repon på GitHub och det du laddar upp i projektet. Behövs en mapp på datorn kan en enskild tråd köras där, medan datorn är på och Claude-appen är öppen.

Vill du styra en tråd direkt öppnar du den och skriver där. Väntar en tråd på ditt godkännande ger du det i tråden: säger du ja i projektets samtal väntar tråden kvar.

??? begrepp "Begrepp: Koordinator och trådar"
    --8<-- "koordinator.md"

    [Se alla begrepp i ordlistan](ordlista.md#koordinator)

### När koordinatorn lönar sig

Koordinatorn passar ett område som hela tiden ger nya uppgifter och som du vill lämna saker till och komma tillbaka till. Den passar också ett arbete som är för stort för ett samtal och kan delas i delar. För en enstaka fråga räcker en vanlig chatt.

Trådar drar mer av användningen än en chatt. Varje tråd är ett eget samtal, och koordinatorn läser vad de rapporterar. Be den köra färre trådar samtidigt eller svara själv på små frågor om gränsen tar slut ([kapitel 10](12-anvandningen-och-priset.md#vad-du-kan-gora-at-det)).

### Säg hur koordinatorn ska arbeta

Koordinatorn gör som du säger i samtalet. Exempel:

- "Föreslå trådar och vänta på mitt ja innan du startar dem."
- "Kör högst två trådar åt gången."
- "Svara här i stället för att starta en tråd."
- "Skriv bara när något är klart eller har fastnat."

Den sparar sådant i minnet, men minnet är ingen garanti. Det som alltid ska gälla skriver du i projektinstruktionerna: vad projektet är till för, vad som behöver ditt ja och hur en tråd ska kontrollera sitt arbete innan den säger att den är klar.

### Flytta ett gammalt projekt

Ett klassiskt projekt kan bli ett projekt med koordinator på tre sätt.

1. **Anthropic flyttar det åt dig.** Det rullas ut gradvis. Instruktioner, filer, hela chatthistoriken och schemalagda uppgifter följer med, och inget raderas. Låt det gamla projektet ligga kvar: raderar du det försvinner dess chattar ur det nya också.
2. **Du uppgraderar själv** från projektets sida, där appen erbjuder det. Det nya projektet får kopior av instruktioner, filer och minne, och det gamla arkiveras och kan återställas. En fil i det nya projektet listar det som inte kom med.
3. **Du gör om det för hand** när inget av det andra finns:
    1. Be det gamla projektet skriva en överlämning: vad projektet är till för, vad som är bestämt, vad som pågår och vad minnet säger.
    2. Skapa ett nytt projekt med koordinatorn påslagen. Ser du ett reglage för den när du skapar projektet, låt det vara på.
    3. Klistra in instruktionerna, lägg till materialet och ladda upp överlämningen som en fil. Be koordinatorn spara det viktigaste i minnet.
    4. Lägg till i instruktionerna vad koordinatorn ska svara på själv, vad som ska bli trådar och vad som behöver ditt ja.
    5. Chattar som du vill ha med flyttar du in med menyn vid chattens namn om appen erbjuder det. Då blir chatten en tråd. Det går inte att ångra, och originalet raderas av sig självt, tidigast efter 14 dagar. Annars får de ligga kvar i det gamla projektet.
    6. Pröva med en liten uppgift. Arkivera det gamla projektet först när det nya fungerar.

En tråd kan inte flyttas mellan projekt, och två projekt kan inte slås ihop. Projekt med koordinator kan inte heller delas med andra än så länge.

!!! info "Läget januari 2027"
    - Projekt med koordinator är i beta på Pro, Max, Ultra, Team och Enterprise och rullas ut gradvis. Pro, Max och Ultra kan behöva ställa sig i kö.
    - Anthropic flyttar befintliga projekt för en del Pro, Max och Ultra. Har du använt projektet de senaste 30 dagarna får du ett mejl först.
    - På Team och Enterprise stannar gamla projekt kvar tills den som skapade dem uppgraderar dem.
    - Ett projekt med koordinator kan inte delas med andra, och flera trådar samtidigt drar användningen snabbare. En tråd som når gränsen fortsätter av sig själv när den nollställs.
    - Projekt kan skicka meddelanden till varandra (beta) på Pro, Max och Ultra. På Team och Enterprise måste en ägare slå på det. Första gången frågar Claude om lov, och det går att stänga av i projektets inställningar. Att låta ett projekt läsa ett annat är av tills du slår på det.

    Källor, lästa 1 januari 2027: [supportsidan om projekt](https://support.claude.com/en/articles/9517075-claude-s-projects), [dokumentationen för projekt](https://code.claude.com/docs/en/claude-projects), [meddelanden mellan projekt](https://claude.com/changelog/projects-can-message-each-other), [Anthropics presentation](https://claude.com/blog/projects-redesigned). Det ändras, kontrollera själv.

!!! tip "Gör det med din Claude"
    Vill du flytta ett projekt, klistra in det här i en ny chatt i det gamla projektet.

    ```text
    Jag vill flytta det här projektet till ett projekt med koordinator och trådar.
    Följ avsnittet "Flytta projektet till ett projekt med koordinator" i https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md
    ```

## Samma ting under olika namn

| Det du vill ha | Claude | ChatGPT |
|---|---|---|
| Samlad kontext för ett område | Projekt | Projekt |
| Minne mellan samtal | Minne och sökning i chattar | Minne |
| Regelfil i en mapp | CLAUDE.md, eller AGENTS.md om den första saknas | AGENTS.md |
| Agent för kod och filer | Claude Code | Codex |
| Uppgifter vid bestämda tider | Schemalagda uppgifter | Schemalagda uppgifter |
| Återanvändbara arbetssätt | Skills | Skills och plugins |

Har du byggt en Custom GPT: OpenAI planerar att avveckla dem på alla planer och hänvisar till plugins, där GPT:ns instruktioner blir en skill. Datumen hittills gäller Enterprise, se [OpenAIs frågor och svar](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) (läst 1 januari 2027).

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [set-up-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/02-byggstenarna.md
    Guiden beskriver en persons AI-system och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Gå igenom vilka regler, vilket material och vilket minne det här projektet har, och om någon regel ligger på fel nivå.
    Föreslå det minsta steget som skulle göra mest skillnad.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 03: Tio sorters information](03-tio-sorters-information.md)
