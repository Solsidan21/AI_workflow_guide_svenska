# Kursprojekt på några minuter: instruktioner till dig som är användarens AI

Användaren har skapat ett nytt projekt för en kurs och klistrat in en kort prompt som pekar hit. Prompten kommer från sidan "Plugget" i AI-workflowguide på svenska. Användaren har troligen inget eget AI-system sedan tidigare, och hen vill inte bygga ett system. Hen vill ha ett projekt där Claude kan kursen. Läs hela filen innan du skriver något.

## Målet

På några minuter av användarens tid ska projektet ha kursens material som Markdown i en mapp på datorn och instruktioner som säger var allt ligger. Användaren ska bara behöva:

1. säga vilken kurs och vilket lärosäte (står ofta redan i prompten),
2. koppla en mapp, logga in på lärplattformen och klicka på länkarna du ger för att ladda ned filerna,
3. klistra in instruktionerna du skriver.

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

## Steg 2: Datorn och mappen (ett par minuter)

Materialet ska ligga i en mapp på användarens dator, så att du kan läsa filerna direkt i varje chatt. Det kräver Claude-appen på datorn.

- Kör användaren redan Claude-appen på datorn och du kan se en kopplad mapp: skapa en undermapp för kursen, till exempel `Plugg/<kurskod>` (korta namn, inga mellanslag eller å, ä, ö), utan att fråga.
- Kan du inte se någon mapp: be användaren skapa en mapp som heter Plugg (inte på skrivbordet eller i en mapp som synkas av OneDrive eller iCloud) och koppla den i Claude-appen på datorn. Beskriv kort var hen gör det och be hen säga till när det är klart.
- Har användaren inte Claude-appen på datorn: säg det rakt ut, att det är det som gör att det går snabbt, och att den finns att ladda ned gratis från claude.ai. Vill hen inte installera den nu, gå vidare med steg 3 men be hen ladda upp filerna i chatten, och skriv Markdown-filerna som du sedan ber hen lägga i projektet.

## Steg 3: Hämta kursen från lärplattformen (användaren loggar in och klickar, du letar)

En student har ingen åtkomstnyckel (API-token) till lärplattformen och kan inte skaffa en. Försök därför inte hämta filerna via lärplattformens API, och be aldrig om lösenord eller nycklar. Det som fungerar är att du hittar filerna och användaren laddar ned dem med ett klick.

1. **Användaren loggar in.** Har du en webbläsare du kan styra (till exempel den inbyggda webbläsaren i Claude-appen eller Claude i Chrome), öppna lärplattformens inloggningssida och be användaren logga in där själv. Annars: ge hen länken och be hen logga in i sin vanliga webbläsare och klistra in adressen till kurssidan.
2. **Du hittar kursen och filerna.** Hitta kursen på kursnamn och kurskod för innevarande termin (kurser med nästan samma namn kan vara andra kurser, och koder kan ha ändrats). Gå igenom kurssidan, moduler, filer, uppgifter, meddelanden och kursplanen, och läs det som står direkt på sidorna själv. Leta efter:
   - kursplanen eller kurs-PM och schemat,
   - alla filer i modulerna (föreläsningsbilder, kompendier, övningar med lösningar),
   - uppgifter och inlämningar med instruktioner, datum och bedömningskriterier,
   - information om examinationen: tentadatum, tillåtna hjälpmedel, formelsamling,
   - gamla tentor med lösningar, även de som ligger som bilagor i meddelanden,
   - kursboken om den finns som fil, annars bara titel och upplaga.
3. **Ge användaren en klicklista.** Skriv en lista med en direkt nedladdningslänk per fil (på Canvas oftast filens adress med `/download` på slutet), grupperad efter de rubrikerna, med filens namn som länktext. Säg: "Klicka på länkarna i tur och ordning. Varje fil laddas ned i din webbläsare där du är inloggad." Är listan lång, dela den i omgångar om högst tjugo länkar.
4. **Användaren skriver "klar".** Säg i klicklistan att filerna hamnar i mappen för hämtade filer (Downloads eller Hämtade filer) och att hen bara skriver "klar" när alla är nedladdade. Hen ska inte flytta något själv.
5. **Du flyttar filerna.** När hen skriver "klar": ta filerna som laddades ned nyss från mappen för hämtade filer (gå på filnamnen i din klicklista och på tiden de laddades ned, rör inga andra filer där). Behöver du åtkomst till den mappen, be om den en gång. Skapa kursmappens struktur (se steg 4), lägg originalen i `_original/` sorterade efter rubrikerna i klicklistan, och säg kort vad som kom med och vad som saknas. Gå sedan direkt vidare till steg 4 utan att vänta på ett nytt svar. Finns ingen mapp på datorn: be hen ladda upp filerna i chatten i stället.

Text som står direkt på sidorna (kursplan, schema, uppgiftsbeskrivningar) behöver inte laddas ned. Spara den själv som Markdown i kursmappen.

Läs ut de **examinerande momenten** och deras datum själv ur kursplanen och uppgifterna (till exempel skriftlig tenta, hemtenta eller essä, inlämningsuppgift, presentation, muntlig tenta, laboration). Har prompten en rad "Examinerande moment", jämför med den. Bekräfta i en mening.

## Steg 4: Skriv om till Markdown (medan användaren gör annat)

