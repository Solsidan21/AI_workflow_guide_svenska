# Mall: mat och inköp

Mallen gäller ett projekt för maten i ett hushåll: vad ni ska äta, vad som finns hemma och vad som ska köpas. Läs `setup/mallar/README.md` först om du inte redan har gjort det. Mallen är en meny. Föreslå det minsta som löser det användaren vill och spara resten till senare.

Prompten kan också gälla vardagen i stort. Är det som tar mest tid något annat än maten, till exempel städning, barnens aktiviteter eller hushållets planering, följ avsnittet Privat projekt i `setup/fokusprojekt.md` och använd bara det i mallen som passar (arket i molnet, loggen, gränserna).

Det som skiljer det här projektet från de flesta andra är att det används i farten. Användaren står i köket eller i affären med mobilen och säger att mjölken är slut. Därför ska det som projektet behöver läsa och skriva ligga i molnet och nås från mobilen, inte bara i en mapp på datorn.

## Vad projektet brukar innehålla

| Del | Form | Kommentar |
|---|---|---|
| Lagret | ark i molnet, till exempel Google Sheets på Drive | Vad som finns hemma. Fliken Logg tar emot rader som "slut", "köpt" och "förbrukat" med datum. Projektet stämmer av loggen mot lagret. |
| Veckomenyer | flik i samma ark | En rad per dag: rätt, vem som äter, vad som behövs. Gamla veckor ligger kvar, så att favoriter och upprepningar syns. |
| Inköpslistan | flik i samma ark | Det som saknas för menyn plus det som har tagit slut. Bockas av i mobilen. |
| Recept | Markdown, en fil per recept | Egna recept och användarens ändringar. Recept från webben sparas som länk, ingredienser och användarens egna anteckningar, inte som en kopia av hela texten. |
| Hushållet | i second brain om användaren har ett, annars en kort fil i projektet | Vilka som äter, allergier, vad ni inte äter, smak, budget för mat. |
| Original | `_original/`, orörda | Till exempel kokböcker som foton eller PDF, eller orderbekräftelser om användaren vill följa vad maten kostar. |

Ett ark med flera flikar räcker för det mesta. Börja med bara lagret eller bara menyn om det är det användaren behöver.

**Lagret som logg.** Användaren vill ofta kunna säga att något är slut från vilken chatt som helst, inte bara i projektet. Principen en skrivare per dokument gäller ändå: projektet äger arket, och andra chattar får bara lägga till rader i fliken Logg. Det kräver en rad i användarens globala instruktioner (kontots instruktioner) som säger var arket finns och att andra chattar bara lägger till i Logg. Föreslå raden och låt användaren lägga in den själv. Ändra den inte åt hen.

## Det man kan göra

- **Veckomeny:** förslag för veckan utifrån lagret, kalendern (vem som äter hemma vilka dagar) och smaken. Användaren byter det hen inte vill ha.
- **Vad ska jag laga i dag:** ett förslag utifrån det som finns hemma, gärna det som snart blir dåligt.
- **Något är slut:** en rad i loggen, från mobilen, och varan hamnar på inköpslistan.
- **Inköpslistan:** det menyn kräver minus det som finns, plus det som har tagit slut, sorterad efter hur butiken är ordnad om användaren vill.
- **Recept med egen twist:** ett recept anpassat efter hushållet, det som finns hemma eller en allergi, sparat som Markdown.
- **Beställa hem:** Claude fyller varukorgen i matbutiken på nätet utifrån listan, och användaren granskar och beställer själv.
- **Mindre svinn:** vad som behöver ätas upp först, och rätter som tar vara på rester.
- **Matlådor och storkok:** planera några tillagningar som räcker flera dagar.
- **Budget:** hur mycket maten kostar mot det användaren vill lägga. Har användaren ett projekt för privatekonomi läser mat-projektet en kort lägesrapport med matbudgeten därifrån, inte kontoutdragen.
- **Gäster och högtider:** meny och inköp för ett tillfälle, med hänsyn till gästernas allergier.

## Det som kan gå av sig självt

Föreslå de här först när projektet har använts några veckor och användaren vet hur hen vill ha menyn. Se "Regler för det som går av sig självt" i README.

| När | Läser | Skriver | Väntar på |
|---|---|---|---|
| Söndag eftermiddag | lagret, loggen, nästa veckas kalender, hushållet, tidigare menyer | menyförslag och inköpslista i arket | användaren väljer och ändrar |
| Dagen efter, när användaren har godkänt listan | inköpslistan | varor i varukorgen i matbutiken på nätet | användaren granskar korgen, väljer leveranstid och betalar |

