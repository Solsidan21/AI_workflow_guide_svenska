# Mall: privatekonomi

Ett projekt för användarens egna pengar: överblick, budget, månadskoll och inför större beslut. Läs `setup/mallar/README.md` först om du inte redan har gjort det. Den här mallen är ett tillägg till stegen i `setup/fokusprojekt.md` och till avsnittet "Privat projekt" där.

Projektet är ett bollplank med användarens egna siffror. Användaren bestämmer, och allt som rör banken gör hen själv.

## Vad projektet brukar innehålla

- **Kontoutdrag som original.** En fil per månad och konto i `_original/`, orörd. De kan komma in på två sätt (se "Så kommer kontoutdragen in" nedan): användaren laddar ned dem själv, eller en egen koppling hämtar dem.
- **Ekonomiarket.** Det som ska fortsätta skrivas ligger i ett ark, inte i Markdown: en flik med transaktioner (datum, belopp, text, kategori), en med budgeten och en med månadsrapporterna. Projektet är ensam skrivare i arket.
- **Fasta kostnader och abonnemang** i en kort Markdown-fil: hyra, el, försäkringar, mobil, streaming, lån. Den ändras sällan och läses varje månad.
- **Kategorierna och målet** i instruktionerna, till exempel boende, mat, transport, nöje, sparande, och vad användaren vill uppnå (buffert, sparmål, färre abonnemang). Kategorierna bestäms av användaren och justeras efter första månaden.
- **Avtal och underlag vid behov**, till exempel ett lån, ett hyresavtal eller ett elavtal, som original med en Markdown-version bredvid.

Minimera det som lagras. Det som behövs för frågan, inte hela historiken. Ett år bakåt räcker oftast för en budget.

## Så kommer kontoutdragen in

Börja alltid med det första sättet. Det andra är ett nästa steg för den som har gjort några månadskollar och vill slippa ladda ned filer.

1. **Användaren laddar ned dem.** De flesta banker låter en ladda ned kontohändelser som fil i internetbanken, men formatet skiljer sig (CSV, Excel eller PDF). Ta reda på vad användarens bank erbjuder genom att söka på bankens hjälpsidor, och ge stegen.
2. **En egen koppling hämtar dem.** Banker i EU måste låta tjänster med tillstånd läsa kontoinformation via API om kontoinnehavaren samtycker (PSD2). Några sådana tjänster har ett läge där en privatperson kopplar sina egna konton för eget bruk, till exempel Enable Banking. Användaren godkänner själv med BankID på bankens egen sida, och tjänsten ger en nyckel som bara kan läsa. Med den kan Claude hjälpa användaren att bygga en liten egen koppling, ett skript eller en MCP-server, som hämtar månadens transaktioner till `_original/` och som projektet eller den schemalagda uppgiften använder. Det finns också färdiga MCP-servrar med öppen källkod för samma sak.

För det andra sättet gäller:

- **Användaren gör inloggningen.** Claude ser aldrig BankID, lösenord eller kortnummer. Användaren skapar kontot hos tjänsten och godkänner hos banken själv.
- **Bara läsa.** Kopplingen får aldrig kunna betala eller föra över pengar. Välj kontoinformation, inte betaltjänster.
- **Nyckeln är hemlig.** Den sparas där användarens verktyg håller hemligheter, aldrig i projektfiler, ark, second brain eller ett repo.
- **Samtycket går ut.** Det måste förnyas med jämna mellanrum. Skriv in i instruktionerna att hämtningen säger till när det har gått ut, i stället för att tyst sluta fungera.
- **Kontrollera villkoren först.** Tjänster, gratislägen och vilka banker som stöds ändras ofta. Läs tjänstens aktuella villkor med användaren innan något byggs, och läs koden i en färdig MCP-server innan den kopplas.

## Det man kan göra

- **Överblick:** vart pengarna går en vanlig månad, utifrån ett eller några kontoutdrag.
- **Månadskollen:** kategorisera månadens händelser, jämför med budgeten och ta upp det som sticker ut.
- **Budget:** ett förslag utifrån utfallet och målet, som användaren ändrar och fastställer. Görs en gång per år och justeras vid behov.
- **Abonnemang och fasta kostnader:** hitta det som dras varje månad och det som har blivit dyrare.
- **Inför ett större beslut:** elavtal, bostad, bil eller resa. En jämförelse i arket räcker ofta. Kontrollera uppgifterna mot källan, och vid stora beslut: fråga någon som kan och sov på saken.
- **En lägesrapport till andra områden:** en kort sammanfattning med datum, till exempel matbudgeten som projektet för mat läser, eller vad en resa får kosta. De andra områdena läser rapporten och ser aldrig kontoutdragen (kapitel 03 under "Dela resultat, inte innehåll").

## Det som kan gå av sig självt

Föreslå det här först när användaren har gjort minst en månadskoll i en vanlig tråd och vet hur hen vill ha den.