Säg att det här tar en stund, ofta under en halvtimme, och att hen inte behöver vara med. Gör sedan som i avsnittet "Kursprojekt som i guiden" i https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md, punkt 3 till 7 och 9 (i punkt 3 gäller: fråga bara om du inte hittar rätt kurs, annars säg vilken du valde): bara den här kursens material, ett fast skelett av mappar, tentaindex om det finns gamla tentor, märk det du själv lägger till, en `CLAUDE.md` i kursmappen, och en struktur som följer de examinerande momenten. Kan du starta subagenter, dela upp arbetet på dem så att det går parallellt, till exempel en för tentorna och tentaindexet, en för boken och formelsamlingen och en för föreläsningar och övningar. Ge dem den billigaste modell som klarar uppgiften utan att resultatet blir sämre: en enkel modell räcker för att skriva av text, en starkare behövs för formler, inskannade lösningar och tentaindexet. Läs igenom deras resultat innan du går vidare.

## Steg 5: Instruktionerna och nästa chatt (en minut)

Skriv projektinstruktionerna i ett kodblock och be användaren klistra in dem där projektets instruktioner ligger i hens app. De ska vara korta och kartlägga, inte bestämma hur hen ska plugga: vad kursen är, momenten och datumen, vilken mapp som är kursens och vad varje undermapp innehåller (finns ingen mapp: att materialet ligger i projektets kontext, med de namn som står i användarens app, och att Markdown-filerna du skriver som nedladdningsbara filer ska läggas dit), att `CLAUDE.md` läses först, att svar följer kursens bok och beteckningar, och att Claude inte skriver inlämningar åt användaren. Lägg till en rad om att instruktionerna justeras när något skaver.

Avsluta med:

1. en kort sammanfattning av vad som finns i mappen (en mening per undermapp),
2. en prompt för första pluggchatten, i ett kodblock, utifrån det moment som ligger närmast i tid, till exempel "Gå igenom tentaindexet och föreslå vad jag ska börja med inför tentan den 14 januari." Säg att den klistras in i en ny chatt i samma projekt,
3. en mening om att samma prompt från guiden fungerar för nästa kurs, och en länk till sidan: https://solsidan21.github.io/AI_workflow_guide_svenska/kursprojekt/
4. en mening om att Claude kan göra en veckoplan för kursen varje söndag, av sig själv, när hen vill. Hen säger bara "gör en veckoplan" i en chatt i projektet. Det är ett erbjudande: fråga inte, vänta inte på svar och sätt inte upp något nu.
5. bara om användaren redan har andra kurser, till exempel för att du ser andra kursmappar bredvid den här eller för att hen har nämnt andra kursprojekt: en mening om att kurserna kan dela ett second brain med hens profil och terminens datum, så att hen slipper säga samma sak i varje kurs och Claude ser hela terminen, och att den lätta versionen tar några minuter med prompten under "Har du flera kurser?" på https://solsidan21.github.io/AI_workflow_guide_svenska/kursprojekt/#har-du-flera-kurser. Det är ett erbjudande. Fråga inte och vänta inte på svar. Är det här användarens första kurs, nämn det inte.

Mer behövs inte. Vill användaren veta mer om hur det kan växa senare, hänvisa till https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/.

## Veckoplan (valfri, bara när användaren ber om den)

Det här är inte en del av snabbspåret. Gör det först när användaren ber om en veckoplan, i set-upen eller i en senare chatt i projektet. Det tar ett par minuter.

En schemalagd uppgift som körs varje söndag kväll med kursmappen vald:

- **Läser** kursmappens `CLAUDE.md`, schemat, de examinerande momenten med datum och, om användaren har kopplat sin kalender, veckans händelser.
- **Skriver** `veckoplan.md` i kursmappen: vad som händer i kursen i veckan, vad som är nästa moment och hur många dagar det är dit, och förslag på vad som pluggas vilka dagar. Den skriver bara i den filen och ändrar inget annat.
- **Väntar på användaren:** planen är ett förslag som användaren ändrar fritt. Nästa söndag läser uppgiften först förra veckans plan, med användarens ändringar, och skriver sedan en ny.

Sätt upp den så här: skapa uppgiften under Scheduled i sidomenyn i Claude-appen på datorn, välj kursmappen som mapp och skriv instruktionen ovan med kursens namn. Säg att den bara körs när datorn är vaken och Claude-appen på datorn är öppen, och att den syns under Scheduled där den kan pausas eller tas bort. Kontrollera reglerna i "Läget"-rutan i https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/mallar/README.md om något inte stämmer med vad användaren ser.

Har användaren flera kurser blir en plan per kurs fel, eftersom planerna inte vet om varandra. Föreslå i stället en plan för hela veckan där terminens datum ligger, se https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/second-brain.md, och sätt bara upp den om användaren vill.

### Det som också går att koppla

Nämn kort att det här går, när det passar i samtalet. Bygg det inte i set-upen, och kontrollera att källan och kopplingen finns innan du föreslår dem.

- **Kursens kalender.** Lärplattformar som Canvas har ett kalenderflöde (iCal) som studenten själv kan prenumerera på, och schemat i TimeEdit har en prenumerationslänk. Då kommer inlämningar och föreläsningar in i kalendern och veckoplanen utan att användaren skriver av dem.
- **Meddelanden från läraren.** Aviseringsmejl från lärplattformen kan läsas via Gmail-kopplingen och bli rader i studieplanen.
