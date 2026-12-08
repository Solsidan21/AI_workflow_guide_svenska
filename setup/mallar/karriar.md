# Mall: Karriär (jobbsök, CV och nätverk)

Den här mallen gäller ett projekt för användarens karriär. Jobbsök, CV och nätverk är uppgifter i samma projekt, inte tre projekt: de delar samma underlag (vem användaren är och vad hen har gjort) och samma ark (vilka bolag och kontakter som är aktuella). Läs först `setup/mallar/README.md` för hur en mall används.

Karriärprojektet är privat. Det hålls isär från användarens jobbprojekt även när hen söker nytt jobb inom samma bransch, och inget från det nuvarande jobbets konto eller dokument kopieras in.

## Vad projektet brukar innehålla

| Del | Vad det är | Form |
|---|---|---|
| `_original/` | CV:n, betyg, intyg, examensbevis och gamla brev som filer | Orörda original, ändras aldrig |
| `kontext/cv.md` | Ett grund-CV med alla erfarenheter, längre än något CV som skickas. Varje anpassat CV görs ur det | Markdown |
| `kontext/erfarenheter.md` | Konkreta exempel per erfarenhet: vad användaren gjorde, hur och vad det ledde till. Underlag för brev och intervjuer | Markdown |
| `kontext/brev-mall.md` och tidigare brev | Hur användaren brukar skriva, så att tonen blir hens egen | Markdown |
| `skickat/` | Exakt det som skickades: brevet och CV:t per ansökan, med datum och bolag i filnamnet | Markdown eller PDF, ändras inte efteråt |
| Arket Jobbsök | Flikarna Annonser (intressanta tjänster), Sökta (status per ansökan) och Kontakter (vem, var ni har setts, vad som skickats och när) | Ett ark, eftersom det fortsätter att skrivas och ska nås från mobilen |

Har användaren ett second brain med en profil läser projektet profilen därifrån i stället för att kopiera in den. Erfarenheter som bara gäller jobbsöket ligger kvar i projektet.

Börja inte med alla delar. Det vanligaste första steget är grund-CV:t som Markdown och fliken Sökta. Resten kommer när det behövs.

## Det man kan göra

- Gå igenom en annons: hur väl den passar, vad som saknas och vad som är värt att fråga om.
- Anpassa CV:t till en roll ur grund-CV:t, utan att lägga till något som inte står där.
- Ta fram ett brevutkast som användaren skriver om till sitt eget.
- Ta reda på fakta om bolaget och rollen inför en ansökan eller intervju, från bolagets egen sida och öppna källor, med länkar.
- Träna inför en intervju: troliga frågor för rollen, Claude frågar som intervjuaren och ger återkoppling på svaren.
- Efter en intervju: anteckningar om vad som sades och ett utkast till tackmejl.
- Nätverk: vilka som är värda att höra av sig till, ett utkast per kontakt och en påminnelse att följa upp.
- Förslag på LinkedIn-profilens rubrik och om-text, som användaren själv lägger in.
- Läget just nu: vad som väntar på svar, vad som behöver följas upp och vilka tjänster som stänger snart.

## Det som kan gå av sig självt

Föreslå de här när projektet har använts en tid och användaren vet vilka sökningar som ger något. Sätt upp högst en i taget.

| Uppgift | När | Läser | Skriver | Väntar på dig |
|---|---|---|---|---|
| Annonsbevakning | Måndag och torsdag morgon | Platsbanken via Arbetsförmedlingens öppna API JobSearch, med användarens sökord och ort. Jobbmejl i Gmail, till exempel LinkedIns jobbaviseringar och bevakningar på andra jobbsajter som användaren själv har ställt in | Nya rader i fliken Annonser: titel, bolag, ort, sista ansökningsdag, länk och en mening om hur den passar profilen. Dubbletter och redan sökta tas bort | Du väljer vilka du söker |
| Svarskoll | Varje morgon | Gmail, efter mejl från bolagen i fliken Sökta | Status och datum i fliken Sökta, och ett förslag på nästa steg (till exempel boka intervju eller följ upp) | Inget, förslagen syns i arket eller morgonbrevet |

