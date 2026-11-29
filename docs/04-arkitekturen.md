# Kapitel 04 — Arkitekturen

> *Några projekt eller mappar, några regler och ett kalkylark räcker långt, så länge det är tydligt vilka regler som gäller var och vem som skriver vad. Här beskriver jag hur jag tänker kring det och hur delarna hänger ihop hos mig. En del av det har jag inte löst, och det säger jag också.*

!!! abstract "Kort version"
    - Jag bestämmer var något ska ligga utifrån vem som läser det, inte hur ofta det ändras.
    - Projekt i Claude-appen och mappar med CLAUDE.md är samma byggstenar: regler, material och minne. Den som har ett ordnat mappträd med CLAUDE.md har inte gjort fel.
    - Regler gäller i lager, från det generella till det specifika: kontot, sedan projektet eller den överordnade mappen, sedan undermappen. Var jag startar avgör vilka lager som gäller.
    - Mellan områden delar jag resultat, inte innehåll. Området jag arbetar på skriver en kort lägesrapport, och områden som arbetar utifrån den läser bara den.
    - Varje dokument har en skrivare och många läsare. Den som läser och ser ett fel flaggar det, men ändrar inte.
    - Flera frågor är öppna för mig: hur rapporten hålls aktuell, hur vägen tillbaka ska se ut och när en uppdelning är värd vad den kostar.

---

Hittills har guiden handlat om enskilda delar: hur jag skriver prompter, hur jag ordnar material och hur CLAUDE.md styr arbetet. Det här kapitlet handlar om helheten. När jag fick fler än ett område, till exempel flera kurser samtidigt, behövde delarna ett gemensamt upplägg. Annars började information ligga på fel ställen, bli inaktuell eller finnas i två versioner.

Det här är mitt sätt att tänka, inte ett facit. Jag använder mina kurser som exempel eftersom det är där jag har byggt mest, men inget av det är bundet till plugg. Mot slutet visar jag hur samma tanke ser ut i ett jobb.

## Tumregeln: vem läser?

Den vanligaste frågan när man bygger sitt upplägg är var saker ska ligga. Jag brukade utgå från hur ofta något ändras, och det leder lätt fel. Den fråga jag ställer nu är vem som läser. Då hamnar innehållet hos tre slags läsare.

| Läsare | Vad det är | Var det hör hemma hos mig |
|---|---|---|
| Claude, i det löpande arbetet | Det som främst Claude läser och skriver: att göra-listan, läget per område och loggar | Där det är billigast och tydligast för Claude, och där mina schemalagda uppgifter når det |
| Människor | Det jag och andra läser: en affärsplan, ett CV, en text vi skriver tillsammans | Drive eller motsvarande, eftersom delning och mobilen spelar roll |
| Claude, när den ska förstå ett område | Det som talar om vad Claude vet och hur den ska arbeta: regler, kursmaterial och minne | Projektinstruktioner, CLAUDE.md, projektets kontext, repon och minnet |

