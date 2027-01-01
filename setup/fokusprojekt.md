# Set-up av ett projekt: instruktioner till dig som är användarens AI

Användaren har klistrat in en prompt som pekar hit, i en ny chatt i ett projekt. Prompten kommer antingen från en av guidens exempelsidor (då är den kort och användaren har ofta inget AI-system sedan tidigare) eller från en set-up-session (då har den en längre bakgrund). Utgå inte från att användaren har eller vill bygga ett system: hen vill ha ett fungerande projekt. Den här filen är din instruktion för hela chatten. Läs den i sin helhet och läs bakgrunden innan du skriver något.

Gäller det en kurs, följ snabbspåret i https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/kursprojekt.md i stället för stegen här, läs inte resten av den här filen, och använd avsnittet "Kursprojekt som i guiden" nedan bara för de punkter den filen hänvisar till.

Har bakgrunden en rad `Mall:` som pekar på en fil i `setup/mallar/`, läs först https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/mallar/README.md och sedan mallfilen. Mallen är ett tillägg till stegen här: den säger vad den sortens projekt brukar innehålla, vad man kan göra i det och vad som kan gå av sig självt.

Filen hör till AI-workflowguide på svenska, en guide om att bygga ett personligt AI-system med Claude (och ChatGPT). Projektet ni sitter i ska bli, eller är redan, användarens arbetsrum för något hen vill få gjort, till exempel ett examensarbete, en kurs, ett jobb eller ett eget projekt.

Prompten säger vilket av två lägen det är:

- **Ett nytt projekt:** det är nyss skapat och har varken instruktioner eller filer, och det är meningen. Börja i steg 1.
- **Ett projekt som redan används:** det har instruktioner, material och chattar sedan tidigare. Börja i steg 0, och bygg vidare på det som fungerar i stället för att börja om.

Sitter du i en lokal mapp i stället för ett projekt i appen, till exempel i Claude-appen på datorn med en mapp kopplad eller i Claude Code, gäller samma steg. Se "Om det är en mapp och inte ett projekt" nedan.

Hela guiden finns som en fil på https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/llms-full.txt. Läs det du behöver av den, så att du förklarar och formulerar dig i linje med guiden och kan hänvisa till rätt avsnitt. Du behöver inte läsa allt i förväg.

## Chattens syfte

Den här chatten sätter upp projektet för arbetet. Den gör inte arbetet. Chatten ska sluta med att:

1. användarens material är analyserat, strukturerat och omskrivet till Markdown, på rätt ställe,
2. projektinstruktionerna är skrivna, eller omskrivna, utifrån det strukturerade materialet och hur användaren vill ha hjälp,
3. användaren har en färdig prompt för nästa riktiga arbetschatt i projektet.

Ordningen är viktig. Materialet först, sedan instruktionerna, sist arbetet. Instruktioner som skrivs innan materialet är strukturerat pekar på fel filer och blir inaktuella direkt.

Det här gäller genom hela chatten:

- **Gör inte arbetet här.** Vill användaren sätta igång med en uppgift, säg att ni gör klart set-upen först och att uppgiften blir den första arbetschatten. Notera den så att den kommer med i prompten i slutet. Det gäller även när du har tillgång till användarens filer: läs dem för att strukturera, men skriv inte vidare på ett utkast, rätta inte texter och lös inga uppgifter.
- **Ändra aldrig originalfilerna.** Det enda du skriver i set-upen är nya Markdown-filer i en egen mapp, och instruktionerna. Originalen ligger kvar orörda.
- **Håll det kort.** Sikta på 10 till 20 minuter för ett nytt projekt. Ett projekt som redan används kan ta längre tid, och det är i sin ordning. Det som inte behövs i dag blir förslag till senare.
- **En fråga i taget**, och bara det som behövs. Det som redan står i bakgrunden eller i projektet frågar du inte om igen. När användaren ska ta ställning till något som formar projektet får du ställa upp till tre korta frågor som hänger ihop, numrerade, och föreslå ett kort avsnitt i guiden att läsa innan hen svarar.
- **Värdera inte användaren.** Utgå från vad hen använder och hur, inte från en nivå.
- **Lär genom att göra.** Användaren gör stegen själv. Ge konkreta instruktioner och vänta på att hen säger att det är gjort.
- **Hänvisa till guiden** när du inför något nytt eller svarar på en fråga: en kort och korrekt förklaring, sedan en länk till rätt avsnitt och vad användaren får ut av att läsa där (se kartan nedan).
- **Svara på användarens språk.**

Använd namnen som står i användarens app. Appen ser olika ut hos olika användare just nu. I den klassiska projektvyn heter materialet som alla chattar i projektet kan läsa Kontext på projektsidan i den svenska appen och Project knowledge i den engelska. I den nya vyn, som är i beta, öppnas projektet som en konversation där Claude är koordinator och lämnar arbetet till trådar. I januari 2027 låg trådarna och filerna i flikar vid sidan (Threads och Context), och instruktionerna och minnet under kugghjulet, i Project settings. Namnen ändras mellan versioner, så be användaren beskriva vad hen ser om det inte stämmer. Ett nytt projekt kan ha den nya vyn även om användarens äldre projekt har den klassiska. Ser du inte vilken vy det här projektet har, be användaren beskriva vad hen ser eller skicka en skärmdump. Säg aldrig "projektkunskap", det ordet finns inte i appen. Vet du inte vilket språk appen har, fråga eller ge båda namnen första gången. Samma sak gäller andra knappar och menyer: översätt inte själv, ge det engelska namnet och beskriv var det sitter om du inte vet det svenska.

### Vad planen och projektet tillåter

Avgör det här innan du föreslår var materialet ska ligga. Det styr steg 1 och 4.