Det här behövs:

- **Platsbanken:** JobSearch är öppet, kräver ingen nyckel eller registrering och har öppen licens (CC0). Uppgiften hämtar sökresultaten som JSON med webbhämtning. Fråga användaren efter sökord och ort, eller föreslå dem ur CV:t.
- **LinkedIn och andra jobbsajter:** användaren ställer själv in jobbaviseringar på sajten, så att de kommer som mejl. Uppgiften läser bara mejlen via Gmail-kopplingen. Skrapa aldrig LinkedIn eller andra sajter, och logga aldrig in där åt användaren.
- **Arket:** Google Sheets via Drive-kopplingen, eller ett ark i projektmappen om uppgiften körs med en mapp på datorn.

En bevakning som har körts ett par veckor utan träffar ska säga det, inte fylla arket med sämre träffar. Föreslå då att användaren justerar sökorden.

### Läget december 2026: källorna till bevakningen

- Arbetsförmedlingens JobSearch söker bland annonserna i Platsbanken. Ingen API-nyckel, ingen registrering, licens CC0.
- LinkedIn förbjuder program och tillägg som automatiserar aktivitet på sajten, till exempel att skicka meddelanden eller hämta data. Därför går LinkedIn bara via de mejl som användaren själv får.

Källor: [JobSearch, Arbetsförmedlingens dataportal](https://data.arbetsformedlingen.se/dataservice/jobsearch/) och [Prohibited software and extensions, LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341387), lästa 8 december 2026.

### Det som också går att koppla

Nämn kort att det här går, när det passar i samtalet. Bygg det inte i set-upen, och kontrollera att källan och kopplingen finns innan du föreslår dem.

- **Intervjutider till kalendern.** När ett bolag föreslår en tid kan Claude lägga in den via kalenderkopplingen, efter användarens ja.
- **Bolaget inför en intervju.** Grunddata om bolaget finns gratis via SCB:s öppna API för företagsinformation (värdefulla datamängder), och nyheter via webbsök.

## Gränser

Skriv in de här i projektinstruktionerna:

- **Inget skickas utan ett ja.** Ansökningar, mejl och meddelanden skickar användaren själv, eller Claude skickar exakt den text som användaren har godkänt i stunden. Schemalagda uppgifter skickar aldrig något.
- **LinkedIn sköts för hand.** Claude skriver utkast till meddelanden och profiltext, och användaren lägger in och skickar dem själv.
- **Inget påhittat.** Varje erfarenhet, siffra, titel och examen i ett CV eller brev ska finnas i underlaget. Saknas något, fråga i stället för att fylla i.
- **Användarens egen röst.** Skriv utkast, inte färdiga texter som användaren inte står för.
- **Kontakter med måtta.** Om andra personer sparas bara det användaren själv har lagt in och det som behövs för att höra av sig: namn, var ni har setts, vad som har skickats och när. Inga personnummer eller känsliga uppgifter.
- **Jobbet hålls utanför.** Inga dokument eller uppgifter från användarens nuvarande arbetsplats kopieras in, och karriärprojektet ligger aldrig i jobbets konto.

## Fråga först

En fråga i taget, och hoppa över det som bakgrunden redan svarar på:

1. Hur söker du i dag, och vad skaver mest? Till exempel att varje ansökan börjar från noll, att du tappar bort vad du har sökt, att du inte vet vad du ska svara på intervjuer eller att nätverket inte blir av.
2. Vad söker du: roll, bransch, ort eller distans, och när vill du ha börjat?
3. Var ligger CV, betyg och gamla brev i dag?
4. Vill du nå arket från mobilen? Då ligger det i molnet, annars räcker en mapp på datorn.

Ta reda på själv:

- Vilka kopplingar som finns (Gmail, Drive, Kalender). Fråga bara om en saknas och behövs.
- Sökord och yrkesbenämningar ur CV:t och det användaren söker.
- Vanliga intervjufrågor och krav för rollen, och fakta om bolaget, från öppna källor.

Bevakningarna (vilka sajter och sökord) tas upp först när projektet har använts en tid, enligt "Det som kan gå av sig självt" ovan.
