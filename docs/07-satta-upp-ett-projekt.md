# Kapitel 07 — Sätta upp ett projekt

*Det mesta av nyttan i mitt system kommer från enskilda projekt som är rätt uppsatta. Här är ordningen jag följer: materialet först, sedan förstå arbetet, sist instruktionerna. Med en kurs som exempel, och ett riktigt fall där en hel kurs blev Markdown på en eftermiddag.*

!!! abstract "Kort version"
    - Ordningen: **materialet först**, sedan arbetet, sist instruktionerna. Instruktioner som skrivs innan materialet är strukturerat blir inaktuella direkt.
    - Mer material ger inte automatiskt bättre svar. Navigerbart material med regler slår maxat material.
    - Namn och mappar är instruktioner. Samma skelett i varje projekt gör att Claude hittar rätt.
    - PDF:er görs om till Markdown en gång, och originalet behålls orört som källa.
    - Instruktionerna kartlägger i början mer än de bestämmer. Arbetssättet växer fram när du arbetar.
    - Blir ett projekt för stort bryter du ut en del till ett eget projekt, i ett svep.

---

## Ordningen

När jag sätter upp ett nytt projekt, eller hjälper någon annan med det, följer jag samma ordning varje gång.

1. **Skapa projektet och döp det.** Inget mer i det steget: inga instruktioner, inga filer.
2. **Materialet.** Samla originalen, låt Claude analysera dem och skriva om dem till Markdown i en egen mapp. Originalen ändras aldrig. Stora mängder delas gärna upp på flera subagenter som arbetar samtidigt.
3. **Förstå arbetet.** Vad ska göras i projektet, med vem, och vad ska komma ut?
4. **Instruktionerna.** Först nu skrivs projektinstruktionerna, och de kartlägger: vad projektet gäller, var materialet ligger, vad varje mapp innehåller, och hur Claude hanterar det den producerar.
5. **Börja arbeta.** Resten av reglerna kommer under användningen, i varven från [kapitel 05](05-varven.md).

Setup-sessionen på sidan [Kom igång](kom-igang.md) går igenom samma ordning med dig, och projektets egen setup följer den.

## Mer material ger inte automatiskt bättre svar

De flesta som börjar använda AI på allvar gör likadant. De laddar upp filer, skriver några rader instruktioner och lägger till mer material när svaren känns tunna. Det hjälper till en punkt, sedan planar det ut.

Modellen är redan tillräckligt smart för att förstå materialet. Den vet bara inte var den ska titta. Tänk dig en kompetent konsult som får 200 osorterade sidor och fem minuter. Hälften av tiden går åt till att sortera i stället för att tänka.

Två studenter inför en tenta visar skillnaden. Den ena har alla utskrivna föreläsningar och hela kursboken i en hög. Den andra har en pärm med flikar, en sammanfattning per kapitel och en innehållsförteckning. De har samma information, men den andra hittar svaret på tio sekunder.

Det jag har lärt mig sammanfattas så här: navigerbar kontext tillsammans med regler slår maxad kontext. Man gör inte modellen smartare. Man låter den använda det den kan.

## Namn och mappar är instruktioner

När Claude arbetar i en mapp ser den inte bara filernas innehåll. Den ser också filnamn, mappnamn och hur allt hänger ihop. Det är kontext som jag inte behöver skriva i någon prompt.

Jämför `07_fulltext/kap_13/13.5.md` med `dokument/fil3.pdf`. Det första säger vad filen är, vilket kapitel och vilket avsnitt. Det andra tvingar mig att förklara allt, varje gång.

Några vanor som gör skillnad för mig:

- Beskrivande namn. Skulle en kurskamrat förstå vad filen innehåller utifrån namnet?
- En logisk hierarki. Bryt ut undermappar när en mapp får fler än tio till femton filer.
- Samma mönster överallt, till exempel små bokstäver med bindestreck och datum som ÅÅÅÅ-MM-DD.
- Material jag fått, material jag gjort och färdiga leveranser i separata mappar, så att jag alltid kan gå tillbaka till originalet.
- En kort README i mappar där det inte är självklart vad som ligger.