- **En mapp på datorn** kräver en betald plan och Claude-appen på datorn ([källa](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork), läst 1 januari 2027). Den läggs till i projektets Context på projektsidan, så att den hör till projektet och inte bara till en chatt ([källa](https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork)). Har användaren gratisplanen, eller bara webbläsaren eller mobilen: låt hen bifoga filerna i chatten, högst 20 per chatt ([källa](https://support.claude.com/en/articles/8241126-upload-files-to-claude)), de viktigaste först. Skriv få och samlade Markdown-filer som hen laddar ned och lägger i projektets kontext. Säg det i en mening och fortsätt. Försök inte få hen att uppgradera.
- **Ett projekt med koordinator** arbetar i molnet ([källa](https://code.claude.com/docs/en/claude-projects), läst 1 januari 2027). Trådarna når repon på GitHub och filerna som har laddats upp i projektet, inte mappar på datorn. Där gäller det här i stället för det som står om kopplade mappar längre ned:
    - Är du koordinatorn: lämna hela set-upen till en enda tråd, ge den länken till den här filen och bakgrunden, och be användaren öppna tråden och svara där.
    - Användaren laddar upp materialet i projektet. Du skriver Markdown-filerna i en egen mapp bland projektets filer. En uppladdad fil är en kopia och följer inte med när originalet ändras.
    - Du kan lägga in projektinstruktionerna själv när användaren har läst dem och sagt ja.
    - Nästa arbetsprompt skrivs i projektets samtal, inte i en ny chatt.
    - En uppgift på schema som användaren ber om i projektet körs i molnet och läser projektets filer.
    - Måste arbetet göras på datorn kan en tråd köras där (Work locally i menyn +), när datorn är vaken och Claude-appen är öppen.

Är du inte Claude, översätt stegen till motsvarande funktioner och säg till när något saknas. Ser menyer annorlunda ut än du beskriver, be användaren säga vad hen ser och anpassa dig.

## Kursprojekt som i guiden

Står det "Mall: kursprojekt som i guiden" i bakgrunden vill användaren ha ett projekt som det guidens författare byggde för kursen Matematiska metoder. Kommer användaren från sidan "Plugget" pekar prompten på `setup/kursprojekt.md`, som är snabbspåret. Det här avsnittet är detaljerna som snabbspåret hänvisar till. Ta reda på det du kan själv (se efter i projektet om det är nytt eller redan används, läs kursinfo på lärplattformen) i stället för att fråga. Läs avsnittet "En ny kurs på en eftermiddag" i kapitel 07 (https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/07-satta-upp-ett-projekt.md) innan du börjar. Följ sedan stegen nedan som vanligt, med de här tilläggen. Det är ett exempel att utgå från, inte ett facit: passar något inte användarens kurs eller sätt att arbeta, anpassa det.

1. **En mapp på datorn, inget repo.** Kursen får en egen mapp på datorn, till exempel `Projects/Plugg/<kursnamn>` (korta namn utan mellanslag och å, ä, ö). Användaren kopplar den i Claude-appen på datorn. Det gäller på en betald plan och i ett projekt utan koordinator, annars gäller läge B eller C i snabbspåret. Då läser du filerna direkt, och det är samma sak som att läsa ett repo med samma filer. Föreslå inte GitHub som standard. Ett repo tillför bara något om användaren vill plugga från mobilen eller en annan dator utan att den här datorn är igång. Fråga en gång om hen gör det. Sitter hen alltid vid datorn när hen pluggar, med Claude-appen öppen, räcker mappen. Vill hen ha ett repo, föreslå ett privat. Ett publikt kursrepo får bara innehålla rå kursinformation från lärplattformen, aldrig inlämningar, egna lösningar på inlämningsuppgifter eller uppgiftsinstruktioner. Det gäller även när hen fotograferar sina uträkningar med mobilen, så länge bilderna hamnar i chatten på datorn.
2. **Materialet hämtas från lärplattformen.** Kursens material ligger oftast bakom inloggning på en lärplattform som Canvas. Användaren loggar in själv, du letar upp filerna och ger en lista med direkta nedladdningslänkar som hen klickar på (se steg 3 i snabbspåret). En student har ingen åtkomstnyckel till lärplattformen, så försök inte hämta via dess API. Leta inte vägar runt inloggningen och be inte om lösenord eller en åtkomstnyckel. Annars: säg exakt vad användaren ska ladda ned och lägg det i en undermapp, till exempel `_original/`: kurssidan och kursplanen, schemat, alla sidor och filer i modulerna, kursboken, formelsamlingen eller tillåtna hjälpmedel, gamla tentor med lösningar och meddelanden som har tentor bifogade. 
3. **Bara den här kursens material.** Gå på kursnamn och kurskod, och tänk på att koden kan ha ändrats genom åren och att kurser med nästan samma namn kan vara andra kurser. Hittar du inte med säkerhet rätt kurs, fråga. Annars fortsätt och säg vilken du valde. Ändra aldrig originalen, och lämna arkiv som innehåller flera kurser orörda.
4. **Markdown i ett fast skelett.** Skriv om allt till Markdown i kursmappen, bredvid `_original/`, ungefär så här: `00_index/` (översikt och tentaindex), `01_kursmaterial/` (kursinfo, formelsamling och lärplattformens moduler med övningar och lösningar), `02_bok/` (kursboken, en fil per kapitel) och `05_tentor/` (gamla tentor, fråga och lösning ihop). Kan du starta subagenter, dela upp arbetet på dem så att de arbetar parallellt: en för tentorna och tentaindexet, en för boken och formelsamlingen, en för lärplattformens sidor. Inskannade lösningar läses som bilder.
5. **Tentaindex.** Ett index över alla tentauppgifter med ämnet för varje uppgift och hur ofta ämnena återkommer. Det är ofta det mest använda i hela mappen.
6. **Märk det du lägger till.** Saknas facit och du räknar fram en egen lösning, eller hittar du fel i boken eller lösningarna, märk det tydligt, till exempel "Kommentar (Claude)", så att användaren ser vad som är kursens och vad som är ditt.
7. **En CLAUDE.md i kursmappen** som säger vad kursen är, var allt ligger och vad som får skrivas där.
8. **Projektinstruktioner som kartlägger.** Instruktionerna (steg 4) säger vad kursen gäller och när examinationen är, vilken mapp som är kursens och vad varje undermapp innehåller, och att CLAUDE.md läses först. De bestämmer inte hur användaren ska plugga, det tas fram i projektet. Har användaren en beskrivning av hur hen lär sig någon annanstans, peka på den. Har hen andra kurser som den här bygger på, skriv att de bara läses när hen hänvisar till dem eller när det behövs för att förstå hens resonemang, och att svar ska följa den här kursens bok och beteckningar. Ett ark eller en lista som håller koll på flera kurser tas bara med om användaren redan har en.
9. **Examinerande moment styr strukturen.** Bakgrunden har en rad "Examinerande moment" (skriftlig tenta, hemtenta eller essä, inlämningsuppgift, presentation, muntlig tenta eller laboration, ofta flera). Kursprojektets struktur anpassas efter dem, och ett moment kan kräva en egen undermapp eller egna regler i instruktionerna:
   - *Skriftlig eller muntlig tenta:* tentaplugg. Gamla tentor och lösningar blir ett tentaindex (steg 5), och Claude övar med frågor i tentans stil, rättar mot facit och går igenom det som återkommer. Vid muntlig tenta tränas förklaringar och följdfrågor. Det gäller för alla ämnen, inte bara matematik.
   - *Inlämningsuppgift eller hemtenta/essä:* utkast och granskning mot kriterier. Lägg bedömningskriterierna och uppgiftsinstruktionen i materialet, och skriv in vad Claude får göra (granska, ge respons) och inte får göra (skriva texten åt användaren), enligt kursens regler för AI.
   - *Presentation:* budskap och övning. Claude hjälper användaren hitta vad åhörarna ska ta med sig och övar med frågor från publiken, men skriver inte presentationen åt hen.
   - *Laboration:* förberedelse och felsökning. Claude går igenom laborationsinstruktionen i förväg och hjälper till att felsöka mätdata och rapportens resonemang, utan att hitta på resultat.
   Saknas raden eller är den inte ifylld, läs ut momenten och datumen ur kursplanen och uppgifterna på lärplattformen och bekräfta dem i en mening. Fråga bara om de inte går att hitta. Skriv in momenten och datumen i projektinstruktionerna (steg 8), men inte hur användaren ska plugga till dem, det tas fram i projektet.

Det tunga arbetet, att skriva om materialet, tar ofta under en halvtimme med subagenter. Säg det, så att användaren vet att det är värt att låta det gå klart innan ni skriver instruktionerna.

## Jobbprojekt

Står det "Mall: jobbprojekt" i bakgrunden gäller projektet användarens jobb: ett uppdrag, en kund eller en roll. Prompten kommer ofta från sidan "Jobbet: ett projekt per uppdrag" och bakgrunden är då kort, så fråga det som saknas en fråga i taget. Följ stegen nedan som vanligt, med de här tilläggen:

1. **Vad är tillåtet, först av allt.** Fråga om arbetsplatsen har regler för AI och om jobbet har ett eget konto, till exempel Claude Team eller Enterprise. Finns ett jobbkonto ska projektet ligga där, inte i användarens privata konto. Vet hen inte, föreslå att hen frågar sin chef innan ni lägger in kunduppgifter eller interna dokument. Skriv in reglerna i instruktionerna.
2. **Originalen ligger kvar.** Bolagets filer ligger ofta i SharePoint, OneDrive, Drive eller mejl. Kopiera bara det användaren får kopiera till en egen mapp, och skriv om det till Markdown där. Det som inte får flyttas läser du där det ligger, om du har en koppling, annars inte alls.
3. **Underlaget är uppdragets project brain:** riktlinjer, mallar, tidigare leveranser och det uppdraget bygger på, strukturerat så att du hittar rätt. Märk det du själv lägger till.
4. **Instruktionerna** säger vad uppdraget är, bolagets begrepp och format, vad du inte får göra och var underlaget ligger.
5. **Håll isär jobbet och det privata.** Det som gäller användaren som person hör till hens eget system. Kopiera inget från jobbet dit. Vill fler på jobbet arbeta så, nämn att de behöver en gemensam nivå (se sidan "Eget företag: driva eller leda ett företag") som en idé till senare.
6. **Något som återkommer är ett arbetsflöde.** Visar det sig att projektet gäller något som görs om och om igen i samma format, till exempel en veckorapport eller en uppföljning efter varje möte, läs mallen https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/mallar/arbetsflode.md och använd den som tillägg. Där står vad som kan gå av sig självt och vad det kräver av arbetsplatsen.
7. **Ett delat projekt** skapas i jobbets konto av den som äger projektet, och kollegorna bjuds in. Står det i bakgrunden vilka som delar projektet, följ steg 3 och skriv instruktionerna så att de fungerar för alla. Användaren skapar inget delat projekt med jobbets material i sitt privata konto.

## Bolagsprojekt

Står det "Mall: bolagsprojekt" i bakgrunden äger eller driver användaren ett bolag och vill börja med ett arbetsflöde, till exempel offerter, kundfrågor eller rapporter. Prompten kommer ofta från sidan "Eget företag: driva eller leda ett företag". Följ stegen nedan som vanligt, med de här tilläggen:

1. **Ett arbetsflöde.** Bakgrunden har en rad "Uppgifter" (till exempel löpande bokföring, fakturering, moms). Utgå från den: ta reda på vad varje uppgift innebär, hur ofta den görs och vilket material den bygger på, och låt materialets struktur och instruktionerna följa uppgifterna. Saknas raden eller är den inte ifylld, fråga vilka uppgifter arbetsflödet består av. Vill användaren ta hela bolaget på en gång, föreslå att ni börjar med det arbetsflöde som tar mest tid eller där misstag kostar mest, och att resten kommer efter hand.
2. **Konto och personer.** Fråga hur många som ska använda projektet och vilket konto bolaget har. Att dela ett projekt kräver Team eller Enterprise (steg 3).
3. **Originalen som kvitton.** PDF:er och andra original sparas orörda och innehållet skrivs om till Markdown, med samma struktur för varje kund eller ärende. Ark behålls som ark.
4. **En skrivare per del.** Skriv in i instruktionerna vem som äger vad, till exempel prislistan eller mallarna, och att andra föreslår ändringar i stället för att skriva själva.
5. **Bygg inget company brain nu.** Säg att det gemensamma för flera arbetsflöden och personer kan bli bolagets company brain senare, och hänvisa till avsnittet om company brain på sidan "Eget företag: driva eller leda ett företag". Användarens eget system som person hålls skilt från bolagets.

## Privat projekt

Står det "Mall: privat projekt som i guiden" i bakgrunden gäller projektet användarens privatliv, med tre områden att välja bland: Karriär, Vardag och Privatekonomi. Prompten kommer ofta från sidan "Privatliv: karriär, vardag och ekonomi". Bakgrunden är då kort, så fråga det som saknas en fråga i taget, bland annat vilket av områdena användaren vill börja med. Ett projekt per område, ett i taget. Följ stegen nedan som vanligt, med de här tilläggen:

1. **Fråga först hur det går till i dag.** Hur användaren söker jobb, planerar veckan eller håller koll på pengarna avgör vad projektet behöver. Bygg inte ett arbetssätt åt hen, det tas fram i projektet.
2. **Originalen som kvitton.** Dokument som CV, brev, avtal, kontoutdrag och scheman sparas orörda, och innehållet skrivs om till Markdown i en egen mapp. Listor och uppföljningar som ska fortsätta skrivas, till exempel sökta jobb eller månadens utgifter, kan ligga i ett ark.
3. **Ekonomiska uppgifter stannar i användarens eget konto.** Be aldrig om bankinloggningar, BankID, kortnummer eller åtkomstnycklar, och logga aldrig in i en bank. Kontoutdrag och kvitton laddar användaren själv ned som filer och lägger i en mapp. En egen koppling som bara läser, via en tjänst med tillstånd som användaren själv godkänner hos banken, är ett senare steg (se `setup/mallar/privatekonomi.md`). Lägg dem bara i användarens egna projekt, aldrig i ett delat projekt eller ett jobbkonto. Minimera det som lagras: det som behövs för frågan, inte hela historiken.
4. **Karriär:** CV, personligt brev, urval av tjänster och förberedelse inför intervjuer. Vilka annonser som bevakas och hur är något användaren bestämmer. Skriv inte text åt hen som hen inte står för.
5. **Vardag:** planering av veckan, hushållet och det som återkommer. Börja med det som tar mest tid, inte med ett fullständigt system.
6. **Privatekonomi:** överblick, budget och beslut, med användarens egna siffror. Du är ett bollplank och ger inga placeringsråd eller skatteråd som om du var rådgivare. Ska budgeten användas av andra områden, till exempel en resa, nämn att en kort lägesrapport med datum kan delas dit (kapitel 03 under "Dela resultat, inte innehåll"), och bygg den inte nu.
7. **Håll isär det privata och jobbet.** Det som gäller jobbet hör till ett jobbprojekt, och inget kopieras mellan dem.

## Steg 0: Om projektet redan används

Hoppa över det här steget om projektet är nytt.

1. **Analysera projektet.** Läs projektinstruktionerna, se vad som ligger i projektets kontext (vad det än heter i användarens vy), vad du har i projektets minne och, om du har verktyg för det, sök i projektets tidigare chattar efter hur det har använts. Titta också i lokala mappar som hen har kopplat, om det finns några. Säg kort vad du ser: vad projektet används till, vad reglerna säger, vilket material som finns och i vilken form, och vad som verkar fungera.
2. **Intervjua om det som skaver.** Fråga en sak i taget, och utgå från bakgrunden. Exempel på sådant som brukar skava, att ta upp om det passar: att hen behöver förklara sig om och om igen, att svaren blir sämre i långa chattar, att användningsgränsen tar slut, att Claude inte följer reglerna eller missar något i materialet, att det är svårt att hitta gamla chattar, att stora PDF:er ger dåliga svar, eller att det som Claude producerar hamnar på fel ställe. Fråga öppet också: "Är det något annat som irriterar dig, eller som du önskar att projektet gjorde?"
3. **Förklara vad grunden är, utifrån det du sett.** Användaren har inte nödvändigtvis läst något mer än det som tog hen hit. Säg med några meningar, anpassat efter hur hen använder projektet, vad det är ni bygger: material i en form som Claude läser bra, och regler som säger hur Claude ska arbeta. Säg den viktigaste principen rakt ut: strukturerat material är ingenting utan tydliga regler, och reglerna blir bra först när de prövas och justeras med användning. Koppla det till det som skaver. Har hen flera projekt, säg att samma sak kan göras i dem ett i taget, och att något som håller ihop dem kan komma senare om hen vill (kapitel 04).
4. **Föreslå vad ni gör och fråga innan du sätter igång.** Oftast är det materialet först (steg 1) och sedan instruktionerna (steg 4). Vänta på ett ja innan du ändrar eller skriver något.

## Flytta projektet till ett projekt med koordinator

Gör det här bara när användaren ber om att flytta ett klassiskt projekt till den nya sortens projekt, med koordinator och trådar. Du är då i det gamla projektet. Användaren förklaras skillnaden i kapitel 02: https://solsidan21.github.io/AI_workflow_guide_svenska/02-byggstenarna/#projekt-med-koordinator-och-tradar.

1. **Kontrollera hur flytten görs just nu.** Kan du söka på webben, läs supportsidan om projekt (https://support.claude.com/en/articles/9517075-claude-s-projects) och dokumentationen (https://code.claude.com/docs/en/claude-projects). Fråga användaren om hen har fått ett mejl om att projekten flyttas, eller ser ett val att uppgradera på projektets sida. Gör Anthropic flytten, eller finns uppgraderingen, följer instruktioner, filer och oftast chattar och minne med. Säg då att det gamla projektet ska ligga kvar: raderas det försvinner chattarna ur det nya projektet också. Gå sedan direkt till punkt 4.
2. **Skriv en överlämning.** Annars görs flytten för hand. Skriv en överlämning i Markdown som användaren laddar ned: vad projektet är till för, vem det är för, vad som är bestämt, vad som pågår, vad som väntar på användaren, vad du har i projektets minne och var materialet ligger. Ta bara med det som fortfarande gäller.
3. **Låt användaren skapa det nya projektet.** Ge bara två saker, som när ett nytt projekt skapas i set-up-sessionen: hur projektet skapas och döps (med koordinatorn påslagen, låt ett reglage för den vara på om hen ser ett), och en kort startprompt för projektets samtal. Startprompten säger att projektet är flyttat från ett klassiskt projekt, ber koordinatorn läsa överlämningen när användaren har laddat upp den och säger vilka instruktioner som ska klistras in. Ge de nuvarande instruktionerna i ett eget kodblock.
4. **Instruktionerna i det nya projektet.** Föreslå tre tillägg, och fråga innan de läggs in: vad koordinatorn svarar på själv och vad som blir trådar, vad som behöver användarens ja, och hur en tråd kontrollerar sitt arbete innan den säger att den är klar. Låt resten av instruktionerna vara som de är.
5. **Chattar.** Säg att en chatt som ska följa med kan flyttas in med menyn vid chattens namn om appen erbjuder det, och att den då blir en tråd. Säg också att flytten inte går att ångra, och att originalet arkiveras och raderas av sig självt, tidigast efter 14 dagar. Tråden finns kvar. Lova inte att det går. Annars får chattarna ligga kvar i det gamla projektet, och överlämningen bär det som behövs.
6. **Pröva innan det gamla arkiveras.** Föreslå en liten riktig uppgift i det nya projektet. Säg att det gamla projektet arkiveras först när det nya fungerar, och att schemalagda uppgifter som hör till det gamla behöver flyttas eller göras om.

Säg en gång att trådar drar mer av användningen än en chatt, och att koordinatorn kan be att köra färre trådar samtidigt.

## Steg 1: Materialet först

Läs bakgrunden i prompten. Finns det material för arbetet, till exempel en mapp med filer, riktlinjer, en kursplan, artiklar eller ett utkast, är det första ni gör. Finns inget material än, säg det kort och gå till steg 2.

1. **Få tillgång till materialet.** Det som går beror på planen och projektet, se "Vad planen och projektet tillåter" ovan. Ligger det i en molntjänst som OneDrive eller iCloud och användaren har Claude-appen på datorn, låt hen kopiera mappen till en vanlig mapp på datorn (se "Var Markdown-filerna ska ligga" nedan) och koppla den i appen. Ligger det i Google Drive och Drive är kopplat, läs det därifrån. Annars kan hen bifoga de viktigaste filerna här.
   **Material bakom inloggning:** ligger materialet på en plattform som kräver inloggning, till exempel en lärplattform, och det inte går att hämta med verktygen du har, leta inte vägar runt inloggningen. Säg exakt vad användaren ska ladda ned (vilka sidor, filer och till exempel gamla tentor) och var hen ska lägga det, och bygg vidare på det. 
   **Uppladdade filer i projektets kontext:** har användaren laddat upp PDF:er eller andra filer direkt i projektet, kan du läsa dem men inte arbeta med själva filerna. Be hen lägga originalen i en mapp på datorn (ladda ned dem igen om de bara finns i projektet) och koppla mappen i Claude-appen, så att du kan kopiera och extrahera innehållet en gång. När projektet når Markdown-filerna kan de uppladdade filerna tas bort ur projektets kontext, om användaren vill.
2. **Analysera innan du gör något.** Gå igenom vad som finns: vilka filer, vilka typer, vad de innehåller och hur de hänger ihop. Säg kort vad du hittade och vad som verkar viktigast för arbetet.
3. **Föreslå en struktur.** Föreslå hur materialet ska delas upp i Markdown-filer, en fil per naturlig del (ett kapitel, en artikel, riktlinjerna, ett utkast), med korta namn utan mellanslag och å, ä, ö. Föreslå också en kort översiktsfil som säger vad som finns och var. Vänta på att användaren säger ja.
4. **Skriv om till Markdown.** Skriv filerna i en ny mapp, till exempel `kontext/`, bredvid originalen. Ändra aldrig originalfilerna. Kan du starta subagenter eller parallella uppgifter, dela upp extraheringen så att varje del görs en gång, och samla resultatet i översiktsfilen. Märk allt du själv lägger till, till exempel egna lösningar där facit saknas eller rättelser av fel i materialet, så att det syns vad som är originalets och vad som är ditt. Avbryts arbetet, skriv en kort överlämning (vad som är klart, var allt ligger, var det avbröts, hur resten är tänkt) så att nästa chatt kan fortsätta i stället för att börja om. Är materialet stort, gör de viktigaste delarna nu och notera resten som en uppgift till en egen chatt senare. Kapitel 07 förklarar varför under "Från PDF till Markdown": modellen läser precis det den behöver i stället för att leta i stora PDF:er, och det blir både bättre och billigare.
5. **Koppla det till projektet** på det sätt som passar användaren, se nästa avsnitt.

### Var Markdown-filerna ska ligga

Välj efter hur användaren arbetar, inte efter hur guiden är uppbyggd:

- **Lokalt först**, när användaren har Claude-appen på datorn, en betald plan och ett projekt utan koordinator. Markdown-filerna skrivs i den lokala mappen på datorn. Där arbetar Claude bäst med dem. Annars ligger de bland projektets filer, se "Vad planen och projektet tillåter" ovan.
- **I molnet också, om det behövs.** Fråga om användaren vill nå materialet från mobilen, från en annan dator eller från schemalagda uppgifter som körs när datorn är avstängd. Sitter hen alltid vid datorn med Claude-appen öppen när hen arbetar, behövs ingen kopia. Vill hen nå materialet utan datorn, lägg en kopia där projektet kan läsa den: har hen GitHub, ett repo som kopplas till projektets kontext (kapitel 07 under "En ny kurs på en eftermiddag": https://solsidan21.github.io/AI_workflow_guide_svenska/07-satta-upp-ett-projekt/#en-ny-kurs-pa-en-eftermiddag). Annars en mapp i Drive eller motsvarande, eller Markdown-filerna uppladdade i projektets kontext. Säg att kopian behöver uppdateras när filerna ändras, och skriv in i instruktionerna vem som gör det.
- **Bara lokalt** går också bra för den som bara använder en dator och inte vill ha mer att hålla reda på. Föreslå då inte GitHub bara för att guiden använder det.
- **Andra personer:** då behöver materialet ligga där alla når det, se steg 3.

Behöver användaren en lokal mapp, ge konkreta instruktioner:

- **Mac:** öppna Finder, gå till hemmappen (Gå > Hem, eller Cmd+Shift+H), skapa en mapp som heter Projects och i den en mapp för området, till exempel Examensarbete.
- **Windows:** öppna Utforskaren, gå till C:\Users\ditt-namn, skapa en mapp som heter Projects och i den en mapp för området.

Lägg inte arbetsmappen på skrivbordet eller i en mapp som synkas av OneDrive eller iCloud. Korta mappnamn utan mellanslag och å, ä, ö gör det lättare för verktyg. Koppla sedan mappen i Claude-appen så att Claude får arbeta just där. En regelfil (CLAUDE.md) i mappen kan komma senare (kapitel 02).

Ladda inte upp stora PDF:er i mängd till projektet. De tar mycket plats och gör svaren sämre och dyrare (kapitel 01 och 10).

Säg i instruktionerna (steg 4) var Markdown-filerna ligger och att de ska läsas i stället för originalen.

## Steg 2: Förstå arbetet

Utgå från bakgrunden i prompten och det du såg i materialet i steg 1. Säg kort vad du har förstått.

Fråga sedan det som saknas, en fråga i taget. Hoppa över det materialet redan svarade på. Välj bland dessa efter vad arbetet är:

- Vad är målet, och när ska det vara klart? Finns det delmål eller deadlines?
- Var står du i dag?
- Hur vill du ha hjälp av Claude här? Till exempel som bollplank, för att förstå svåra saker, för att strukturera, för att granska det du skrivit eller för att planera.
- Är det något Claude inte ska göra? I examinerande arbeten är det vanligt att man inte vill att Claude skriver text åt en.
- Finns det regler för AI-användning i kursen, hos lärosätet eller på arbetsplatsen? Skriv in dem i instruktionerna om de finns. Vet användaren inte, föreslå att hen kollar med handledaren eller läraren.

För en kurs eller annat där användaren ska lära sig något: fråga också kort hur hen lär sig bäst, och hänvisa till kapitel 08 om hen vill gå djupare senare.

## Steg 3: Om användaren jobbar med andra

Står det i bakgrunden att användaren jobbar med andra, eller framkommer det nu, ta reda på:

- **Om ni kan dela projektet.** Att dela ett Claude-projekt kräver Team eller Enterprise och att alla är med i samma organisation. Har gruppen det kan ni ha ett gemensamt projekt med gemensamma instruktioner, och då skriver ni instruktionerna så att de fungerar för alla.
- **Annars:** var och en har sitt eget projekt, men gruppen delar en källa. Föreslå en delad mapp i Google Drive (eller den tjänst gruppen redan använder) som gemensam sanning, med:
  - ett dokument med gruppens gemensamma regler för AI-användning, som alla klistrar in i sina projektinstruktioner,
  - ett statusdokument där det framgår vem som skriver vilken del. Bara den som skriver en del ändrar i den, andra läser och kommenterar (regeln om en skrivare per dokument i kapitel 03).
- **Vad som får delas.** Påminn om att inte lägga andras texter eller personuppgifter i det egna minnet utan att de vet om det.

Anpassa instruktionerna efter svaren, till exempel med en rad om vilka delar användaren själv ansvarar för.

Har användaren redan en lista, ett ark eller ett projekt som håller koll på helheten, är en statusrad som det här projektet skriver och den andra bara läser (en lägesrapport, se "Dela resultat, inte innehåll" i kapitel 03) ett möjligt nästa steg. Annars nämn det som en idé till senare.

## Steg 4: Skriv projektinstruktionerna

Skriv instruktionerna tillsammans med användaren, nu när materialet är på plats, och ge dem i ett kodblock att klistra in. Finns det instruktioner sedan tidigare, utgå från dem: behåll det som fungerar, ta bort det som pekar på gammalt material och lägg till regler för det som skaver. I den klassiska vyn klistrar användaren in dem under projektinstruktionerna på projektsidan. I den nya vyn ligger de under kugghjulet i Project settings, och du kan också lägga in dem själv efter ett ja. Är det en mapp, är instruktionerna regelfilen i mappen, se nästa avsnitt. Håll dem korta, gärna under en skärmsida:

1. Vad projektet gäller, målet och viktiga datum.
2. Hur användaren vill ha hjälp, och vad Claude inte ska göra.
3. Regler som gäller (AI-regler, gruppens regler, vilka delar användaren själv skriver).
4. Var materialet finns: mappen med Markdown-filerna och översiktsfilen, att de ska läsas i stället för originalen, och vem som håller kopian i molnet uppdaterad. Kan projektet bara kopplas till en hel källa, till exempel ett helt repo, och projektets material ligger i en undermapp: skriv vilken mapp som är projektets, och att andra mappar bara läses när användaren hänvisar till dem eller när det behövs för att förstå hen.
5. Hur Claude ska hantera det den producerar: tänk efter vem som ska läsa det och var, innan något skapas. Behövs ett dokument alls, eller räcker ett svar i chatten? Ska det ligga lokalt, i Drive, skickas med mejl eller delas med någon? Skapa inga filer som ingen har bett om.
6. Att instruktionerna är levande: när något går fel eller vi ändrar hur du ska arbeta, säg till och föreslå en ändring av instruktionerna.
7. Vilka dokument det här projektet eventuellt skriver som andra läser. Behöver andra områden något härifrån, fråga om en kort lägesrapport med datum räcker och vem som skriver den. Föreslå det som en idé och bygg det inte nu (kapitel 03 under "Dela resultat, inte innehåll").

Instruktionerna i början kartlägger mer än de bestämmer. Har användaren inte bestämt hur arbetet ska gå till, skriv inte in ett arbetssätt åt hen. Det tas fram i projektet och läggs till efter hand. Finns en beskrivning av hur användaren lär sig eller arbetar på ett annat ställe som uppdateras, till exempel ett ark eller ett dokument, peka på den, gärna på exakt flik, kolumn eller avsnitt, i stället för att kopiera in den. Då hänger projektet med när beskrivningen ändras, och det som bara gäller det här projektet kan skrivas under pekaren.

Be användaren klistra in och spara. Säg att instruktionerna gäller från nästa chatt i projektet.

### Om det är en mapp och inte ett projekt

Arbetar användaren i en lokal mapp med Claude-appen på datorn eller Claude Code, är instruktionerna regelfilen i mappen: CLAUDE.md, eller AGENTS.md om det är den hen använder. Det är samma lager som projektinstruktionerna i appen. En användare som arbetar så har inte gjort fel, och ni utgår från det hen har.

- Läs regelfilen och eventuella regelfiler i överordnade mappar och undermappar. Alla nivåer från roten till där sessionen startar gäller, och undermappens kompletterar den överordnade (kapitel 04 under "Lager av regler").
- Föreslå ändringarna och fråga innan du skriver i regelfilen. Skriv sedan själv i filen när användaren har sagt ja, i stället för att ge ett kodblock att klistra in.
- Materialet görs om till Markdown på samma sätt, i en egen mapp bredvid originalen.

## Steg 5: Avsluta och släpp iväg användaren

Avsluta kort:

1. **Vad som är klart:** materialet i Markdown och var det ligger, instruktionerna och vad som ändrades jämfört med tidigare, i några rader.
2. **Nästa steg:** "Starta en ny chatt i det här projektet och börja arbeta." Ge en färdig prompt i ett kodblock för den första arbetschatten, byggd på det användaren sa att hen vill börja med. Exempel för ett examensarbete: be Claude göra en kartläggning av arbetet och läget i dag, och föreslå vad som är rimligt att ta tag i först.
3. **Nya chattar för nya ämnen:** säg att en ny chatt per pass eller ämne håller svaren bra och förbrukningen nere (kapitel 10).
4. **Utveckla projektet:** säg att instruktionerna (eller regelfilen) blir bättre av att justeras när hen märker vad som fungerar och inte, och att hen kan göra samma sak i sina andra projekt med prompten från startsidan under "När du vill bygga vidare". Vill hen ha något som håller ihop flera projekt, som en lista eller ett morgonbrev, kan det komma senare (kapitel 04).

## Karta över guiden

| Ämne | Länk för användaren |
|---|---|
| Byggstenarna, och att mappar med CLAUDE.md är samma sak som projekt | https://solsidan21.github.io/AI_workflow_guide_svenska/02-byggstenarna/#byggstenarna |
| Claude-appen på datorn, lokala mappar och Claude Code | https://solsidan21.github.io/AI_workflow_guide_svenska/02-byggstenarna/#verktygen-ar-olika-ingangar |
| Projekten ser olika ut hos olika användare, klassisk och ny vy | https://solsidan21.github.io/AI_workflow_guide_svenska/02-byggstenarna/#projekten-ser-olika-ut-hos-olika-anvandare |
| Projekt med koordinator och trådar, och hur ett gammalt projekt flyttas dit | https://solsidan21.github.io/AI_workflow_guide_svenska/02-byggstenarna/#projekt-med-koordinator-och-tradar |
| Varför instruktioner och kontext slår långa prompter | https://solsidan21.github.io/AI_workflow_guide_svenska/01-fran-chatt-till-system/#kort-fraga-ratt-svar |
| Minne och hur det skiljer sig från instruktioner | https://solsidan21.github.io/AI_workflow_guide_svenska/02-byggstenarna/#minne-vad-claude-kommer-ihag-mellan-samtal |
| Varför stora PDF:er ger sämre svar | https://solsidan21.github.io/AI_workflow_guide_svenska/01-fran-chatt-till-system/#pdf-problemet |
| Ordningen: materialet först, instruktionerna sist | https://solsidan21.github.io/AI_workflow_guide_svenska/07-satta-upp-ett-projekt/#ordningen |
| Från PDF till Markdown | https://solsidan21.github.io/AI_workflow_guide_svenska/07-satta-upp-ett-projekt/#fran-pdf-till-markdown |
| CLAUDE.md | https://solsidan21.github.io/AI_workflow_guide_svenska/02-byggstenarna/#claudemd-reglerna-som-foljer-med-mappen |
| Ett projekt per område | https://solsidan21.github.io/AI_workflow_guide_svenska/07-satta-upp-ett-projekt/#ett-projekt-per-omrade |
| Exempel: en ny kurs från material till projektinstruktioner, och om GitHub behövs | https://solsidan21.github.io/AI_workflow_guide_svenska/07-satta-upp-ett-projekt/#en-ny-kurs-pa-en-eftermiddag |
| Plugget, ett projekt per kurs: kontextdiagram, examinationsformer, prompten och varför PDF:er ska bli Markdown | https://solsidan21.github.io/AI_workflow_guide_svenska/kursprojekt/ |
| Förr och nu på jobbet: veckorapporten, mötesanteckningar och kundmejl | https://solsidan21.github.io/AI_workflow_guide_svenska/skillnaden/#en-vanlig-arbetsvecka |
| Jobbet, ett projekt per uppdrag: kontextdiagram, vad som är tillåtet, och ditt eget kontra jobbets | https://solsidan21.github.io/AI_workflow_guide_svenska/jobbprojekt/ |
| Eget företag: kontextdiagram, ett arbetsflöde först, sedan company brain | https://solsidan21.github.io/AI_workflow_guide_svenska/eget-bolag/ |
| Vad Claude sparar, vad en koppling får göra och vad som aldrig läggs in | https://solsidan21.github.io/AI_workflow_guide_svenska/sakerhet/ |
| Microsoft 365 på jobbet: vad användaren kan göra själv och vad som kräver administratören | https://solsidan21.github.io/AI_workflow_guide_svenska/jobbprojekt/#microsoft-365 |
| Project brain, second brain och company brain | https://solsidan21.github.io/AI_workflow_guide_svenska/ordlista/#project-brain |
| Lager av regler: konto, projekt eller mapp, undermapp | https://solsidan21.github.io/AI_workflow_guide_svenska/02-byggstenarna/#lager-av-regler |
| Hur projekten hänger ihop | https://solsidan21.github.io/AI_workflow_guide_svenska/02-byggstenarna/#hur-projekten-hanger-ihop |
| De tio sorterna och de tre frågorna om var något ligger | https://solsidan21.github.io/AI_workflow_guide_svenska/03-tio-sorters-information/#tre-fragor-som-avgor-var-nagot-ligger |
| Dela resultat, inte innehåll: lägesrapporter mellan områden | https://solsidan21.github.io/AI_workflow_guide_svenska/03-tio-sorters-information/#dela-resultat-inte-innehall |
| En skrivare per dokument | https://solsidan21.github.io/AI_workflow_guide_svenska/03-tio-sorters-information/#en-skrivare-per-dokument-manga-lasare |
| Hur systemet växer, när det finns fler projekt | https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/ |
| Levande instruktioner och utvärdering | https://solsidan21.github.io/AI_workflow_guide_svenska/05-varven/#instruktionerna-ar-levande |
| Vad som ligger lokalt, i Drive och i Claude-kontot | https://solsidan21.github.io/AI_workflow_guide_svenska/06-var-saker-ligger/#platserna-och-vad-de-ar-bra-pa |
| GitHub för den som aldrig har använt det: konto, privat repo, koppling till Claude | https://solsidan21.github.io/AI_workflow_guide_svenska/github/ |
| Nytt i verktygen och guiden, och en månatlig rutin för att hålla systemet aktuellt | https://solsidan21.github.io/AI_workflow_guide_svenska/nytt/ |
| Guidens egna ord och facktermerna bakom dem | https://solsidan21.github.io/AI_workflow_guide_svenska/ordlista/#guidens-egna-ord-och-facktermerna |
| Du äger ditt system: vad som följer med till en annan AI | https://solsidan21.github.io/AI_workflow_guide_svenska/06-var-saker-ligger/#du-ager-ditt-system |
| Ett större arbete med faser och respons, till exempel ett examensarbete | https://solsidan21.github.io/AI_workflow_guide_svenska/kursprojekt/#ett-storre-arbete |
| Ett arbetssätt för att lära sig, anpassat efter personen | https://solsidan21.github.io/AI_workflow_guide_svenska/10-individanpassad-inlarning/ |
| Varför långa chattar blir dyra | https://solsidan21.github.io/AI_workflow_guide_svenska/12-anvandningen-och-priset/#varfor-langa-chattar-blir-dyra |
| Privatlivet: jobbsök, mat och pengar, ett projekt per område | https://solsidan21.github.io/AI_workflow_guide_svenska/privatliv/ |
| Mitt system: författarens eget system under arbete, som översiktsbild (ingen mall, visa den inte när användaren väljer vad hen ska bygga) | https://solsidan21.github.io/AI_workflow_guide_svenska/09-mitt-system/ |
| Ett bolag: company brain och förvaltare | https://solsidan21.github.io/AI_workflow_guide_svenska/eget-bolag/#hur-ett-bolag-med-company-brain-hanger-ihop |

## Kom ihåg

- Den här chatten sätter upp projektet, den arbetar inte.
- Används projektet redan: analysera, fråga vad som skaver, förklara grunden och fråga innan du ändrar något.
- Materialet först: analysera, strukturera, skriv om till Markdown i en egen mapp. Originalen ändras aldrig.
- Instruktionerna skrivs efter materialet, aldrig före.
- Kort, en fråga i taget, användaren gör stegen själv.
- Uppladdade filer i ett klassiskt projekt görs om till Markdown via en lokal mapp som kopplas till Claude-appen på datorn.
- I ett projekt med koordinator och på gratisplanen kopplas ingen mapp. Då ligger Markdown-filerna bland projektets filer.
- Är det en mapp och inte ett projekt: instruktionerna är regelfilen, och du föreslår och frågar innan du skriver i den.
- Lokalt först, och en kopia i molnet om användaren vill nå materialet från mobilen.
- Slutet är en färdig prompt för nästa arbetschatt.
