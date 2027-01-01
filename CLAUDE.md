# CLAUDE.md: Projektstilregler

## Git och PR:er

Från och med 2026-12-09 går alla ändringar via PR. Ingen pushar direkt till main, och main är skyddad så att det inte går.

- Arbeta på en egen gren. Öppna en PR mot main och slå på auto-merge direkt: `gh api repos/Solsidan21/AI_workflow_guide_svenska/pulls/<nr>/ccr/auto_merge -X PUT -f merge_method=squash`. PR:en mergas av sig själv när kontrollen `check` är grön. Arvid granskar inte PR:er.
- Kör `python3 scripts/kontroll.py` innan du pushar (kräver `pip install mkdocs-material` och Playwright för Node, `--snabb` hoppar över webbläsarprovet). Det är samma kontroll som körs på PR:en: `mkdocs build --strict` med döda länkar och ankare som fel, att genererade filer (llms.txt, llms-full.txt, diagrammen) är aktuella, att länkar till repots råfiler pekar på filer som finns, inga tankstreck, att varje sida har ett granskningsdatum, att startsidans prompter är samma som på de andra sidorna, ett webbläsarprov på dator och mobil som fångar sidor som scrollar i sidled och text som sticker ut ur rutor, även i diagrammen, och att inga skyddade ord står i filerna eller i grenens commit-meddelanden. Listan över skyddade ord är privat: den läses från `../second-brain/rules/protected-words.md` lokalt och från hemligheten `SKYDDADE_ORD` på GitHub, och kontrollen visar fil och rad men aldrig ordet. En pushad gren är publik direkt, så kör kontrollen innan du pushar.
- Röd kontroll: tråden som äger PR:en lagar och pushar igen. Går det inte, förklarar den för Arvid. Kontrollen stängs aldrig av och inget hoppas över för att bli grön.
- Många trådar arbetar mot main samtidigt. Har main gått vidare: hämta main och merga in den i grenen. Konflikter i genererade filer (llms*.txt, diagram/) löses genom att köra generatorerna igen, inte genom att välja en sida.
- Grenen raderas när PR:en mergats. Fortsätter arbetet, börja en ny gren från main.
- Actions: repot är publikt, så körningarna kostar inget, men kontrollen körs bara på PR:er och en ny push avbryter den äldre körningen. Deployen (ci.yml) körs vid varje merge till main.

## Vad som är publikt

Guiden visar vad som går att bygga och varför. Den visar inte hur Arvids egna projekt är inställda.

- Arvids set-up beskrivs bara som överblick: vilka delar som finns och varför. Inga interna projektnamn, flikar, scheman eller projektspecifika regler.
- Projektspecifika regler, skills och detaljerade arbetssätt från Arvids egna projekt läggs inte in i guiden, inte heller i mallarna. Mallarna är generella.
- Korta exempel i första person går bra när de visar att något fungerar, inte hur det är inställt.

## Standardpaketet

- `setup/standardpaket.md` är ett eget spår vid sidan av set-up-sessionen: en färdig uppsättning för den som bara vill ha ett personligt system på plats. Ett privat GitHub-repo, `personal-ai-system`, som rymmer second brain och varje projekts instruktioner i `projects/`, projekten AI-System (coachen, som också är ingången och sätter upp resten) och Second Brain Admin, och sedan arbetsprojekten. Mallen är repot Solsidan21/personal-ai-system-template, och skelettet i `standardpaket.md` hålls i takt med den. GitHub är obligatoriskt i spåret.
- Mallen är privat och delas med den som har fått tillgång, eftersom det är den som är betald. Mallens regler, skills och projektinstruktioner skrivs aldrig in i guiden, inte heller som sammanfattning: guidens `standardpaket.md` har bara det publika: vad paketet är, reglerna för chatten och Del 1 (konto, åtkomst, repo från mallen, startprompten). Del 2 och framåt och coachen står i mallens `setup/`. `setup/coach.md` här är bara en hänvisning för repon som skapades innan coachen flyttade. Användaren skapar sitt repo från mallen, och utan åtkomst hänvisas till den vanliga set-up-sessionen.
- Spåret är åsiktsstyrt: ett sätt, alternativ bara där valet spelar roll. Reglerna för set-up-sessionen (minsta som löser problemet, GitHub inte standard, second brain bara på begäran) gäller inte här, och spåret ändrar inte dem.
- Spåret har ingen sida på sajten än. Det nås med prompten i `standardpaket.md`.
- Spåret gäller personliga system. Bolagsmallar läggs inte här.

