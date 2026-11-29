# Kapitel 06 — Hjärnan

> *Ett centralt projekt som håller koll på helheten, så att jag slipper hålla allt i huvudet. Det här kapitlet visar hur min är uppbyggd och vilka regler som gör att jag kan lita på den.*

!!! abstract "Kort version"
    - Du behöver ingen Hjärna. Grunden är projekten. Hjärnan är något jag byggde när jag själv behövde det, och det här kapitlet är ett exempel.
    - Hjärnan är mitt centrala projekt som överblickar vardagen, så att jag slipper hålla allt i huvudet.
    - Kärnan är en att göra-lista i ett kalkylark, med en rad per sak, ett område för varje rad och en prioriteringsordning mellan områdena.
    - Hjärnan arbetar utifrån mina andra områden. Den läser kursprojektens lägesrapporter men ändrar aldrig i dem.
    - Ett morgonbrev och en eftermiddagskoll gör att viktiga saker kommer till mig, och regeln att aldrig hitta på gör att jag kan lita på det som står i dem.

---

I kapitel 04 beskrev jag hur jag har ett projekt per område. Det ger ren kontext, men för mig lämnade det en fråga öppen: vem ser helheten? Ett kursprojekt vet hur det går i sin kurs, men inte vad som är viktigast just nu när flera saker pockar på uppmärksamhet samtidigt. Jag märkte att det var jag som höll ihop allt i huvudet, och att saker föll bort.

Den uppgiften har jag gett åt ett eget projekt som jag kallar Hjärnan. Namnet är en halv skämtsamhet, men beskrivningen stämmer: det är ett ställe som minns och överblickar, så att jag inte behöver göra det.

Mitt exempel är hur jag som student organiserar min vardag. Samma konstruktion skulle kunna passa ett jobb med många parallella spår, ett företag eller vilken period som helst där flera saker konkurrerar om tid. Men det är inget steg alla behöver ta.

## Vad projektet är

Hjärnan är ett vanligt Claude-projekt. Det som gör det till något särskilt är instruktionerna och vilka källor det får läsa.