Gränserna är inte skarpa. Även det Claude läser behöver jag kunna läsa ibland. Jag öppnar sällan min att göra-lista, eftersom morgonbrevet berättar det jag behöver veta. Men när jag blir klar med något mellan två brev vill jag kunna se allt på en gång. Därför ligger listan i ett kalkylark med flikar för Claude och en flik för mig, som [avsnittet om arket](#arket-dar-lagesrapporterna-ligger) visar. Frågan om vem som läser avgör alltså inte bara var något ska ligga, utan också vilket format det ska ha.

## Byggstenarna: regler, material och minne

Oavsett verktyg arbetar Claude med samma tre saker:

- **Regler** för hur den ska arbeta. I ett projekt i Claude-appen är det projektinstruktionerna. I en mapp på datorn är det CLAUDE.md, eller AGENTS.md. Jag kallar dem alla för regelfiler.
- **Material** att arbeta med. I ett projekt är det projektets kontext. I en mapp är det filerna i mappen.
- **Minne**, alltså korta anteckningar som Claude själv för om mig mellan chattarna.

Den fjärde byggstenen från [kapitel 01](01-fran-chatt-till-system.md#byggstenarna), automatisering, bygger på de här tre och kommer längre ned under schemalagda uppgifter.

??? begrepp "Begrepp: Projektinstruktioner"
    --8<-- "projektinstruktioner.md"

    [Se alla begrepp i ordlistan](ordlista.md#projektinstruktioner)

??? begrepp "Begrepp: CLAUDE.md"
    --8<-- "claude-md.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-md)

Ett projekt i appen och en mapp med en CLAUDE.md är alltså i grunden samma sak. Den som redan har ett välordnat mappträd med CLAUDE.md-filer, i Claude Code eller i Claude-appen på datorn med en lokal mapp, har inte gjort fel och behöver inte flytta något till projekt. Allt i det här kapitlet gäller lika mycket där.

??? begrepp "Begrepp: Projekt"
    --8<-- "projekt.md"

    [Se alla begrepp i ordlistan](ordlista.md#projekt)

Det projekt i appen ger mig utöver en mapp är främst tre saker:

- **Minne per område.** Varje projekt har ett eget minne som bara gäller där, och jag kan välja om det ska vara kopplat till kontots minne eller hållas helt för sig. [Kapitel 02](02-kontext.md#minne-vad-claude-kommer-ihag-mellan-samtal) går igenom minnet närmare.
- **Chattarna samlade per område.** Allt jag har pratat om i en kurs ligger i kursens projekt och går att söka i.
- **Åtkomst från mobil och webb** utan att datorn är igång.

Det är därför jag har mina områden som projekt. Men det är ett val som passar hur jag lever, med mycket av vardagen i mobilen, inte en regel.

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

Liknelsen är en tankemodell, inte en beskrivning av hur produkterna byggdes, och allt motsvarar inte varandra exakt. I Claude Code kan Claude själv ändra sin CLAUDE.md, medan jag i appen oftast klistrar in ändringar i projektinstruktionerna själv. Anthropic har också börjat föra in projekt i Claude Code, i beta när jag skriver det här. Som karta tycker jag ändå att den stämmer, och den förklarar varför samma principer fungerar i båda. Det hänger ihop med min tes i [kapitel 09](09-troskeln.md#min-tes), att mycket av Anthropics produktutveckling handlar om att sänka tröskeln till det som redan gick att göra.

### Hur projekten hänger ihop

Det finns en skillnad som spelar roll. Projekt kan inte ligga i varandra, och de ser inte varandra. Ett kursprojekt vet inte vad som händer i ett annat, och inget projekt ser in i de andra av sig självt. Chattar och projektdokument stannar i sitt projekt. Artifacts, alltså sidor och dokument som Claude gör åt mig, ligger däremot på kontot.

Att projekten inte ser varandra är för det mesta en fördel, eftersom kontexten blir ren. Men det betyder att det inte finns någon övermapp i appen. Hjärnan i [kapitel 06](06-hjarnan.md) är mitt sätt att få en: ett vanligt projekt som spelar övermappens roll. Det ser inte in i kursprojekten, utan läser det de själva väljer att dela. Det är nästa avsnitt.

## Dela resultat, inte innehåll

Lagren ovan går vertikalt, från det generella till det specifika. Men områden behöver också något från varandra, i sidled. Där är min tanke att ett område delar sitt resultat, inte sitt innehåll.

Ta privatekonomin. Det är ett område jag arbetar *på*: jag går igenom utgifter, letar efter mönster och försöker göra det bättre. Där behöver Claude hela underlaget. Säg sedan att jag planerar en resa. Resplaneringen behöver också veta något om ekonomin, men bara vad jag har råd med. Den arbetar *utifrån* ekonomin. Budgeten är en ram för resan, inte något att analysera. Man ber inte resebyrån gå igenom hushållets utgiftsvanor.

Samma information har alltså olika roll beroende på vem som tittar. Därför låter jag området jag arbetar på ta fram en kort **lägesrapport**: det andra behöver veta, med ett datum. Områden som arbetar utifrån läser bara den och ser aldrig resten.

??? begrepp "Begrepp: Lägesrapport"
    --8<-- "lagesrapport.md"

    [Se alla begrepp i ordlistan](ordlista.md#lagesrapport)

Hos mig syns det tydligast i plugget. Varje kursprojekt arbetar på sin kurs, med hela studieplanen, alla gamla tentor och allt jag har varit osäker på. När ett pass är klart skriver kursprojektet sin rad i fliken Plugg i mitt kalkylark: nästa examination, läget och nästa steg, plus en loggrad i fliken Plugglogg. Hjärnan arbetar utifrån plugget. Den läser raderna för att kunna föreslå vad som är rimligt att göra en viss dag, och ser aldrig resten av kursen. Den behöver inte heller det.

Arket är var mina lägesrapporter ligger, inte själva principen. Var de ska ligga beror på upplägget. Projekt i Claude-appen kan inte läsa varandras dokument direkt, så de behöver något gemensamt som alla når, till exempel ett ark eller ett dokument i Drive via en connector. Arbetar man i mappar på datorn kan det vara en fil i den överordnade mappen, och i ett repo en fil som flera läser.

## Principen: en skrivare per dokument, många läsare

Det som håller ihop det hela är en enda regel. Varje dokument har exakt en skrivare. Alla andra får läsa.

| Vad | Vem skriver | Vem läser |
|---|---|---|
| Kursrepot | jag och Claude Code, när kursen sätts upp | kursprojektet |
| Kursens rad i fliken Plugg och dess loggrader | kursprojektet | Hjärnan och de schemalagda uppgifterna |
| Fliken Att göra | Hjärnan, när jag nämner något | de schemalagda uppgifterna och jag |
| Fliken Översikt | ingen, bara formler | jag |
| Kalendern | Hjärnan, för sådant med fast tid | alla |
| Arket för hobbyprojektet | bara den nattliga uppgiften | jag |

Regeln löser ett problem som annars dyker upp snabbt. Om två projekt kan skriva i samma dokument skriver de över varandra, eller så uppstår två versioner av sanningen och ingen vet vilken som gäller. Med en skrivare per dokument finns alltid ett svar på frågan "var ska jag titta?", och ett fel går att spåra till en enda källa.

Det betyder också att det läsande området flaggar men inte ändrar. Hjärnan rättar aldrig i kursernas rader, hur frestande det än är när den ser att något verkar fel. Den säger det till mig, och jag tar det med kursprojektet. Det är ett litet extra steg, men det gör att jag kan lita på att varje rad är vad dess skrivare faktiskt vet.

Varje rad har dessutom ett datum. Då kan den som läser se hur gammal uppgiften är, och morgonbrevet kan skriva att en kursrad inte har uppdaterats på länge i stället för att behandla den som aktuell.

## Öppna frågor

Det här är inte färdigtänkt. Några frågor har jag inget bra svar på än, och jag tror att de är värda att fundera på för den som bygger något liknande.

**Hur håller man rapporten aktuell?** En lägesrapport är bara så färsk som senaste gången någon skrev den. Datum och en enda skrivare gör att jag ser när den är gammal, men inte att den blir uppdaterad. Har jag inte öppnat en kurs på två veckor står där fortfarande läget från för två veckor sedan.

**Hur ser vägen tillbaka ut?** När ett läsande område märker något som borde ändras i källan flaggar det, och sedan är det jag som för det vidare. Det fungerar, men det hänger på mig. Jag vet inte om det finns ett bättre sätt som inte bryter mot principen om en skrivare.

**När är en uppdelning värd det?** Varje gång jag delar upp något kostar det: en fil till, en regel till, något mer som kan bli inaktuellt. Jag tror att det bara lönar sig när ett område faktiskt används från flera håll. Ett område som ingen annan behöver något från klarar sig utan lägesrapport. Men jag har ingen tydlig gräns för när det slår över.

**En rapport för alla eller olika för olika mottagare?** Resplaneringen behöver veta vad jag har råd med. Hjärnan kanske behöver veta om det finns räkningar att betala i veckan. Det är samma område men olika frågor. En rapport för alla blir lätt för lång för var och en. Flera rapporter blir fler saker att hålla aktuella.

**Var ska rapporten ligga?** För mig fungerar Drive, eftersom både projekten och de schemalagda uppgifterna når det. Med ett annat upplägg kan ett repo eller en fil i en mapp vara bättre. Det beror på vilka verktyg man använder och vad de når.

Har du tänkt på det här på ett annat sätt vill jag gärna höra det.

## Var saker ligger hos mig

Resten av kapitlet är mitt konkreta upplägg. Det är så jag gör, och varför, inte en mall att följa rakt av.

### Fem delar

Mitt upplägg består av fem delar. Det enklaste sättet att se dem är en skiss där information rör sig från sådant som sällan ändras till sådant som ändras varje dag.

```
  LOKALT (~/Projects/Plugg)             GITHUB
  en mapp = ett repo per kurs   --->    samma repo, pushas med ett skript
  (kursmaterial, fulltext, tentor)            |
                                              | läggs till i projektets kontext
                                              v
                             CLAUDE-PROJEKT, ett per kurs
                             (+ Hjärnan, som håller koll på helheten)
                                   |                       ^
             skriver lägesrapport  |                       | läser
                                   v                       |
                    GOOGLE-ARKET "HJÄRNAN" I DRIVE
                    Att göra + en rad per kurs + logg + Översikt
                                   |
                  läses av         v
                    SCHEMALAGDA UPPGIFTER (morgon, eftermiddag, natt)
                    + GOOGLE KALENDER (allt som har en fast tid)
```

Det som ligger högst upp är stabilt och delat. Det som ligger längst ned är föränderligt och personligt.

### Lokala mappar och GitHub

Alla mina kursmappar ligger på samma ställe på datorn, och varje kurs är ett eget repo. Alla repon har samma skelett: en mapp för översikt och index, en för kursmaterial, en för föreläsningar, en för studieplan, en för gamla tentor, en för bokens innehåll, en för fulltext och en för skript. Att skelettet är detsamma gör att Claude hittar rätt oavsett kurs. Kapitel 03 går igenom varför.

??? begrepp "Begrepp: Repo"
    --8<-- "repo.md"

    [Se alla begrepp i ordlistan](ordlista.md#repo)

Repona synkar jag till GitHub. Där kan de läggas till i ett projekts kontext, och det är kopplingen mellan filerna på min dator och det Claude har framför sig när jag pratar med den i appen. Att publicera kursmaterialet på GitHub är mitt val, eftersom materialet ändå är offentligt och jag vill nå det från alla enheter. Det går lika bra att låta mapparna stanna på datorn.

??? begrepp "Begrepp: GitHub"
    --8<-- "github.md"

    [Se alla begrepp i ordlistan](ordlista.md#github)

Själva pushandet sköter jag med ett litet skript som pushar alla kursrepon i ett svep. Det går att dubbelklicka på i filhanteraren, så att synken inte kräver att jag öppnar en terminal. Det låter som en detalj, men en rutin som är besvärlig att köra är en rutin som slutar köras.

Repona bygger jag tillsammans med Claude Code. När en kurs är uppsatt är innehållet i huvudsak statiskt. Claude i kursprojektet läser repot men skriver aldrig till det.

Gränsen mellan offentligt och privat följer samma linje. Kursmaterial är stabilt, detsamma för alla som läser kursen och ofta redan offentligt, så det kan ligga på GitHub. Hur långt jag har kommit och vad jag är osäker på ändras varje dag och angår ingen annan, så det ligger i arket. Därför har jag en kort regel i varje CLAUDE.md om vad som får hamna i repot, så att inget privat av misstag följer med vid nästa push.

### Ett projekt per område

Varje kurs har ett eget projekt i Claude-appen med kursens repo i projektets kontext. Projektinstruktionerna är en kortversion av CLAUDE.md i repot. Instruktionerna är det första Claude läser i varje chatt, så de viktigaste reglerna står där utan att Claude först behöver gå igenom hela filträdet.

Att jag har ett projekt per område och inte ett stort för allt har två skäl. Kontexten blir ren, så Claude blandar inte ihop reglerna för en kurs med en annans. Och varje projekt kan få just de regler som passar området. En kurs där matematisk kommunikation examineras behöver andra instruktioner än en kurs som bygger på modeller och begreppsdistinktioner.

Utöver kursprojekten har jag Hjärnan, som håller koll på helheten. Den får ett eget kapitel, [kapitel 06](06-hjarnan.md). Den behövs inte för att resten ska fungera.

### Arket där lägesrapporterna ligger

Kursprojekten behöver ett ställe att skriva sin lägesrapport, och jag behöver ett ställe där allt jag ska göra står. Båda ligger i ett och samma Google-ark som heter Hjärnan. Bland flikarna finns:

- **Att göra:** en rad per sak, med kolumner för område, vad det är, när det lades till, när jag vill bli påmind, status, när det blev klart och en kommentar.
- **Plugg:** en rad per kurs med nästa examination, läget och nästa pass. Varje rad skrivs av sitt eget kursprojekt.
- **Plugglogg:** en rad per pass, också skriven av kursprojekten.
- **Översikt:** min dashboard. Den består bara av formler som läser de andra flikarna, och ingen skriver där.

Arket har alltså två slags läsare på en gång. Dataflikarna läser och skriver Claude rad för rad, och Översikt är för mig när jag vill se allt i mobilen.

Claude når arket via en connector till Google Drive.

??? begrepp "Begrepp: Connector"
    --8<-- "connector.md"

    [Se alla begrepp i ordlistan](ordlista.md#connector)

#### Varför ett ark och inte ett dokument

Jag började med vanliga Google-dokument: en att göra-lista med rubriker och ett statusdokument per kurs. Det fungerade, men det var dyrt och klumpigt för Claude. Att göra-listan var drygt 5 kB text, men när Claude läste den via kopplingen till Google Docs blev det ungefär 186 000 tecken, eftersom hela dokumentets struktur och formatering följer med. För att ändra en rad behövde Claude dessutom räkna ut var i dokumentet texten stod. I ett ark läser Claude bara de kolumner den behöver och skriver en rad i taget. Det blir snabbare, billigare och svårare att göra fel, och det är ett bra exempel på att formatet spelar lika stor roll som platsen.

#### Varför inte GitHub

Att slippa pusha är inget bra argument, eftersom Claude kan pusha själv. Skälet är ett annat. GitHub är byggt för filer och versionshantering, inte för en lista som en människa vill öppna och överblicka. Jag vill kunna gå in i listan i mobilen och se varje sak, och det är enkelt i ett ark men inte i en datafil i ett repo. Till det kommer att varje session måste klona repot innan den kan läsa, och att två som skriver samtidigt kan krocka.

#### Om du börjar från noll

Drive är inte det enda svaret. Jag skulle i första hand ta det man redan har. Nästan alla har ett Google- eller Microsoft-konto genom sin mejl, och då ligger Google Drive eller OneDrive nära till hands. Den som redan använder Notion kan använda det, eftersom Notion har en connector där Claude kan läsa och skriva sidor och databaser. GitHub passar enligt mig bättre för material som ska versionshanteras än för listor man vill överblicka.

Det viktiga för mig är att listan finns där Claude, de schemalagda uppgifterna och jag själv når den. Notion tillför inget i mitt fall, eftersom Drive, GitHub och mina lokala filer redan täcker samma behov. Det säger mer om mitt upplägg än om Notion. För den som jobbar i ett team ser frågan annorlunda ut, vilket [bilagan om arbetslivet](bilaga-arbetsliv.md#nar-hjarnorna-ska-prata-med-varandra) tar upp.

Allt som har en fast tid ligger i kalendern. Det som saknar tid ligger i arket. Det är en liten regel, men den gör att jag aldrig behöver fundera på var en uppgift hör hemma.

### Schemalagda uppgifter

Ovanpå arket och kalendern ligger schemalagda uppgifter, alltså instruktioner som Claude kör på bestämda tider utan att jag är inblandad. De går att köra i molnet, där datorn inte behöver vara på men lokala filer inte nås, eller i Claude-appen på datorn, där datorn måste vara igång men lokala mappar nås. Man skapar dem genom att beskriva uppgiften i en chatt.

??? begrepp "Begrepp: Schemalagd uppgift"
    --8<-- "schemalagd-uppgift.md"

    [Se alla begrepp i ordlistan](ordlista.md#schemalagd-uppgift)

Jag har tre, och alla körs i molnet eftersom de bara behöver arket, kalendern och GitHub. En körs på morgonen och sammanfattar läget, en körs på eftermiddagen och gör en kort avstämning, och en körs på natten och synkar ett hobbyprojekts statusfiler till ett eget kalkylark. Två av dem läser bara. Den tredje skriver, men bara i ett enda ark och enligt strikta regler: aldrig ta bort något, alltid logga ändringen. De två första beskrivs i kapitel 06.

### Lokalt, i Drive eller i ditt Claude-konto

Tumregeln om vem som läser säger vem något är till för. Här är platserna jag använder, och vad var och en är bra på.

**I ditt Claude-konto** ligger fyra saker som ofta blandas ihop:

- *Projektinstruktioner* är reglerna för hur Claude ska arbeta i projektet. De läses i början av varje chatt, så det som måste gälla varje gång hör hemma här.
- *Projektets kontext* är referensmaterial som Claude kan läsa i alla chattar i projektet: en kursplan, riktlinjer, en mall, en beskrivning av mig. En uppladdad fil är en ögonblicksbild och uppdateras inte av sig själv. En kopplad källa, som mina GitHub-repon, följer med när källan ändras.
- *Minne* är det Claude själv väljer att spara om mig mellan chattar. Det är bra för bestående fakta men går inte att styra exakt, vilket [kapitel 02](02-kontext.md#minne-vad-claude-kommer-ihag-mellan-samtal) går igenom.
- *Chatthistorik och artifacts* är samtalen och de dokument eller sidor Claude har gjort, som jag kan gå tillbaka till.

**Google Drive** (eller OneDrive, Notion och liknande, via en connector) är platsen för det som människor ska läsa och dela, och för det Claude skriver som jag också vill kunna öppna, som min att göra-lista. Schemalagda uppgifter i molnet når det som ligger där, men inte filer på datorn.

**Lokalt på datorn** når jag med Claude-appen på datorn och en lokal mapp, eller med Claude Code. Här ligger det som är stort, det som ska bearbetas med verktyg och det som ska versionshanteras: mina kursrepon med fulltext och skript, regelfiler som CLAUDE.md och material som jag gör om från PDF till Markdown.

| Vad det är | Var jag lägger det |
|---|---|
| Regler för hur Claude ska arbeta i ett område | Projektinstruktioner, eller CLAUDE.md i en mapp |
| Stabilt material som ska läsas, till exempel en kursplan | Projektets kontext, eller filer i mappen |
| Fakta om mig som är bra att Claude minns | Minne |
| Listor och lägesrapporter som Claude skriver och jag vill kunna läsa | Ett ark i Drive |
| Det som bara Claude läser | Där det är billigast för Claude, till exempel ett repo eller en fil i projektet |
| Det jag delar med andra människor | Drive, i en delad mapp |
| Stora mängder rådata, skript och sådant som versionshanteras | Lokalt, och vid behov GitHub |

Jag började inte med alla tre. Med bara projekt och Drive kom jag långt, och det fungerar på alla enheter. Den lokala delen blev intressant för mig först när jag ville att Claude skulle arbeta med många filer på en gång eller bygga saker åt mig. Setup-sessionen på sidan [Kom igång](kom-igang.md) går igenom fördelningen utifrån vad du har.

## Samma arkitektur i ett jobb

Inget i det här är specifikt för kurser. Byt ut orden så ser det ut så här.

| I mitt plugg | I ett jobb |
|---|---|
| Ett repo per kurs | En mapp per kund, projekt eller affär med avtal, underlag och mallar |
| Kursprojekt med repot i projektets kontext | Ett projekt eller en mapp med CLAUDE.md per kund eller team |
| En rad per kurs i fliken Plugg | En lägesrapport per kund: läget, nästa steg, öppna frågor |
| Att göra-listan | En gemensam lista över åtaganden |
| Kalender | Kalender, precis som förut |
| Morgon och eftermiddag | En sammanfattning inför dagens möten och en avstämning på eftermiddagen |

Lagren av regler finns där också: det som gäller hela bolaget, det som gäller ett team och det som gäller en kund. Den som arbetar på kundrelationen skriver lägesrapporten, och andra arbetar utifrån den. Ekonomiavdelningen behöver veta vad som är fakturerat, inte allt som sagts på mötena. Hur flera personers upplägg kan prata med varandra tar [bilagan om arbetslivet](bilaga-arbetsliv.md#nar-hjarnorna-ska-prata-med-varandra) upp.

Själv byggde jag inte allt på en gång. Jag började med en mapp och ett projekt för det område där jag tillbringade mest tid. Statusraden kom när jag märkte att jag förklarade läget för Claude om och om igen, och de schemalagda uppgifterna först när jag hade något som var värt att sammanfatta varje dag.

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [setup-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/04-arkitekturen.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Fråga vilka områden jag har, om jag arbetar i projekt eller mappar, och var information hamnar fel, dubbleras eller blir inaktuell.
    Hjälp mig sedan att se vilka lager av regler jag har och om någon regel ligger på fel nivå.
    Fråga om något område behöver något från ett annat, och om en kort lägesrapport i så fall skulle räcka. Föreslå det minsta första steget.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 05: Individanpassad inlärning](05-individanpassad-inlarning.md)