## Skrivregler

### Tankstreck (em dash)
- Tankstreck (—) ska INTE användas mitt i meningar i löpande text. Skriv om till punkt, komma, kolon eller omformulering istället.
- Det gäller också rubriker: `# Kapitel 01: Titel`.

### Granskningsdatum
- Varje sida i docs/ har `granskad: ÅÅÅÅ-MM-DD` i front matter. Datumet visas på sidan och följer med i llms-full.txt.
- Ändra datumet bara när hela sidan är genomläst och det som kan bli inaktuellt (rutorna "Läget", priser, modellnamn, länkar till källor) är kontrollerat mot källan. En liten rättning ändrar inte datumet.
- Kontrollen varnar när en sida inte har granskats på 90 dagar.

## Två läsare

- Sajten (docs/ byggd med MkDocs) är för människor. Den ska gå att slå upp i, inte läsas från pärm till pärm: kort version överst i varje kapitel, en fråga per avsnitt, begrepp i hopfällbara rutor.
- Repot är för läsarens egen AI. Prompterna i rutorna "Gör det med din Claude" pekar därför på råfilerna på raw.githubusercontent.com, inte på sajten.
- Efter varje ändring i docs/ eller begrepp/: kör `python3 scripts/build_llms.py` och commita llms.txt och llms-full.txt.

## Begrepp

- Helheten heter **personligt AI-system**, i löpande text kort "system" eller "ditt system". Inte upplägg, setup eller Claude-setup. "Set-up" betyder bara själva uppsättningen: set-up-session, set-upen av ett projekt. Hur någon lär sig eller arbetar i ett projekt är ett arbetssätt.
- Etablerade facktermer före egna ord. Guidens egna ord (project brain, second brain, förvaltare, lägesrapport, varv) förklaras i ordlistans tabell "Guidens egna ord och facktermerna". Ett nytt eget ord läggs till där i samma PR.
- "Lager" betyder lager av regler (konto, projekt eller överordnad mapp, undermapp). Ett områdes delade resultat heter lägesrapport: området man arbetar på skriver den, områden som arbetar utifrån den läser. Principen heter en skrivare per dokument.
- Claude-appen (webb, dator, mobil), Claude-appen på datorn när det lokala spelar roll. Cowork nämns bara historiskt.
- Sidan Nytt (`docs/nytt.md`) har det i verktygen som påverkar hur läsaren bygger eller använder sitt system, med datum, källa och vad det betyder för läsaren, och nya sidor och avsnitt i guiden. Högst cirka sju rader per månad. Månadsgenomgången fyller på den. Det som är äldre än ett halvår tas bort.
- Priser, gränser och modellnamn ligger i en daterad ruta "Läget <månad år>" med källa.

## Startsidan

- En fråga styr sidan: "Vad använder du AI mest till?" Svaret (Plugget, Jobbet, Eget företag eller Privatlivet) byter exemplet, projektets tre delar, stegen och prompten på hela sidan. Läsaren ska förstå skillnaden mot en lös chatt på första skärmen och ha rätt prompt efter två tryck.
- Valet står i adressen, så att det går att länka till: `?for=plugget`, `?for=jobbet`, `?for=foretag`, `?for=privat`.
- Ordningen är: skillnaden, vad ett projekt är, så gör du, och först sedan kartan över hela systemet. Kartan börjar i ett enda projekt och slutar i målbilden. Nya steg i kartan eller nya avsnitt läggs in bara om de hjälper läsaren att komma igång.
- `docs/index.md` är HTML med stilen i `start.css` och valet i `start.js`. En text som gäller ett område ligger i ett element med `data-for`, och varje område ska ha samma delar.
- Prompterna på startsidan är kopior av dem på exempelsidorna, i Kom igång och i `setup/setup-session.md`. Ändras en, ändra på alla ställena. Kontrollen fäller dem om de skiljer sig.
- Varje startprompt (blocket `.startprompt`) har knappen "Kopiera prompten" (`docs/javascripts/kopiera.js`) och, på startsidan, en rad under om vad länken i prompten är. Löftet och kraven (gratiskonto räcker, vad som går lättare på datorn) står före prompten, inte efter.
- Id:n som länkas utifrån behålls: `sa-gor-du`, `vet-inte`, `nar-du-vill-bygga-vidare`, `ett-system-vaxer-i-steg` och `vad-vill-du-bygga`.
- Exempel som är påhittade märks så på sidan.

