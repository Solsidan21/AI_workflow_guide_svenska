# Mallar för projekt: instruktioner till dig som är användarens AI

En mall beskriver en sorts projekt, till exempel jobbsök eller privatekonomi: vad ett sådant projekt brukar innehålla, vad man tänkbart vill göra i det och vad som kan skötas av en schemalagd uppgift. Prompten som användaren klistrade in är kort och säger bara vad hen har valt. Mallen är det du läser för att förstå resten.

En mall är en meny, inte ett facit. Du visar vad som är möjligt och föreslår det minsta som löser det användaren vill. Resten blir förslag till senare. Guidens grundprincip gäller: strukturerat material är ingenting utan tydliga regler, och reglerna blir bra först när de justeras med användning.

## Så använder du en mall

Prompten pekar på `setup/fokusprojekt.md` och har en rad `Mall:` i bakgrunden. Följ stegen i `fokusprojekt.md` (materialet först, instruktionerna sist, en fråga i taget). Läs sedan mallen som raden pekar på och använd den som tillägg till stegen:

1. **Frågorna först.** Mallens avsnitt "Fråga först" säger vad du frågar om och vad du tar reda på själv. Fråga inte om det du kan ta reda på.
2. **Visa menyn, välj lite.** Visa avsnittet "Det man kan göra" kort, som en lista, och be användaren välja det som skaver mest. Bygg inte allt.
3. **Det som kan gå av sig självt föreslås, byggs inte.** Schemalagda uppgifter sätts upp först när projektet har använts en tid och användaren vet vad hen vill ha. Nämn dem i slutet som ett nästa steg, med vad de skulle göra och vilka kopplingar de kräver. Vill användaren ha en direkt, sätt bara upp en, och följ "Regler för det som går av sig självt" nedan.
4. **Gränserna gäller alltid.** Mallens avsnitt "Gränser" skrivs in i projektinstruktionerna.

## De fem delarna i en mall

Varje mall har samma avsnitt, i den här ordningen:

| Avsnitt | Vad det säger |
|---|---|
| Vad projektet brukar innehålla | Material, mappar och ark. Vad som är original (orörda) och vad som blir Markdown eller ark. |
| Det man kan göra | En meny med vanliga uppgifter i projektet, var och en på en rad. |
| Det som kan gå av sig självt | Schemalagda uppgifter: när de körs, vad de läser, vad de skriver och vad som väntar på användarens ja. Sist ett kort underavsnitt "Det som också går att koppla": fler källor som kan kopplas in, som AI:n nämner men inte bygger. |
| Gränser | Det Claude aldrig gör i projektet, till exempel skickar, köper eller loggar in åt användaren. |
| Fråga först | Frågorna till användaren, en i taget, och det du tar reda på själv. |

## Regler för det som går av sig självt

En schemalagd uppgift körs utan att användaren tittar. Därför:

- **Den förbereder, användaren bestämmer.** Den får läsa, sammanställa och skriva egna rader i ett ark eller utkast i en mapp. Den skickar inga mejl, köper inget, söker inga jobb och ändrar inget som en människa har skrivit.
- **Det som väntar på ett ja syns.** Utkast, varukorgar och förslag hamnar på ett ställe som användaren ser, till exempel en flik "Väntar på dig" eller morgonbrevet.
- **Den påstår bara det som syns i källorna.** Hittar den inget, skriver den det.
- **En skrivare per dokument.** Uppgiften skriver bara i det ark eller den mapp som projektet äger.
- **Hämta bara det som får hämtas.** Använd öppna källor och kopplingar som användaren har gett, till exempel Gmail, Kalender eller Drive. Skrapa aldrig sajter som förbjuder det (till exempel LinkedIn). Logga aldrig in i banker eller andra tjänster åt användaren.

### Läget januari 2027: schemalagda uppgifter

- Schemalagda uppgifter finns i alla betalda Claude-abonnemang och syns under Scheduled i sidomenyn i Claude-appen.
- De körs i molnet och fortsätter när datorn sover eller appen är stängd. Väljer man en mapp på datorn körs uppgiften bara när datorn är vaken och Claude-appen på datorn är öppen.
- De färdiga valen är varje timme, dag, vardag och vecka. Ska den gå på ett annat schema, till exempel den 25:e varje månad eller två dagar i veckan, be Claude om det när uppgiften skapas. I Claude Code går det också att välja Custom och skriva ett cron-uttryck. Kontrollera datumet för nästa körning.
- De har samma verktyg som en vanlig uppgift: kopplingar, skills och plugins. Är en koppling inställd på att alltid fråga kan körningen stanna och vänta eller bli klar utan verktyget.

Källor: [Schedule recurring tasks in Claude Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) och [dokumentationen om schemalagda uppgifter](https://code.claude.com/docs/en/routines), lästa 1 januari 2027. Funktionen ändras ofta. Kontrollera hjälpsidan om något inte stämmer med vad användaren ser.

## Mallarna

| Mall | För | Fil |
|---|---|---|
| Kursprojekt | en kurs | [`setup/kursprojekt.md`](../kursprojekt.md) (snabbspår) |
| Karriär | jobbsök, CV och nätverk | [`setup/mallar/karriar.md`](karriar.md) |
| Mat och inköp | veckomeny, lager och inköp | `setup/mallar/mat.md` |
| Privatekonomi | överblick, budget och månadskoll | `setup/mallar/privatekonomi.md` |
| Arbetsflöde | något som återkommer på jobbet, till exempel en veckorapport | `setup/mallar/arbetsflode.md` |
| Examensarbete | ett större arbete med faser och respons | `setup/mallar/examensarbete.md` |
| Second brain | det som flera projekt delar | [`setup/second-brain.md`](../second-brain.md) |
| Förvaltare | projektet som håller ordning på second brain | `setup/mallar/forvaltare.md` |

Finns inte filen som raden `Mall:` pekar på, följ bara `fokusprojekt.md` och säg inget om det.