| När | Läser | Skriver | Väntar på |
|---|---|---|---|
| Den 25:e varje månad | kontoutdraget som användaren har lagt i mappen | kategoriserade rader och en lista med avvikelser i arket | att användaren förklarar avvikelserna |
| Varje måndag (valfri) | kvitton och fakturor i mejlen, via Gmail-kopplingen | förfallodagar och belopp i arket | att användaren betalar själv |

Så fungerar månadskollen:

- **Datumet.** Den 25:e passar den som får lön då. Fråga när lönen kommer och lägg uppgiften dagen efter. Månaden räknas då från lön till lön.
- **Mappen.** Uppgiften kan bara läsa det den når när den körs. Ska den köras när datorn sover, lägg kontoutdragen i en mapp i Drive eller motsvarande som är kopplad. En mapp på datorn går bara när datorn är vaken och Claude-appen är öppen (se rutan "Läget december 2026" i README).
- **Inget utdrag, ingen gissning.** Finns inget nytt kontoutdrag skriver uppgiften det och påminner användaren om att ladda ned det. Den hittar inte på siffror och fyller inte i från förra månaden.
- **Vad som väntar syns.** Avvikelserna hamnar på ett ställe användaren ser, till exempel en flik "Väntar på dig" i arket eller i morgonbrevet om användaren har ett. Månadsrapporten skrivs först när användaren har förklarat det som stack ut.

Den andra raden kräver att användaren har kopplat Gmail och vill att projektet läser fakturamejl. Den läser bara, betalar inget och svarar inte på mejl.

### Det som också går att koppla

Nämn kort att det här går, när det passar i samtalet. Bygg det inte i set-upen, och kontrollera att källan och kopplingen finns innan du föreslår dem.

- **Fler källor till arket.** Bekräftelsemejl om abonnemang och prenumerationer kan läsas via Gmail-kopplingen, så att listan med fasta kostnader håller sig aktuell.
- **Kontoutdragen.** Den egna kopplingen till banken står under "Så kommer kontoutdragen in".

## Gränser

Skriv in de här i projektinstruktionerna:

- **Ingen inloggning åt användaren.** Be aldrig om bankinloggning, BankID, lösenord eller kortnummer, och logga aldrig in i banken. Kontoutdrag laddar användaren ned själv, eller hämtas av en koppling som läser via en tjänst med tillstånd och som användaren själv har godkänt hos banken (se "Så kommer kontoutdragen in").
- **Claude flyttar inga pengar.** Inga betalningar, överföringar, uppsägningar eller köp. Ändringar i banken gör användaren.
- **Inga råd som en rådgivare.** Inga placeringsråd, skatteråd eller råd om lån. Claude kan förklara begrepp, räkna på användarens egna siffror och visa vad olika val innebär, och säger när något bör tas med en rådgivare eller Skatteverket.
- **Bara i användarens eget konto.** Ekonomiska uppgifter läggs aldrig i ett delat projekt, ett jobbkonto eller i second brain. Second brain får bara lägesrapporten.
- **Påstå bara det som syns i underlaget.** En kategori Claude är osäker på markeras som osäker i stället för att gissas.

## Fråga först

Fråga, en sak i taget:

1. Hur håller du koll på pengarna i dag? (appen i banken, ett eget ark, inte alls)
2. Vad vill du ha hjälp med först: överblick, en budget, att hitta abonnemang eller ett beslut du står inför?
3. Vilken bank har du, och vill du ladda ned de senaste en till tre månadernas kontoutdrag nu?
4. Finns det ett mål, till exempel en buffert, ett sparmål eller något du vill ha råd med?
5. Behöver något annat område veta något, till exempel matbudgeten? (bara om användaren har fler projekt)

Ta reda på själv:

- Hur användarens bank låter en ladda ned kontohändelser och i vilket format. Ge stegen och be användaren lägga filerna i `_original/`.
- Vilka kostnader som återkommer, utifrån kontoutdragen, i stället för att fråga om varje abonnemang.
- Ett förslag på kategorier utifrån det som faktiskt finns i utdragen, som användaren ändrar.
- Om Drive eller Gmail redan är kopplat.
- Vilka tjänster som i dag låter en privatperson koppla sina egna konton i användarens land, om hen vill ha en egen koppling senare.

Börja med en månadskoll eller en överblick i en vanlig tråd. Budgeten och det som går av sig självt kommer efter det.

Källor: Betaltjänstdirektivet PSD2 hos [Handelsbanken](https://www.handelsbanken.se/sv/om-oss/juridiska-dokument/betaltjanstdirektivet-psd2) och [Lag (2010:751) om betaltjänster](https://www.riksdagen.se/sv/dokument-lagar/dokument/_sfs-2010-751), lästa 8 december 2026. Eget bruk av egna konton: [Enable Banking, linked accounts](https://enablebanking.com/docs/api/linked-accounts/) och [svenska banker hos Enable Banking](https://enablebanking.com/docs/markets/se/), lästa 9 december 2026.