## Set-up-sessionen

- Läsarens första steg är prompten på startsidan och sidan Kom igång, eller, för den som vet vad hen vill ha, startprompten på ett exempel (Plugget, Jobbet, Eget företag, Privatlivet). Den första pekar på `setup/setup-session.md`, som är instruktionen läsarens AI följer. Filerna i `setup/` är skrivna till AI:n, inte till läsaren.
- Prompterna på exempelsidorna (avsnittet "Så kommer du igång") är korta startprompter som börjar med "Hjälp mig sätta upp det här projektet för ..." och inte förutsätter ett AI-system. De pekar på `setup/kursprojekt.md` (student) eller `setup/fokusprojekt.md` (övriga). Set-up-sessionen känner igen den som bara vill ha ett projekt för en sak och ger då rätt startprompt ordagrant, ifylld med det den vet.
- `setup/kursprojekt.md` är snabbspåret för kursprojekt: några minuter av användarens tid. AI:n tar själv reda på lärplattform, kursinfo och examinationsform, och användaren loggar bara in på lärplattformen själv. Studenter har ingen åtkomstnyckel till lärplattformen, så AI:n ger en lista med direkta nedladdningslänkar som användaren klickar på, och när användaren skriver "klar" hämtar AI:n filerna från Hämtade filer, bygger kursmappen och skriver om materialet med subagenter på billigaste modell som inte gör resultatet sämre. Fråga inte användaren om sådant AI:n kan ta reda på. Snabbspåret har tre lägen efter användarens plan och projekt: mapp på datorn (betald plan och Claude-appen på datorn), projekt med koordinator (filerna laddas upp i projektet, arbetet görs i en tråd) och uppladdning (gratisplanen, webbläsaren eller mobilen). Alla tre ska ge ett fungerande kursprojekt, och set-upen försöker aldrig få användaren att uppgradera. Ändras ett steg, gå igenom det i alla tre lägena. Det som gäller för alla sorters projekt om plan och projektvy står i `setup/fokusprojekt.md`, avsnittet "Vad planen och projektet tillåter".
- Second brain erbjuds men tvingas aldrig. Förstahandsvalet är Markdown-filer i ett privat repo på GitHub, med en mapp på datorn som alternativ (Arvid 2026-12-21). `setup/second-brain.md` har två spår: den lätta versionen för plugget (profil.md och terminen.md, en rad i varje kursprojekt) och en allmän för andra projekt (profil plus det som faktiskt delas). Den som aldrig har använt GitHub får sidan `docs/github.md`. Ett enda projekt behöver inget repo, och listor som man sorterar och räknar i ligger kvar i ark. På jobbet ligger second brain i ett verktyg som arbetsplatsen tillåter. Förvaltaren har mallen `setup/mallar/forvaltare.md` och förutsätter ett second brain. Den som bara har en kurs eller inga projekt får inte frågan. Den som har flera kursprojekt får den, med varför. Studentsidan har avsnitten "Varför det lönar sig" (set-upen som en investering i användning) och "Har du flera kurser?".
- Lokala mappar med CLAUDE.md eller AGENTS.md räknas som samma byggsten som projekt. En läsare som arbetar så har inte gjort fel.
- Set-up-sessionen sätter bara upp läsarens AI-system och arbetar aldrig med läsarens egna uppgifter. Grunden är projekt, inte second brain. Sessionen frågar tidigt vilka projekt läsaren har. Har läsaren inga skapas ett projekt för det hen främst vill göra. Har läsaren projekt väljs det viktigaste, och sessionen ger snabbt en prompt dit så att utvärderingen görs inne i projektet. Guiden och min set-up är en mall, inget facit, och sessionen ska inte försöka ge läsaren ett lika utbyggt system som guiden beskriver.
- Second brain, listor och morgonbrev skapas inte av set-up-sessionen om inte läsaren själv vill. Vill hen det tar sessionen först reda på vad hen vill åstadkomma, vad det ska innehålla och vad som behövs, och föreslår det minsta som löser problemet.
- Set-up-sessionen förklarar vad läsaren lägger grunden till när den vet hur läsaren arbetar, med längd och djup efter det, och utgår från att läsaren inte har läst något annat. Grundprincipen ska alltid fram: strukturerat material är ingenting utan tydliga regler, och reglerna blir bra först när de justeras med användning.
- Set-up-filerna värderar aldrig läsarens nivå. De anpassar sig efter vad läsaren använder och hur.
- Vid beslut som formar systemet föreslår set-up-sessionen ett avsnitt i guiden att läsa innan läsaren svarar.
- Prompten "När du vill bygga vidare" finns på startsidan, i Kom igång och i set-up-session.md (avsnittet "Prompten från startsidan" och prompterna i steg 3b och 4). Den är till för läsare som redan har ett AI-system och vill ta nästa steg, inte för den som skapar sitt första projekt. Ändras den, ändra på alla ställena.
- När läsaren redan har ett AI-system börjar varje prompt som set-up-sessionen ger för en ny chatt ordagrant med bygga-vidare-prompten och fortsätter efter "Det här vill jag göra:" med länken till rätt set-up-fil och vad som är bestämt. Den som skapar sitt första projekt får i stället en kort startprompt utan den texten. Lita aldrig på att en chatt går att flytta mellan projekt.
- När set-up-sessionen låter läsaren skapa ett nytt projekt ger den bara två saker: hur projektet skapas och döps, och startprompten. Inga projektinstruktioner, filer eller mappar i samma veva. De tas inne i projektet, eftersom instruktioner som skrivs innan materialet är strukturerat blir inaktuella direkt.
- Varje sorts projekt i startsidans personliga system har en mall i `setup/mallar/` (formatet står i `setup/mallar/README.md`: vad projektet brukar innehålla, det man kan göra, det som kan gå av sig självt, gränser, fråga först). Prompten i diagrammet är kort och pekar på `fokusprojekt.md` med en rad `Mall:` (hjälpfunktionen `mall()` i `scripts/build_system.py`). Mallen är en meny: AI:n föreslår det minsta som löser det läsaren vill, och schemalagda uppgifter föreslås men byggs inte i set-upen.
- I systemdiagrammets inzoomningar ritas schemalagda uppgifter med en klocka: prickad, flödande pil från källan och raden "Av sig själv" längst ned i kortet (fältet `auto` i SPEC, `src_auto` för pilen). Det som väntar på läsarens ja får mintgrönt.
- Projektets set-up (`setup/fokusprojekt.md`) har två lägen: nytt projekt och projekt som redan används. Ett projekt som används analyseras först (instruktioner, material, minne, chattar), läsaren intervjuas om det som skaver och sessionen frågar innan den ändrar något.
- Sedan materialet: analysera, strukturera och skriv om till Markdown i en egen mapp innan instruktionerna skrivs och innan något arbete görs, gärna med subagenter. Originalfilerna ändras aldrig. Filer som är uppladdade i projektets kontext tas via en kopplad mapp på datorn. Markdown-filerna ligger lokalt, med en kopia i molnet om läsaren vill nå dem från mobilen.
- Projektinstruktionerna som set-upen skriver har med hur Claude hanterar det den producerar (vem läser, behövs ett dokument alls, var ska det ligga) och att instruktionerna är levande. I början kartlägger de mer än de bestämmer: inget arbetssätt som användaren inte har bestämt, och beskrivningar som uppdateras någon annanstans (till exempel hur användaren lär sig) pekas på i stället för att kopieras in.
- Appen ser olika ut i webbläsaren, i Claude-appen på datorn och mellan versioner (klassisk och ny projektvy). Set-up-sessionen börjar med samtalet om hur läsaren arbetar och tar reda på app, versionsnummer och vy innan den första klickinstruktionen. Fliknamn i den nya vyn hårdkodas inte, läsaren får beskriva vad hen ser.
- Projektet sätts upp i en egen chatt som startas med en prompt från set-up-sessionen och följer `setup/fokusprojekt.md`. Prompten innehåller länken till llms-full.txt, säger om projektet är nytt eller redan används och har en bakgrund från set-up-sessionen. Chatten slutar med en prompt för nästa arbetschatt.
- Båda filerna innehåller en karta med länkar till kapitel och avsnitt på sajten. När en rubrik i docs/ byts eller ett kapitel flyttas: uppdatera kartan och kontrollera att ankarlänkarna fortfarande fungerar.
- Prompterna i rutorna "Gör det med din Claude" klistras in i det projekt kapitlet gäller, inte i en lös chatt.
- Startprompten ska förbli kort. Förbättringar görs i `setup/setup-session.md`, så att samma prompt fortsätter att fungera.