Jag skapar inte det här för hand. Jag beskriver vad jag behöver, och Claude bygger strukturen åt mig, antingen i Claude-appen på datorn med en lokal mapp eller i Claude Code. Det jag själv behöver förstå är varför strukturen ser ut som den gör, så att jag kan styra.

## Exempel: en kursmapp

Så här ser skelettet ut i mitt repo för en av mattekurserna. Alla mina kurser har samma upplägg. Jag har valt att publicera kursrepona, så du kan titta på det i det [offentliga repot för Flervariabelanalys](https://github.com/Solsidan21/Flervariabelanalys_ht26).

```
flervariabelanalys/
├── CLAUDE.md
├── 00_index/            översikt och uppgiftsindex
├── 01_kursmaterial/     kursplan, kapitelguide
├── 02_forelasningar/
├── 04_studieplan/       veckoplan
├── 05_tentor/           gamla tentor och lösningsförslag
├── 06_bokinnehall/      en sammanfattning per kapitel
├── 07_fulltext/         boken som Markdown, en fil per avsnitt
└── scripts/             skript som bygger index och kontrollerar täckning
```

Numreringen gör att mapparna hamnar i samma ordning överallt, och jag ser direkt var något ska ligga. Samma skelett i varje kurs betyder att Claude hittar rätt även i en kurs jag precis har startat. På jobbet vore motsvarigheten en mapp per kund eller per projekt med samma fasta delar.

## Från PDF till Markdown

Kursmaterial kommer oftast som PDF, och det är ett av de sämre formaten att ge en modell. En PDF är tung att läsa in, tabeller och formler tolkas ofta fel, och samma pris betalas varje gång filen används.

??? begrepp "Begrepp: Token"
    --8<-- "token.md"

    [Se alla begrepp i ordlistan](ordlista.md#token)

Det jag gör är att bearbeta dokumentet en gång och spara resultatet som Markdown.

??? begrepp "Begrepp: Markdown"
    --8<-- "markdown.md"

    [Se alla begrepp i ordlistan](ordlista.md#markdown)

Mitt flöde har fyra steg:

1. Samla. Originalen läggs i en lokal mapp. PDF:en behåller jag alltid, den är källan.
2. Extrahera. Jag ber Claude läsa PDF:en och skriva den som Markdown, uppdelad i filer som följer materialets egen struktur. Det fungerar i Claude-appen på datorn med mappen kopplad och i Claude Code.
3. Publicera. Jag lägger mappen i ett Git-repo och skickar det till GitHub. Det är mitt val, eftersom jag vill kunna visa kursmaterialet och nå det från flera verktyg. Det är inget krav. Markdown-filerna fungerar lika bra kvar i den lokala mappen.
4. Koppla. Jag lägger till repot i projektets kontext i kursens Claude-projekt, så att det följer med när repot ändras. Arbetar man bara i en lokal mapp behövs inte det här steget, Claude läser filerna direkt.

??? begrepp "Begrepp: GitHub"
    --8<-- "github.md"

    [Se alla begrepp i ordlistan](ordlista.md#github)

Skillnaden märks tydligt. Hela kursboken som PDF kostar tusentals tokens för varje inläsning och modellen får leta själv. Som Markdown, en fil per avsnitt, läser den precis det avsnitt som frågan gäller och kostar en bråkdel. Dessutom går det att länka rakt in i texten. Hos mig har varje definition och övning en egen rubrik, så att jag kan peka på ett exakt ställe. Hur jag använder det för att lära mig tar jag upp i [kapitel 10](10-individanpassad-inlarning.md).

Extraktionen är den del som är lätt att göra slarvigt. Min regel är att ingen definition eller sats får saknas, och jag har skript som kontrollerar täckningen. En tidig lärdom var att sidgränser kan tappa innehåll, så texten delas efter avsnitt och inte efter sida.

När jag till slut behöver ett Word-dokument eller en PDF arbetar jag i Markdown hela vägen och ber Claude konvertera i sista steget, till exempel med verktyget pandoc. Arbetsformatet och leveransformatet behöver inte vara samma.

## En ny kurs på en eftermiddag

Det senaste exemplet är Matematiska metoder, en kurs där jag skulle skriva omtenta två dagar senare. Hela kursen blev en mapp med Markdown samma eftermiddag, och det mesta jag lärde mig gäller vilket material som helst.

**Materialet hämtar jag, inte ett skript.** Kursens sidor, filer och gamla tentor ligger bakom inloggning i Canvas, universitetets lärplattform. Ett skript som hämtar allt via Canvas API kräver en åtkomstnyckel som jag inte kan skapa på mitt konto. I stället för att låta Claude leta vägar runt det har jag en regel i projektets minne: Claude säger exakt vad jag ska ladda ned, och jag lägger det i Hämtade filer. Den här gången kunde Claude hämta kursens sidor och filer i den inbyggda webbläsaren i Claude-appen, där jag redan var inloggad. Kursboken och de gamla tentorna låg redan i Hämtade filer.

**En överlämning när något avbryts.** Första försöket avbröts mitt i ett kommando. Claude skrev då en kort överlämning: vad som var hämtat, var allt låg, var det avbröts och hur resten var tänkt. Nästa tråd började med att läsa den och kontrollera vad som redan fanns, i stället för att börja om.

**Sju subagenter samtidigt.** Claude arbetade på min dator, i mappen Plugg, och delade omvandlingen till Markdown på sju subagenter som arbetade parallellt: tentorna med lösningar, kursboken med formelsamlingen och Canvas-modulerna med övningsproblemen. Lösningarna i de äldsta tentorna är inskannade och lästes som bilder. Från start till commit tog det drygt tjugo minuter. Resultatet blev kursboken i tolv kapitel, formelsamlingen, 30 moduler med 185 övningsproblem och lösningar, och 28 tentor från 2016 till 2026 med lösningar. Till det kom ett tentaindex med ämnet för varje uppgift och hur ofta ämnena återkommer.

??? begrepp "Begrepp: Subagent"
    --8<-- "subagent.md"

    [Se alla begrepp i ordlistan](ordlista.md#subagent)

**Det jag behövde säga.** Att bara tentor i just den här kursen skulle med, och att Claude skulle gå på kursnamn och kurskod med tanke på att koden kan ha ändrats genom åren. Kurser med nästan samma namn på högre nivå är andra kurser. Ett arkiv med tentor från många kurser skulle lämnas orört, eftersom mina andra kurser behöver det.

**Claude märker det den har gjort själv.** Där facit saknades, för en omtenta och för 40 övningsproblem som bara hade videolösning, räknade Claude fram egna lösningar och märkte dem "Kommentar (Claude)". Fel i boken och i lösningarna kommenterades i filerna. Då ser jag vad som är kursens och vad som är Claudes.

**Instruktionerna kartlägger, de bestämmer inte arbetssättet.** Första versionen av projektinstruktionerna hade ett arbetssätt för plugget. Jag strök det. Hur jag ska plugga kursen vill jag komma fram till inne i kursprojektet, inte bestämma innan jag har börjat. Instruktionerna förklarar nu vad projektet gäller, var materialet ligger och vad varje mapp innehåller. För hur jag lär mig pekar de på ett ark om mig, på en viss flik och de kolumner som handlar om lärande, i stället för att kopiera in en beskrivning. Arket ändras när jag ändras, så projektet hänger med. Det som bara gäller den här kursen läggs till under pekaren när det dyker upp. Sist står reglerna för kursens lägesrapport: vilken rad i fliken Plugg som är kursens och att passen loggas i Plugglogg.

**Ett repo med en mapp per kurs.** Tanken var först ett eget repo för kursen, som för mina tidigare kurser. Men i det nya projektformatet kunde jag bara länka ett repo till projektet, och inte välja en undermapp. Därför ligger nu alla mina kurser som mappar i repot Plugg, och kursprojektet länkar hela repot. Instruktionerna håller projektet till kursens mapp. Mapparna för Flervariabelanalys och Linjär algebra läses bara när jag hänvisar till dem eller när det behövs för att förstå mitt resonemang, eftersom mycket i kursen bygger på dem. Svaren ska ändå följa den här kursens bok och beteckningar, eftersom det är så tentan rättas. Kursernas gamla git-historik flyttades till en egen mapp på datorn i stället för att raderas, och grupparbeten med egna repon hölls utanför.

**Behövs GitHub?** Inte för det här. Det viktiga är att projektet når filerna, och kopplar jag kursmappen på datorn till Claude-appen läser Claude samma filer som i repot, PDF:erna inräknade. Det enda ett repo tillför är att jag kan plugga från mobilen eller en annan dator utan att min dator är igång. När jag tittar på hur jag faktiskt pluggar behövs inte det: jag sitter alltid vid datorn, och när jag fotograferar mina uträkningar med mobilen har jag ändå Claude uppe på datorn. Att mina kurser ligger på GitHub beror mest på hur upplägget växte fram, inte på att det krävs. Vill du ha ett kursprojekt som mitt, säg det i [setup-sessionen](kom-igang.md), så utgår den från en mapp på datorn och nämner GitHub bara om du vill nå materialet utan datorn.

**Spärren för det som inte går att ångra.** Att skapa ett nytt repo, flytta kursernas git-mappar och pusha stoppades av behörighetsspärren tills jag själv gav ett uttryckligt ok i tråden, och repot fick jag skapa själv. Det kostar några sekunder, och jag tycker att avvägningen är rätt: det som inte går att ta tillbaka ska jag ha sagt ja till.

## Ett projekt per område

Varje kurs har ett eget projekt i Claude-appen med repot Plugg i projektets kontext. Projektinstruktionerna säger vilken mapp som är kursens, kartlägger vad som ligger var och pekar på kursens CLAUDE.md. Instruktionerna är det första Claude läser i varje chatt, så det viktigaste står där utan att Claude först behöver gå igenom hela filträdet.

Att jag har ett projekt per område och inte ett stort för allt har två skäl. Kontexten blir ren, så Claude blandar inte ihop reglerna för en kurs med en annans. Och varje projekt kan få just de regler som passar området. En kurs där matematisk kommunikation examineras behöver andra instruktioner än en kurs som bygger på modeller och begreppsdistinktioner.

Utöver kursprojekten har jag ett second brain och en förvaltare, som [kapitel 04](04-hur-systemet-vaxer.md) beskriver. De behövs inte för att ett enskilt projekt ska fungera.

## När ett projekt blir för stort

Ett projekt som fungerar drar till sig mer. Till slut gör det flera saker, instruktionerna blir långa och minnet blandar områden. Då är det dags att bryta ut en del till ett eget projekt.

Det jag har lärt mig är att göra det i ett svep, samma dag. Det gamla projektet skriver en överlämning: vad området gäller, vilket material som hör dit, vad som är bestämt och vad som pågår. Det nya projektet skapas bara med ett namn, och den första chatten där startas med en prompt som pekar på överlämningen, i stället för att instruktionerna skrivs i förväg. Det nya projektet sätter upp sig självt utifrån överlämningen, och sist städas det gamla: det som flyttat tas bort därifrån och ersätts med en pekare. Hos mig är metoden en skill, så att den går likadant varje gång.

## Hur du kommer igång

Om jag började om i dag skulle jag göra så här. Först en vanlig chatt där jag beskriver vad jag arbetar med och vad jag vill kunna göra, och ber om förslag på en mappstruktur, en första CLAUDE.md och kanske en skill. Sedan en tom mapp där Claude får bygga det, antingen i Claude-appen på datorn med mappen kopplad eller i Claude Code. Har man redan ett projekt i appen kan förslaget lika gärna bli projektinstruktioner och material i projektets kontext. Därefter lägger jag in dokumenten, ber Claude göra Markdown av dem och bygger ut över tid. När jag märker att jag förklarar samma sak två gånger är det för mig ett tecken på att regeln ska in i en regelfil eller en skill.

Strukturen behöver inte vara perfekt från början. Den ska vara tillräckligt tydlig för att Claude ska hitta rätt, och den blir bättre medan den används. I repots [`templates/`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/)-mapp finns mallar för olika roller som går att ge Claude som utgångspunkt.

Struktur är det som gjorde att min vanliga prenumeration började fungera som ett eget upplägg. Nästa steg är att se hur flera sådana mappar och projekt hänger ihop.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i projektet du vill sätta upp eller se över.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/07-satta-upp-ett-projekt.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Fråga vad projektet ska användas till och hur mitt material ser ut i dag.
    Hjälp mig sedan att strukturera materialet till Markdown i en egen mapp innan vi skriver några instruktioner. Originalfilerna ska inte ändras.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 08: Ett arbete från start till slut](08-ett-arbete-fran-start-till-slut.md)
