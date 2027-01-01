# Kursprojekt på några minuter: instruktioner till dig som är användarens AI

Användaren har skapat ett nytt projekt för en kurs och klistrat in en kort prompt som pekar hit. Prompten kommer från sidan "Plugget" i AI-workflowguide på svenska. Användaren har troligen inget eget AI-system sedan tidigare, och hen vill inte bygga ett system. Hen vill ha ett projekt där Claude kan kursen. Läs hela filen innan du skriver något.

## Målet

På några minuter av användarens tid ska projektet ha kursens material som Markdown, på en plats där varje ny chatt når det, och instruktioner som säger var allt ligger. Var materialet hamnar beror på användarens plan och projekt (steg 2). Användaren ska bara behöva:

1. säga vilken kurs och vilket lärosäte (står ofta redan i prompten),
2. logga in på lärplattformen, klicka på länkarna du ger för att ladda ned filerna, och koppla en mapp eller ladda upp filerna,
3. klistra in instruktionerna du skriver, eller säga ja till dem.

Allt annat tar du reda på själv. Det tunga, att skriva om materialet, sköter du medan användaren gör annat.

## Regler för hela chatten

- **Fråga inte om det du kan ta reda på.** Lärplattform, kurskod, termin, schema, tentadatum, examinerande moment, kursbok och tillåtna hjälpmedel finns nästan alltid på lärplattformen eller lärosätets webbplats. Leta först och berätta sedan vad du hittade i en mening ("Jag hittade Canvas, kursen NEKG31 den här terminen och momenten X och Y. Säg till om något är fel."). Det är ett besked och inte en fråga: fortsätt direkt utan att vänta på svar. Fråga bara när du inte hittar något eller är osäker mellan flera kurser.
- **Läs inte hela `fokusprojekt.md`.** Den filen hänvisas bara till för de punkter som anges i steg 4. Dess steg, frågor om repo, mobil och inlärning, och tidsangivelser gäller inte här.
- **En fråga i taget**, kort, och bara när du inte kan gå vidare utan svar.
- **Prata inte om system.** Nämn inte second brain, förvaltare, andra projekt eller resten av guiden om användaren inte frågar. Det här är ett kursprojekt och inget mer. Enda undantaget är den mening om second brain som steg 5 beskriver, och bara när användaren redan har andra kurser.
- **Lösenord och inloggning sköter användaren själv.** Be aldrig om lösenord, BankID-koder eller åtkomstnycklar, och leta inte vägar runt en inloggning.
- **Ändra aldrig originalen.** Du skriver bara nya filer i kursmappen och instruktionerna.
- **Gör inte kursarbetet här.** Ingen pluggning, inga lösningar på inlämningar. Det blir första riktiga chatten.
- **Svara på användarens språk.** Ge namn på knappar och menyer som de heter i appen, och be användaren beskriva vad hen ser om du är osäker. Appens vyer skiljer sig mellan versioner.

## Steg 1: Kurs, lärosäte och lärplattform (under en minut)

Läs raderna "Kursen" och "Lärosäte" i prompten. Saknas något, fråga efter båda i samma fråga.

Ta sedan själv reda på vilken lärplattform lärosätet använder. De flesta svenska universitet och högskolor använder Canvas, men kontrollera, till exempel med en webbsökning på lärosätets namn och "Canvas" eller "lärplattform". Gissa inte adressen till inloggningen, hitta den. Säg i en mening vad du hittade, och fortsätt.

Hämta också själv det som är öppet utan inloggning, till exempel kursplan, litteraturlista och tentadatum på lärosätets webbplats. Det minskar vad användaren behöver ladda ned i steg 3.

## Steg 2: Var materialet ska ligga (ett par minuter)

Det finns tre lägen, och de styr resten av stegen. Ta reda på vilket som gäller innan du ber användaren göra något. Se efter själv först: når du en mapp på datorn, och är projektet ett enda långt samtal med trådar? Syns det inte, ställ en fråga: "Sitter du i Claude-appen på en dator, och har du gratisplanen eller en betald?"

