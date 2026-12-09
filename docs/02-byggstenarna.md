# Kapitel 02 — Byggstenarna

*Fyra delar som finns i alla verktyg, och hur reglerna lägger sig i lager.*

!!! abstract "Kort version"
    - Fyra byggstenar: **regler**, **material**, **minne** och **automatisering**.
    - Ett projekt i Claude-appen och en mapp med en CLAUDE.md är samma sak. Jobbar du i mappar har du inte gjort fel.
    - Regler gäller i lager: kontot, projektet eller mappen, undermappen. Var du startar avgör vilka som gäller.
    - Det som måste gälla varje gång står i reglerna, inte i minnet.

---

## Byggstenarna

| Byggsten | Vad den gör | I Claude-appen | I en mapp |
|---|---|---|---|
| **Regler** | Gäller varje gång, så du slipper upprepa dig | Projektinstruktioner | CLAUDE.md (AGENTS.md i andra verktyg) |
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
    | Second brain | Natten städar och föreslår, morgonbrevet sammanfattar | schemalagda uppgifter som läser arket |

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

Projekt ser inte varandra och kan inte ligga i varandra. Det ger ren kontext, men det finns ingen övermapp. Ett gemensamt second brain och en förvaltare ([kapitel 04](04-hur-systemet-vaxer.md)) är mitt sätt att få en.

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
- **Claude Code.** Claude arbetar direkt i en mapp eller ett repo. Jag bygger mitt upplägg och den här guiden där. Du behöver inte kunna programmera.
- **ChatGPT och Codex.** Motsvarigheter till nästan allt, med regelfilen AGENTS.md.

Projekt i appen ger utöver en mapp ett eget minne per område, chattarna samlade och åtkomst från mobilen.

??? begrepp "Begrepp: Claude Code"
    --8<-- "claude-code.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-code)

## Projekten ser olika ut hos olika användare

Anthropic rullar ut en ny projektvy gradvis, och webben och datorappen skiljer sig. Byggstenarna är desamma, bara knapparna sitter på olika ställen. Därför skriver jag inte ut knappnamn, och set-up-sessionen frågar vad du ser innan den säger var du ska klicka.

## Samma ting under olika namn

| Det du vill ha | Claude | ChatGPT |
|---|---|---|
| Samlad kontext för ett område | Projekt | Projekt, Custom GPTs |
| Minne mellan samtal | Minne och sökning i chattar | Minne |
| Regelfil i en mapp | CLAUDE.md | AGENTS.md |
| Agent för kod och filer | Claude Code | Codex |
| Uppgifter vid bestämda tider | Schemalagda uppgifter | Schemalagda uppgifter |
| Återanvändbara arbetssätt | Skills | Skills, Custom GPTs |

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [set-up-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/02-byggstenarna.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Gå igenom vilka regler, vilket material och vilket minne det här projektet har, och om någon regel ligger på fel nivå.
    Föreslå det minsta steget som skulle göra mest skillnad.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 03: Tio sorters information](03-tio-sorters-information.md)