- Den första är en vanlig schemalagd uppgift i Claude-appen. Den behöver en koppling till arket (till exempel Google Drive) och, om kalendern ska vara med, till kalendern. Den körs i molnet.
- Den andra behöver webbläsaren på datorn, eftersom matbutikerna inte har öppna gränssnitt för varukorgen (se Läget nedan). Den kan gå på schema som en schemalagd uppgift som skapas i Claude-appen på datorn med Require this computer påslaget. Då måste datorn vara vaken och appen öppen, och användaren är själv inloggad i butiken i Chrome. Den läser bara en lista som användaren har godkänt i arket, och den slutar alltid före betalningen. Många vill hellre säga "fyll korgen" i en tråd när det passar. Föreslå det först.
- Vill användaren hellre ha förslagen i ett morgonbrev än i arket, skriv dem dit i stället.

### Det som också går att koppla

Nämn kort att det här går, när det passar i samtalet. Bygg det inte i set-upen, och kontrollera att källan och kopplingen finns innan du föreslår dem.

- **Digitala kvitton.** Skickar butiken kvitton som mejl kan en schemalagd uppgift läsa dem via Gmail-kopplingen och föreslå vad som ska in i lagret.
- **Kalendern.** Vilka som äter hemma kan läsas ur kalendern i stället för att användaren säger det varje vecka.

## Gränser

- **Claude köper aldrig.** Claude lägger inga beställningar, betalar inget och väljer ingen leveranstid åt användaren. Varukorgen väntar på användarens ja.
- **Ingen inloggning åt användaren.** Användaren loggar själv in i matbutiken i sin webbläsare. Be aldrig om lösenord, BankID eller kortnummer och spara dem inte.
- **Allergier är användarens ansvar.** Kontrollera förslag och recept mot det som står om allergier och säg tydligt när du är osäker på en ingrediens, men användaren läser innehållsförteckningen. Ge inga medicinska kostråd.
- **Hämta bara det som får hämtas.** Recept och erbjudanden läses via vanlig webbsökning eller sidor som är öppna. Skrapa aldrig en butik eller receptsajt som förbjuder det.
- **En skrivare per dokument.** Projektet äger arket. Andra chattar och schemalagda uppgifter lägger bara till rader i Logg eller skriver förslag, och ändrar inget som användaren har skrivit.
- **Ekonomin stannar hos användaren.** Mat-projektet läser en matbudget, inte kontoutdrag. Kvitton och orderbekräftelser sparas bara om användaren vill.

## Fråga först

En fråga i taget, i den här ordningen. Hoppa över det du redan vet.

1. Hur går det till i dag: planerar ni maten, eller bestäms det samma dag? Vad tar mest tid eller skaver mest?
2. Vilka äter hemma, och finns det allergier eller sådant ni inte äter?
3. Handlar ni i butik, på nätet eller både och? Vilken butik?
4. Ska du kunna nå det här från mobilen? (Svaret är nästan alltid ja. Då ligger lagret och listorna i ett ark i molnet.)
5. Vill du följa vad maten kostar? Fråga bara om användaren tar upp pengar eller budget.

Ta reda på själv:

- om Google Drive (eller en annan molntjänst för ark) och kalendern är kopplade,
- om användaren har second brain med en profil, och vad det redan säger om hushållet,
- om användaren har ett projekt för privatekonomi med en lägesrapport,
- om Claude in Chrome eller den inbyggda webbläsaren i Claude-appen på datorn finns, men först när beställning blir aktuellt,
- om butiken användaren nämner har hemleverans eller hämtning där hen bor, med webbsökning.

Bygg i början bara det användaren valde, till exempel lagret och fliken Logg, eller veckomenyn. Beställning och schemalagda uppgifter kommer när det andra har använts en tid.

### Läget januari 2027: matbutiker och webbläsaren

- De stora svenska matbutikerna har inga öppna gränssnitt för att fylla en varukorg. Det som finns är inofficiella skrapor, och dem använder du inte. Varukorgen fylls därför i webbläsaren på datorn, där användaren själv är inloggad.
- Claude in Chrome finns i alla betalda abonnemang. På Pro, Max och Ultra ligger schemat inte längre i webbläsartillägget utan i Claudes schemalagda uppgifter: skapa uppgiften i Claude-appen på datorn och slå på Require this computer. Den körs när datorn är vaken och appen är öppen.
- Schemalagda uppgifter i Claude-appen körs i molnet och når arket och kalendern via kopplingar. Se rutan i README.

Källor: [Get started with Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome), läst 1 januari 2027, och webbsökning efter öppna API:er hos ICA, Coop och Axfood, 8 december 2026. Kontrollera igen om användaren nämner en butik som säger sig ha en koppling.