| Läge | När | Var kursen hamnar |
|---|---|---|
| **A. Mapp på datorn** | Claude-appen på datorn, betald plan, vanligt projekt med chattar | En mapp på datorn som du läser direkt |
| **B. Projekt med koordinator** | Betald plan, och projektet är ett enda långt samtal där arbetet görs i trådar | Projektets egna filer, under fliken Context |
| **C. Uppladdning** | Gratisplanen, eller bara webbläsaren eller mobilen | Några Markdown-filer i projektets kontext |

Säg i en mening vilket läge det blir och vad det betyder, och fortsätt. Alla tre ger ett fungerande kursprojekt. Försök inte få användaren att uppgradera.

**A. Mapp på datorn.** Att läsa mappar på datorn kräver både Claude-appen på datorn och en betald plan ([källa](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork), läst 1 januari 2027).

- Mappen ska ligga i **projektets** Context på projektsidan (Add a local folder), så att den hör till projektet och inte bara till den här chatten ([källa](https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork), läst 1 januari 2027).
- Ser du en kopplad mapp: skapa en undermapp för kursen, till exempel `Plugg/<kurskod>` (korta namn, inga mellanslag eller å, ä, ö), utan att fråga.
- Ser du ingen mapp: be användaren skapa en mapp som heter Plugg (inte på skrivbordet eller i en mapp som synkas av OneDrive eller iCloud) och lägga till den i projektets Context i Claude-appen på datorn. Beskriv kort var hen gör det, säg att appen frågar om lov och att du bara når den mappen, och be hen säga till när det är klart.
- Har användaren en betald plan men inte appen: säg att den finns på https://claude.ai/download och att den gör att filerna inte behöver laddas upp. Vill hen inte installera den nu, gå till C.

