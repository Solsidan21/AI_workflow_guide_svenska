# Mall: ett arbetsflöde på jobbet

Läs `setup/mallar/README.md` först. Den här mallen gäller något som återkommer på jobbet: en veckorapport, ett månadsbrev till kunder, en uppföljning efter varje möte, en standardanalys som görs om för varje ny kund. Det som skiljer det från ett uppdrag är att samma sak görs om och om igen, i samma format, för samma läsare. Ett uppdrag med en kund följer avsnittet "Jobbprojekt" i `setup/fokusprojekt.md` utan den här mallen.

Exemplet nedan är veckorapporten. Byt ut den mot det användaren gör.

**Vad arbetsplatsen tillåter kommer först.** Innan du frågar om något annat, ta reda på vilka regler arbetsplatsen har för AI och vilket konto projektet ska ligga i (punkt 1 i "Jobbprojekt" i `fokusprojekt.md`). Svaret avgör vilket material som får läggas in, om kopplingar till mejl och kalender går att använda och om något kan gå av sig självt.

## Vad projektet brukar innehålla

- **Formatet:** mallen för rapporten eller leveransen, om arbetsplatsen har en, annars de två eller tre senaste exemplen. Original ligger orörda i `_original/`. Innehållet skrivs om till Markdown.
- **Tidigare leveranser:** de senaste rapporterna som Markdown, en fil per gång med datum i namnet (`2026-12-04_veckorapport.md`). De visar ton, längd och vad läsaren brukar fråga om.
- **Läsaren:** vem som läser (chefen, kunden, gruppen), vad hen använder rapporten till och vad hen har sagt om tidigare rapporter. Står i instruktionerna, inte i en fil.
- **Arbetsplatsens regler och begrepp:** finns ett company brain eller en intern sida med mallar och regler, läses den där den ligger, om det finns en koppling. Den kopieras inte in.
- **Egna anteckningar:** det användaren skriver under veckan, till exempel en fil `veckans-anteckningar.md` eller en lista i telefonen.

Kunduppgifter, personuppgifter och interna dokument läggs bara in om arbetsplatsen tillåter det och projektet ligger i jobbets konto.

## Det man kan göra

- Skriva ett utkast till veckans rapport från anteckningar, mejl och kalender.
- Granska ett eget utkast mot formatet och det läsaren brukar fråga om.
- Korta ned eller skriva om för en annan läsare, till exempel en sammanfattning för ledningen.
- Förbereda ett möte: vad som hänt sedan förra gången, öppna frågor och beslut som väntar.
- Hålla en lista över öppna punkter som följer med från vecka till vecka.
- Göra om en standardanalys för en ny kund eller period, med samma struktur som förra gången.
- Se tillbaka över en period: vad som återkommer, vad som har blivit gjort.

## Det som kan gå av sig självt

| När | Läser | Skriver | Väntar på |
|---|---|---|---|
| Fredag morgon | veckans mejl och kalender, via kopplingar, och veckans anteckningar | ett utkast till rapporten i arbetsmappen, i formatet | användarens granskning |

Uppgiften skickar aldrig rapporten. Användaren läser utkastet, rättar och skickar själv.

Det kräver tre saker, och saknas någon av dem föreslår du inte uppgiften:

1. **Arbetsplatsen tillåter det.** Att en AI läser jobbets mejl och kalender är något arbetsplatsen bestämmer, inte användaren.
2. **En koppling finns.** På Team och Enterprise måste kopplingen vara påslagen i organisationen innan användaren kan logga in i den. Är den inte det slår en ägare på den. För Microsoft 365 behöver också en administratör hos arbetsplatsen godkänna den en gång.
3. **Projektet ligger i det konto som kopplingen hör till.** Jobbets mejl kopplas inte till ett privat konto om arbetsplatsen inte uttryckligen tillåter det.

Går det inte, fungerar samma flöde för hand: användaren klistrar in veckans anteckningar eller punkter i en chatt i projektet på fredag, och Claude skriver utkastet. Det är ofta där man ska börja ändå.

### Läget januari 2027: kopplingar till jobbets mejl och kalender

- **Microsoft 365** (Outlook, kalender, SharePoint, OneDrive, Teams) finns i alla abonnemang. På Team och Enterprise slår en ägare på den i organisationens inställningar, och en global administratör i Microsoft Entra godkänner den en gång. Den läser bara det användaren själv kommer åt. Ett jobbkonto kan skriva, till exempel skicka mejl, när skrivverktygen är på. Det är de från början hos organisationer som lade till kopplingen efter den 9 november 2026. Administratören kan stänga av dem. Ett privat Microsoft-konto kopplar användaren själv (Outlook, kalender och egen OneDrive, inte Teams eller SharePoint).
- **Google Workspace** (Gmail, Kalender, Drive) finns för alla. På Team och Enterprise är de ofta på för nya organisationer, annars slår en ägare på dem. Gmail kan skicka mejl och Kalender kan skapa händelser. Som standard frågar Claude före varje sådan åtgärd utanför läget Auto. Skriv därför in i instruktionerna att inget skickas utan användarens ja, och låt schemalagda uppgifter bara skriva utkast.

Källor: [Set up the Microsoft 365 connector](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector) och [Use Google Workspace connectors](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors), lästa 1 januari 2027.

### Det som också går att koppla

Nämn kort att det här går, när det passar i samtalet. Bygg det inte i set-upen, och kontrollera att källan och kopplingen finns innan du föreslår dem.

- **Projektverktyg.** Jobbar teamet i Jira, Asana eller Linear finns färdiga kopplingar, så att veckans ärenden kan komma med i utkastet. Samma regel: arbetsplatsen bestämmer.
- **Det som återkommer oftare.** Samma mönster fungerar för en daglig sammanfattning av mejl eller ett utkast inför ett möte som finns i kalendern.

## Gränser

- Claude skickar ingen rapport, inget mejl och ingen mötesinbjudan. Utkast väntar på användaren.
- Inget från jobbet kopieras till användarens privata projekt eller second brain, och inget privat in hit.
- Bolagets material läses där det ligger. Det som inte får kopieras, kopieras inte.
- Claude påstår bara det som står i källorna. Saknas något för veckan, skriver utkastet det i stället för att fylla i.
- Ingen ny koppling, inget delat projekt och ingen schemalagd uppgift utan att arbetsplatsen tillåter det.

## Fråga först

En fråga i taget, i den här ordningen:

1. Vilka regler har arbetsplatsen för AI, och har jobbet ett eget Claude-konto? Vet användaren inte, föreslå att hen frågar sin chef innan ni lägger in något internt, och fortsätt med det som inte är internt.
2. Vad är det som återkommer, hur ofta och vem läser det?
3. Har arbetsplatsen en mall för det, eller finns några tidigare exempel att utgå från? Be användaren lägga in två eller tre.
4. Var kommer underlaget ifrån i dag: mejl, kalender, egna anteckningar, ett system på jobbet?

Ta reda på själv: formatet och tonen ur de tidigare exemplen, vilka rubriker som alltid finns med och vad som varierar, och vilka kopplingar som redan finns i projektet. Fråga inte om det.
