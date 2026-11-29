# Kapitel 03 — Struktur som kontext

*Du kan ge en modell hela kursboken och ändå få generiska svar. Skillnaden ligger oftare i hur materialet är ordnat än i hur mycket det är.*

!!! abstract "Kort version"
    - Hur materialet är ordnat spelar ofta större roll än hur mycket material modellen får.
    - Namn och mappar fungerar som instruktioner, så en tydlig mappstruktur ger bättre svar.
    - Dokument i Markdown är lättare för modellen att läsa än PDF:er, så jag gör om mina en gång.
    - En CLAUDE.md eller motsvarande regelfil följer med mappen och styr hur Claude arbetar. I ett projekt i appen fyller projektinstruktionerna samma roll.
    - Regler ligger i lager, från kontot ner till en enskild undermapp.
    - Skills låter mig beskriva en återkommande uppgift en gång och återanvända den.

---

Det här kapitlet handlar om det som för mig gör ett eget upplägg värt att bygga: ordning. Jag använder en kursmapp som exempel, men samma tänk fungerar för en projektmapp på jobbet, en hobby eller en flytt. Där det finns material och återkommande uppgifter lönar sig struktur.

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

Skillnaden märks tydligt. Hela kursboken som PDF kostar tusentals tokens för varje inläsning och modellen får leta själv. Som Markdown, en fil per avsnitt, läser den precis det avsnitt som frågan gäller och kostar en bråkdel. Dessutom går det att länka rakt in i texten. Hos mig har varje definition och övning en egen rubrik, så att jag kan peka på ett exakt ställe. Hur jag använder det för att lära mig tar jag upp i [kapitel 05](05-individanpassad-inlarning.md).

Extraktionen är den del som är lätt att göra slarvigt. Min regel är att ingen definition eller sats får saknas, och jag har skript som kontrollerar täckningen. En tidig lärdom var att sidgränser kan tappa innehåll, så texten delas efter avsnitt och inte efter sida.

När jag till slut behöver ett Word-dokument eller en PDF arbetar jag i Markdown hela vägen och ber Claude konvertera i sista steget, till exempel med verktyget pandoc. Arbetsformatet och leveransformatet behöver inte vara samma.

## CLAUDE.md: reglerna som följer med mappen

En mapp med bra struktur är en bra start, men modellen vet fortfarande inte hur jag vill arbeta. Det är regelfilens uppgift.

??? begrepp "Begrepp: CLAUDE.md"
    --8<-- "claude-md.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-md)

Filen ligger i mappens rot, och Claude skriver den gärna om man beskriver vad mappen är till för. Den läses både av Claude Code och av Claude-appen på datorn när mappen är kopplad. Mina filer har fyra delar: vad mappen är till för, vilka regler som gäller för format och språk, var saker ligger och hur återkommande uppgifter ska göras.

Ett utdrag ur en kursfil kan se ut så här:

```markdown
# CLAUDE.md

## Så här arbetar vi
- Visa fullständiga steg, inte bara svar.
- Motivera varje steg och definiera varje ny symbol.
- Läs teorin i 07_fulltext/ innan en uppgift löses.

## Var saker ligger
- 00_index/uppgiftsindex.md: vilken uppgift som finns var
- 05_tentor/: gamla tentor och lösningsförslag
```

Reglerna är kursspecifika, men formen går att kopiera. Ett projekt på jobbet skulle ha regler om språk, tonläge, hur siffror skrivs och vilka mallar som gäller.

OpenAI:s kodagent Codex läser en motsvarande fil som heter AGENTS.md, och flera andra kodverktyg läser den också. Det är en vanlig textfil i repot som agenten läser före arbetet. Idén är densamma, så en tydligt skriven regelfil går att flytta mellan verktygen.

### Flera nivåer

Regler ligger i lager, från det generella till det specifika:

1. Kontot. Det Claude vet om mig överallt, genom minnet och kontots inställningar.
2. Projektet eller den överordnade mappen. Projektinstruktionerna i ett projekt i appen, eller CLAUDE.md i roten av en mapp. Här står det som gäller hela området.
3. Undermappen. En CLAUDE.md i en undermapp gäller dessutom när Claude arbetar där, och där behöver bara det stå som är specifikt för just den mappen.

Alla lager från toppen ner till där jag startar sessionen gäller samtidigt, och det specifika kompletterar det generella. Var jag startar avgör alltså vilka regler som är med. Min tumregel är att det som alltid ska gälla ligger högt upp, det som bara gäller en typ av arbete ligger i en undermapp, och det som gäller en enskild uppgift passar bättre som en skill.

Projektinstruktionerna i ett Claude-projekt är samma lager som CLAUDE.md i en mapp, bara på ett annat ställe. Jag håller mina som en kortversion av CLAUDE.md i kursens repo, så att de viktigaste reglerna gäller direkt i projektet också. Arbetar man bara i lokala mappar räcker CLAUDE.md. Hur lagren hänger ihop med resten av upplägget beskriver jag i [kapitel 04](04-arkitekturen.md#lager-av-regler).

??? begrepp "Begrepp: Projektinstruktioner"
    --8<-- "projektinstruktioner.md"

    [Se alla begrepp i ordlistan](ordlista.md#projektinstruktioner)

## Skills: uppgifter som du bara beskriver en gång

Vissa uppgifter återkommer. Att förklara ett begrepp i ett fast format, att gå igenom en gammal tenta eller att sammanfatta ett kapitel är exempel. Utan hjälp skriver jag om instruktionen varje gång, och den blir lite annorlunda varje gång.

??? begrepp "Begrepp: Skill"
    --8<-- "skill.md"

    [Se alla begrepp i ordlistan](ordlista.md#skill)

En skill är alltså en mapp, till exempel `.claude/skills/forklara/`, med en fil `SKILL.md` i. Överst står ett namn och en kort beskrivning av när skillen ska användas. Därunder står stegen:

```markdown
---
name: forklara
description: Förklara ett begrepp utifrån varför det gäller, med en konkret bild.
---

1. Fråga vilket begrepp det gäller, om det inte är angivet.
2. Slå upp definitionen i 07_fulltext/ och ange avsnittet.
3. Förklara varför definitionen ser ut som den gör.
4. Ge en konkret bild och ett litet exempel.
```

Det går att skriva en skill själv, men jag ber oftast Claude skapa den utifrån en beskrivning av vad jag vill ha. Sedan granskar jag den, eftersom det är jag som vet hur resultatet ska se ut.

## Hur du kommer igång

Om jag började om i dag skulle jag göra så här. Först en vanlig chatt där jag beskriver vad jag arbetar med och vad jag vill kunna göra, och ber om förslag på en mappstruktur, en första CLAUDE.md och kanske en skill. Sedan en tom mapp där Claude får bygga det, antingen i Claude-appen på datorn med mappen kopplad eller i Claude Code. Har man redan ett projekt i appen kan förslaget lika gärna bli projektinstruktioner och material i projektets kontext. Därefter lägger jag in dokumenten, ber Claude göra Markdown av dem och bygger ut över tid. När jag märker att jag förklarar samma sak två gånger är det för mig ett tecken på att regeln ska in i en regelfil eller en skill.

Strukturen behöver inte vara perfekt från början. Den ska vara tillräckligt tydlig för att Claude ska hitta rätt, och den blir bättre medan den används. I repots [`templates/`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/)-mapp finns mallar för olika roller som går att ge Claude som utgångspunkt.

Struktur är det som gjorde att min vanliga prenumeration började fungera som ett eget upplägg. Nästa steg är att se hur flera sådana mappar och projekt hänger ihop.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [setup-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/03-struktur.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Fråga vilket område jag arbetar med mest och hur mitt material ser ut i dag.
    Hjälp mig sedan att föreslå en enkel mappstruktur och skriva ett första utkast till en regelfil för just det området.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 04: Arkitekturen](04-arkitekturen.md)