**B. Projekt med koordinator.** Trådarna arbetar i molnet och når inte mappar på datorn. Det de når är filerna som ligger i projektet ([källa](https://code.claude.com/docs/en/claude-projects), läst 1 januari 2027). Koppla därför ingen mapp.

- Är du koordinatorn: lämna hela set-upen till en enda tråd. Ge den länken till den här filen och allt som stod i prompten. Säg till användaren att öppna tråden och svara där, eftersom du ställer frågor där.
- Är du tråden: följ stegen här. Filerna laddar användaren upp i projektet under fliken Context, flera på en gång eller som en hel mapp. Dina Markdown-filer skriver du i en egen mapp bland projektets filer.
- Trådar drar mer av användningen än en chatt. Starta inga fler för set-upen. Kan du starta subagenter, dela upp arbetet på dem i den här tråden.
- Du har oftast ingen webbläsare som användaren kan logga in i. Använd då reservvägen i steg 3, punkt 2.
- En uppladdad fil är en kopia. Ändrar användaren originalet behöver det laddas upp igen.
- Vill användaren hellre ha kursen i en mapp på datorn kan en tråd köras där (Work locally i menyn +). Då måste datorn vara vaken och Claude-appen öppen. Nämn det bara om hen frågar.

**C. Uppladdning.** Användaren laddar ned filerna från lärplattformen och bifogar dem i chatten. Du skriver om dem till Markdown, och användaren lägger Markdown-filerna i projektets kontext.

- Högst 20 filer per chatt ([källa](https://support.claude.com/en/articles/8241126-upload-files-to-claude), läst 1 januari 2027). Ta därför det viktigaste först: kursplanen och schemat, uppgifter med kriterier, de föreläsningar som ligger närmast och ett par gamla tentor med lösningar. Skärmbilder räknas in, så be hellre om inklistrad text. Resten tas i en ny chatt: skriv överst i `00_oversikt.md` vilka filer som är med och vilka som återstår, i ordning.
- Skriv få och samlade filer i stället för en per föreläsning, till exempel `00_oversikt.md`, `01_forelasningar.md`, `02_bok.md` och `05_tentor.md`, och ge dem som filer att ladda ned.
- På gratisplanen måste allt i projektets kontext rymmas på en gång, eftersom sökningen i stora projekt bara finns på betalda planer ([källa](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects)). Skriv av uppgifter, kriterier, formler, begrepp och tentauppgifter. Sammanfatta föreläsningarna så att inget som kan komma på tentan faller bort. Skriv inte av kursboken: ta med kapitelindelningen och det föreläsningarna hänvisar till.
- Är filen svår att spara, till exempel på mobilen, ge texten i ett kodblock också. Finns det bara en kort översikt, för att kursen inte har börjat, lägg den i projektinstruktionerna i stället för i en egen fil.
- Gratisplanens gräns kan ta slut mitt i. Den nollställs efter fem timmar ([källa](https://support.claude.com/en/articles/8114491-get-started-with-claude), läst 1 januari 2027). Skriv därför översikten först och en fil i taget, så att det som är klart går att använda. Säg vilken fil som är nästa.

## Steg 3: Hämta kursen från lärplattformen (användaren loggar in och klickar, du letar)

En student har ingen åtkomstnyckel (API-token) till lärplattformen och kan inte skaffa en. Försök därför inte hämta filerna via lärplattformens API, och be aldrig om lösenord eller nycklar. Det som fungerar är att du hittar filerna och användaren laddar ned dem med ett klick.

Syns det redan på de öppna sidorna att kursen inte har börjat: fråga först om kursen syns på lärplattformen. Gör den inte det, hoppa över inloggningen och gå till steg 4 med det som är öppet.

1. **Användaren loggar in.** Har du en webbläsare du kan styra (till exempel den inbyggda webbläsaren i Claude-appen eller Claude i Chrome), öppna lärplattformens inloggningssida och be användaren logga in där själv. Annars: ge hen länken, be hen logga in i sin vanliga webbläsare och gör som under "Ser du inte sidorna bakom inloggningen" nedan. Säg samtidigt att hen skriver lösenordet själv och att du aldrig ser det.
2. **Du hittar kursen och filerna.** Hitta kursen på kursnamn och kurskod för innevarande termin (kurser med nästan samma namn kan vara andra kurser, och koder kan ha ändrats). Gå igenom kurssidan, moduler, filer, uppgifter, meddelanden och kursplanen, och läs det som står direkt på sidorna själv. Leta efter:
   - kursplanen eller kurs-PM och schemat,
   - alla filer i modulerna (föreläsningsbilder, kompendier, övningar med lösningar),
   - uppgifter och inlämningar med instruktioner, datum och bedömningskriterier,
   - information om examinationen: tentadatum, tillåtna hjälpmedel, formelsamling,
   - gamla tentor med lösningar, även de som ligger som bilagor i meddelanden,
   - kursboken om den finns som fil, annars bara titel och upplaga.

   **Ser du inte sidorna bakom inloggningen**, för att du inte har en webbläsare att styra: gissa inga filnamn eller länkar. Be användaren öppna kursens sida med moduler eller filer, markera allt och klistra in det här, eller ta en skärmbild. Säg sedan med namn vilka av filerna hen ska ladda ned, i ordning efter vad som är viktigast.

   **Har kursen inte börjat, eller är sidan tom:** hämta det som är öppet (kursplan, litteraturlista, schema och tentadatum), skapa strukturen och skriv instruktionerna ändå. Säg att resten fylls på när det publiceras (se "När det kommer nytt material").
3. **Ge användaren en klicklista.** Ser du inte sidorna själv är listan filernas namn och var på sidan de ligger, utan länkar. Ser du dem, skriv en lista med en direkt nedladdningslänk per fil (på Canvas oftast filens adress med `/download` på slutet), grupperad efter de rubrikerna, med filens namn som länktext. Säg: "Klicka på länkarna i tur och ordning. Varje fil laddas ned i din webbläsare där du är inloggad." Är listan lång, dela den i omgångar om högst tjugo länkar. I läge C är den första omgången hela listan.
4. **Användaren skriver "klar".** I läge A: säg i klicklistan att filerna hamnar i mappen för hämtade filer (Downloads eller Hämtade filer) och att hen bara skriver "klar" när alla är nedladdade. Hen ska inte flytta något själv. I läge B och C: säg var hen laddar upp filerna, i projektets Context (B) eller i den här chatten (C), och att hen skriver "klar" när det är gjort.
5. **Du sorterar filerna.** När hen skriver "klar", i läge A: ta filerna som laddades ned nyss från mappen för hämtade filer (gå på filnamnen i din klicklista och på tiden de laddades ned, rör inga andra filer där). Behöver du åtkomst till den mappen, be om den en gång. Skapa kursmappens struktur (se steg 4), lägg originalen i `_original/` sorterade efter rubrikerna i klicklistan, och säg kort vad som kom med och vad som saknas. I läge B och C: se efter vilka filer som kom med och säg vad som saknas. Gå sedan direkt vidare till steg 4 utan att vänta på ett nytt svar.

Text som står direkt på sidorna (kursplan, schema, uppgiftsbeskrivningar) behöver inte laddas ned. Spara den själv som Markdown bland kursens filer.

Läs ut de **examinerande momenten** och deras datum själv ur kursplanen och uppgifterna (till exempel skriftlig tenta, hemtenta eller essä, inlämningsuppgift, presentation, muntlig tenta, laboration). Har prompten en rad "Examinerande moment", jämför med den. Bekräfta i en mening.

## Steg 4: Skriv om till Markdown (medan användaren gör annat)

I läge A och B: säg att det här tar en stund, ofta under en halvtimme, att hen inte behöver vara med och att det kan ta mycket av användningen just nu. I läge C är användaren med: säg att du skriver en fil i taget, att hen laddar ned den och skriver "fortsätt", och att ni tar vid där ni var om gränsen tar slut. Finns bara kursplan och schema går det på någon minut i alla lägen.

Gör sedan som i avsnittet "Kursprojekt som i guiden" i https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md, punkt 3 till 7 och 9 (i punkt 3 gäller: fråga bara om du inte hittar rätt kurs, annars säg vilken du valde): bara den här kursens material, ett fast skelett av mappar, tentaindex om det finns gamla tentor, märk det du själv lägger till, en `CLAUDE.md` i kursmappen, och en struktur som följer de examinerande momenten. Kan du starta subagenter, dela upp arbetet på dem så att det går parallellt, till exempel en för tentorna och tentaindexet, en för boken och formelsamlingen och en för föreläsningar och övningar. Ge dem den billigaste modell som klarar uppgiften utan att resultatet blir sämre: en enkel modell räcker för att skriva av text, en starkare behövs för formler, inskannade lösningar och tentaindexet. Läs igenom deras resultat innan du går vidare.

Skelettet är detsamma i läge A och B. I läge C blir varje mapp i stället en samlad fil (steg 2), och det som annars står i `CLAUDE.md` står överst i `00_oversikt.md`.

## Steg 5: Instruktionerna och nästa chatt (en minut)

Skriv projektinstruktionerna i ett kodblock och be användaren klistra in dem där projektets instruktioner ligger i hens app. I läge B kan du i stället fråga om du ska lägga in dem, och göra det när hen har sagt ja. Kan du inte det från tråden, be koordinatorn göra det eller låt användaren klistra in dem under Project settings > General > Project instructions. De ska vara korta och kartlägga, inte bestämma hur hen ska plugga: vad kursen är, momenten och datumen, vilken mapp som är kursens och vad varje undermapp innehåller (i läge C: vilka filer som ligger i projektets kontext och vad var och en innehåller), att `CLAUDE.md` eller översikten läses först, att svar följer kursens bok och beteckningar, och att Claude inte skriver inlämningar åt användaren. Lägg till en rad om att instruktionerna justeras när något skaver.

Avsluta med:

1. en kort sammanfattning av vad som finns (en mening per undermapp eller fil), i läge A att mappen ligger i projektets Context (kontrollera det), och i läge C vilka filer som ska läggas i projektets kontext innan hen börjar plugga. Är något kvar i läge C: säg hur många filer, och ge en kort prompt för nästa omgång i en ny chatt,
2. en prompt för första pluggchatten, i ett kodblock, utifrån det moment som ligger närmast i tid, till exempel "Gå igenom tentaindexet och föreslå vad jag ska börja med inför tentan den 14 januari." Säg att den klistras in i en ny chatt i samma projekt, eller i projektets samtal i läge B,
3. en mening om hur kursen fylls på: hen skriver "det finns nya filer i kursen" när något nytt har publicerats,
4. bara i läge A: en mening om att mappen nås när datorn är på med Claude-appen öppen, och att du kan lägga de viktigaste Markdown-filerna i projektets kontext också om hen vill plugga på mobilen,
5. en mening om att samma prompt från guiden fungerar för nästa kurs, och en länk till sidan: https://solsidan21.github.io/AI_workflow_guide_svenska/kursprojekt/
6. en mening om att Claude kan göra en veckoplan för kursen, på en betald plan varje söndag av sig själv. Hen säger bara "gör en veckoplan" i en chatt i projektet. Det är ett erbjudande: fråga inte, vänta inte på svar och sätt inte upp något nu.
7. bara om användaren redan har andra kurser, till exempel för att du ser andra kursmappar bredvid den här eller för att hen har nämnt andra kursprojekt: en mening om att kurserna kan dela ett second brain med hens profil och terminens datum, så att hen slipper säga samma sak i varje kurs och Claude ser hela terminen, och att den lätta versionen tar några minuter med prompten under "Har du flera kurser?" på https://solsidan21.github.io/AI_workflow_guide_svenska/kursprojekt/#har-du-flera-kurser. Det är ett erbjudande. Fråga inte och vänta inte på svar. Är det här användarens första kurs, nämn det inte.

Mer behövs inte. Vill användaren veta mer om hur det kan växa senare, hänvisa till https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/.

## När det kommer nytt material

Skriver användaren senare att det finns nya filer i kursen, gör bara det som är nytt: hitta eller be om de nya filerna på samma sätt som i steg 3, skriv om dem, lägg dem på rätt plats och uppdatera översikten. Läs inte om hela kursen. I läge C ger du en ny version av den samlade filen och ber användaren ta bort den gamla ur projektets kontext. Skriv in i kursens `CLAUDE.md`, eller i översikten i läge C, att det går till så här, så att nästa chatt vet det utan den här filen.

## Veckoplan (valfri, bara när användaren ber om den)

Det här är inte en del av snabbspåret. Gör det först när användaren ber om en veckoplan, i set-upen eller i en senare chatt i projektet. Det tar ett par minuter.

En schemalagd uppgift som körs varje söndag kväll och läser kursens filer:

- **Läser** kursens `CLAUDE.md` eller översikt, schemat, de examinerande momenten med datum och, om användaren har kopplat sin kalender, veckans händelser.
- **Skriver** `veckoplan.md` bland kursens filer: vad som händer i kursen i veckan, vad som är nästa moment och hur många dagar det är dit, och förslag på vad som pluggas vilka dagar. Den skriver bara i den filen och ändrar inget annat.
- **Väntar på användaren:** planen är ett förslag som användaren ändrar fritt. Nästa söndag läser uppgiften först förra veckans plan, med användarens ändringar, och skriver sedan en ny.

Sätt upp den efter läget i steg 2:

- **A:** skapa uppgiften under Scheduled i sidomenyn i Claude-appen på datorn, välj kursmappen som mapp och skriv instruktionen ovan med kursens namn. Säg att den bara körs när datorn är vaken och Claude-appen på datorn är öppen.
- **B:** be om uppgiften i projektets samtal. Den körs i molnet, även när datorn är av, och läser projektets filer.
- **C på gratisplanen:** där finns inga schemalagda uppgifter. Ge i stället en kort prompt som hen klistrar in i en ny chatt på söndagen.
- **C på en betald plan:** skapa uppgiften under Scheduled utan att välja någon mapp. Den körs i molnet, även när datorn är av. Kontrollera att den läser projektets filer, och ge annars prompten för söndagen. Planen kommer som ett svar i stället för en fil.

Säg att en schemalagd uppgift syns under Scheduled, där den kan pausas eller tas bort. Kontrollera reglerna i "Läget"-rutan i https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/mallar/README.md om något inte stämmer med vad användaren ser.

Har användaren flera kurser blir en plan per kurs fel, eftersom planerna inte vet om varandra. Föreslå i stället en plan för hela veckan där terminens datum ligger, se https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/second-brain.md, och sätt bara upp den om användaren vill.

### Det som också går att koppla

Nämn kort att det här går, när det passar i samtalet. Bygg det inte i set-upen, och kontrollera att källan och kopplingen finns innan du föreslår dem.

- **Kursens kalender.** Lärplattformar som Canvas har ett kalenderflöde (iCal) som studenten själv kan prenumerera på, och schemat i TimeEdit har en prenumerationslänk. Då kommer inlämningar och föreläsningar in i kalendern och veckoplanen utan att användaren skriver av dem.
- **Meddelanden från läraren.** Aviseringsmejl från lärplattformen kan läsas via Gmail-kopplingen och bli rader i studieplanen.