??? begrepp "Begrepp: Projekt"
    --8<-- "projekt.md"

    [Se alla begrepp i ordlistan](ordlista.md#projekt)

Instruktionerna gör tre saker. De anger en prioritetsordning mellan livsområdena. De talar om var saker finns. Och de beskriver vad Claude ska göra när jag nämner något jag behöver eller vill göra. Jag skriver inget hårt schema, för ett schema som inte överlever första veckan är värre än inget. I stället finns en ordning att luta sig mot när något måste väljas bort: tentor och administration kring studierna först, därefter vardagssysslor, jobb och till sist sådant som är roligt.

## Listan

Hjärnans kärna är en att göra-lista. Hos mig är det fliken Att göra i Google-arket Hjärnan, med en rad per sak och kolumner för område, vad det är, när det lades till, när jag vill bli påmind, status, när det blev klart och en kommentar. Områdena motsvarar de delar jag faktiskt delar upp mitt liv i: plugg, vardag, jobb och kul. Någon annans blir säkert andra. För mig spelar antalet mindre roll än att varje sak har ett självklart hem.

Från början var listan ett vanligt dokument med en rubrik per område. Varför jag bytte till ett ark, och varför det blev ett ark och inte en fil på GitHub, står i [kapitel 04](04-arkitekturen.md#arket-dar-lagesrapporterna-ligger). Kort sagt är ett ark både billigare för Claude att läsa och lättare för mig att överblicka.

Reglerna för hur listan används står i projektinstruktionerna. De är korta och ger mig mycket:

1. När jag nämner något jag vill göra läser Claude först listan.
2. Finns det redan där, utgår Claude från att jag vill ha hjälp med det nu och sätter igång.
3. Finns det inte, läggs en ny rad in med rätt område, dagens datum och status Öppen, utan att Claude frågar. Därefter frågar Claude kort om vi ska göra det nu eller senare.
4. Om det blir senare och saken har en fast tid hamnar den i kalendern. Annars får den ett påminnelsedatum, som standard i morgon, och fångas upp av nästa morgonbrev.
5. När något är klart sätts status till Klar med datum, gärna med en kort kommentar. Rader tas aldrig bort.

Det viktiga är punkt 3. Att behöva avgöra var en sak ska stå, och sedan formulera den, är exakt det som gör att man skjuter upp att skriva ned den. Om Claude gör det direkt kostar det mig ingenting att fånga en tanke. Jag vill inte heller behöva förklara mer än nödvändigt, så Claude väljer område själv och skriver kort.

Att påminnelsen som standard blir nästa dag är medvetet. Säger jag "senare" utan datum är risken stor att det blir aldrig. En påminnelse i morgon gör att saken kommer tillbaka i nästa morgonbrev, och vill jag något annat säger jag till, till exempel "efter tentan".

## Kursrader som läses men aldrig ändras

Förutom listan läser Hjärnan en rad per kurs i fliken Plugg och loggraderna i fliken Plugglogg. Det är kursprojektens lägesrapporter, och de skrivs bara av kursprojekten.

Hjärnan är ett exempel på det jag i kapitel 04 kallar att [dela resultat, inte innehåll](04-arkitekturen.md#dela-resultat-inte-innehall). Kursprojekten arbetar *på* sina kurser, med hela studieplanen och allt material. Hjärnan arbetar *utifrån* dem. Den behöver veta hur nära nästa examination är, hur många timmar som är kvar och vad jag har markerat som osäkert, men inte hur en viss uppgift löses. Det räcker för att föreslå vad som är rimligt att göra en viss dag, utan att jag behöver sammanfatta något.

Här gäller [en skrivare per dokument](04-arkitekturen.md#principen-en-skrivare-per-dokument-manga-lasare) utan undantag: Hjärnan läser raderna och ändrar aldrig i dem. Det kan kännas krångligt att inte låta den rätta ett uppenbart fel. Men om Hjärnan skrev i kursraderna skulle kursprojekten och Hjärnan kunna ha olika bilder av samma kurs, och då vet jag inte längre vilken jag ska tro. När Hjärnan ser något som inte stämmer säger den det till mig, och jag tar det med kursprojektet.

Varje rad har ett datum, och det har visat sig behövas. Utan datum skulle morgonbrevet kunna skriva ut läget i en kurs som om det vore i dag, fast raden är två veckor gammal för att jag inte har öppnat kursprojektet. Med datum kan brevet säga att raden inte har uppdaterats. Det löser inte att rapporten blir gammal, vilket är en av de [öppna frågorna](04-arkitekturen.md#oppna-fragor) i kapitel 04, men jag ser åtminstone när den är det.

## Morgonbrev och eftermiddagskoll

De två schemalagda uppgifterna som läser listan och kursraderna är det som gör att Hjärnan märks i vardagen. Jag behöver inte öppna något, utan informationen kommer till mig. Båda körs i molnet, så de går även när datorn är avstängd. De når arket, kalendern och mitt Claude-konto, men inte filerna på datorn, och det behöver de inte heller.

??? begrepp "Begrepp: Schemalagd uppgift"
    --8<-- "schemalagd-uppgift.md"

    [Se alla begrepp i ordlistan](ordlista.md#schemalagd-uppgift)

Morgonbrevet kommer tidigt varje dag. Det läser listan, kursraderna och kalendern och skriver en sammanfattning av dagen. Ju närmare en examination, desto tydligare blir förslagen om hur mycket plugg dagen kräver. Brevet kan också hämta en nyhet eller en idé utifrån mina intressen, men bara som krydda.

Eftermiddagskollen är kortare. Den tittar på vad som har markerats som klart under dagen, på loggraderna från kurserna och på resten av kvällens kalender, och skickar ett kort, uppmuntrande meddelande. Poängen är att det ska märkas när något har gått bra, och att jag ska få en lugn bild av hur resten av dagen ser ut.

Ingen av dem ändrar något i källorna. De läser och skriver ett meddelande, och det är allt. En uppgift som körs utan att jag ser den ska ha så litet utrymme att göra fel som möjligt.

## Brevet som en text, inte en lista

Morgonbrevet är skrivet som ett brev. Det beror på något jag lärde mig tidigt: en punktlista med dagens uppgifter känns som en order, och jag börjar undvika den. Ett brev i löpande text, där förslagen formuleras som "du skulle kunna", känns som hjälp.

Några av de val jag gjort i utformningen:

- Nyheter och idéer sprids ut mellan de delar som handlar om arbete, så att brevet inte blir en lång arbetslista med en bilaga.
- Förslag är förslag. Brevet talar om vad som vore klokt, men bestämmer ingenting.
- Brevet håller en vänlig men saklig ton. Det ska inte peppa, och det ska inte skuldbelägga om något blivit liggande.

??? begrepp "Begrepp: Prompt"
    --8<-- "prompt.md"

    [Se alla begrepp i ordlistan](ordlista.md#prompt)

Brevet slutar alltid med en färdig prompt i ett kodblock. Den innehåller det första jag skulle vilja be Hjärnan om den dagen, till exempel att gå igenom en viss sak eller sätta igång med dagens viktigaste pass. Jag kopierar den, klistrar in den i Hjärnan och är igång på några sekunder. Det tar bort det besvärligaste ögonblicket i en arbetsdag, nämligen att sitta framför en tom ruta och inte veta var man ska börja.

## Regeln "hitta aldrig på"

Alla mina schemalagda uppgifter har en gemensam regel i sina instruktioner: hitta aldrig på. Något får bara påstås om det syns i källorna. Om en uppgift inte finns i listan nämns den inte som klar. Om en kursrad inte uppdaterats skriver brevet att det inte uppdaterats, och gissar inte vad som kan ha hänt.

Regeln kan verka självklar, men den är nödvändig av en särskild anledning. När en uppgift körs utan att jag tittar på kan jag inte fånga ett påhitt i stunden. Och ett morgonbrev som ibland ljuger om läget är värre än inget brev, eftersom jag då måste kontrollera allt som står i det. Förtroendet för hela upplägget hänger på att texten går att lita på utan kontroll.

I praktiken innebär regeln att varje påstående i ett brev ska kunna kopplas till en rad i en källa. Saknas underlag skriver uppgiften det rakt ut, och föreslår hellre att jag kollar än att den fyller i luckan.

## Så växte min fram

Du behöver inte kopiera mitt upplägg, och du behöver ingen Hjärna för att komma igång. Grunden är projekten. Ett projekt som håller koll på helheten blev värt det för mig först när jag hade flera projekt och det var vardagen i sig som behövde ordning. Den fråga jag hade nytta av att ställa först var vad jag ville åstadkomma: vad ska det hålla koll på, vem ska läsa det och när? Setup-sessionen på sidan [Kom igång](kom-igang.md) kan hjälpa dig att tänka igenom det om du vill.

Min Hjärna växte fram ungefär så här:

1. Först ett projekt och en att göra-lista för de områden jag faktiskt hade. Listan var ett dokument från början och blev ett kalkylark i Drive senare. Jag började med fyra områden.
2. Sedan projektinstruktioner med en prioritetsordning, var saker finns och reglerna för hur listan används.
3. En tid med bara listan, där jag justerade områdena efter vad som kändes fel.
4. När det var plugget som tog mest tid fick kursprojekten skriva en kort lägesrapport till arket, en rad per kurs, med en tydlig regel om att bara kursprojektet skriver sin rad.
5. Sist morgonbrevet, när det fanns något att sammanfatta. Det var en uppgift som bara läste, och regeln om att aldrig hitta på fanns med från första dagen.

Det hade gått att stanna efter första steget. Redan ett projekt med en lista och några tydliga regler ersätter mycket av det som annars bor i huvudet eller på lösa lappar.

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [setup-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/06-hjarnan.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Titta på mina projektinstruktioner och min att göra-lista om jag har en. Fråga vad som inte fungerar och vad jag oftast glömmer eller tappar bort.
    Hjälp mig sedan att justera områdena och reglerna, eller att ta ett nästa steg om jag är redo för det. Påminn mig om att jag inte behöver ett centralt projekt om projekten räcker.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 07: Att bygga vidare på](07-bygga-vidare.md)
