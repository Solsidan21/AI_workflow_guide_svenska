---
hide:
  - navigation
  - toc
---

# Student: ett projekt per kurs

*En kurs, ett projekt och materialet i en form som Claude läser bra. Några minuter av din tid, sedan arbetar Claude själv. Det håller hela terminen.*

!!! abstract "Kort version"
    - Skapa ett projekt med kursens namn. Inget mer.
    - Klistra in prompten i [Så kommer du igång](#sa-kommer-du-igang) i en ny chatt i projektet. Du behöver bara skriva kurs och lärosäte. Claude hittar resten, och du loggar in på lärplattformen.
    - Kursens material görs om till Markdown en gång, i en mapp på din dator. Sedan laddar du aldrig upp PDF:er igen. Det kostar användning en gång och sparar den sedan, se [Varför det lönar sig](#varfor-det-lonar-sig).
    - Har du flera kurser kan de dela ett second brain med din profil och terminens datum: [Har du flera kurser?](#har-du-flera-kurser)

## Känner du igen dig?

- Du laddar upp **föreläsningsbilderna eller kursboken** i chatten inför varje pluggpass.
- Du har ett projekt för kursen, men **PDF:erna ligger i projektet** och svaren missar ändå det som står i dem.
- Du förklarar vilken kurs det är och när tentan är, **i början av varje chatt**.
- **Användningsgränsen tar slut** mitt i tentaveckan.

Då får Claude kursen som stora PDF:er, gång på gång. En PDF är gjord för ögon: för att hitta tre rader måste Claude ta in hela filen. Som Markdown, en fil per kapitel eller tenta, läser Claude bara det frågan gäller. Mer i [kapitel 01](01-fran-chatt-till-system.md#pdf-problemet).

## Varför det lönar sig

| | Utan kursprojekt | Med kursprojekt |
|---|---|---|
| **Svaren** | Bygger på PDF:er som Claude bara delvis har läst | Följer kursens bok, beteckningar och gamla tentor |
| **Din tid** | Du förklarar kursen i varje chatt, och det blir mycket fram och tillbaka | Claude kan kursen redan, och en kort fråga räcker |
| **Pluggandet** | Mycket tid går åt till att leta och förklara | Mer tid till själva pluggandet, och tentaindexet visar vad som återkommer |
| **Användningen** | Hela PDF:en läses om vid varje fråga | Claude läser bara de filer frågan gäller |

**Se setupen som en investering.** Första chatten läser hela kursen och skriver om den. Det kostar en del av din användning, och med en stor kurs kan du slå i taket för stunden. Gör den därför när du inte behöver Claude till annat de närmaste timmarna. Den gränsen nollställs efter fem timmar, se [kapitel 10](12-anvandningen-och-priset.md#vad-du-redan-betalar-for). Arbetet behöver inte göras om. Efter det läser varje pluggchatt några små filer i stället för hela kursen, så risken att slå i taket när du väl pluggar blir mycket mindre.

## Så kommer du igång

Det tar några minuter av din tid. Claude letar själv upp lärplattformen, kursen, examinationen och filerna. Du loggar in och klickar på länkarna Claude ger dig.

1. **Skapa ett projekt** i Claude-appen på datorn och döp det efter kursen. Lägg inte in några filer eller instruktioner.
2. **Klistra in prompten** i en ny chatt i projektet och fyll i kursen och lärosätet.
3. **Logga in** på lärplattformen när Claude ber om det och klicka på länkarna Claude ger dig. Filerna laddas ned till Hämtade filer. Skriv "klar", så flyttar Claude dem till kursmappen och sorterar materialet medan du gör annat.

<div class="startprompt" markdown>

```text
Hjälp mig sätta upp det här projektet för en kurs. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/kursprojekt.md

Kursen:
Lärosäte:
- Examinerande moment: (valfritt, Claude hittar dem annars)
```

</div>

När Claude är klar har du kursens material som Markdown i en mapp på datorn, instruktioner att klistra in och en prompt för första pluggchatten. Det fungerar bäst i Claude-appen på datorn, eftersom materialet hamnar i en mapp där. Använder du bara webbläsaren går det också, men då laddar du själv ned filerna från lärplattformen och upp dem i projektet.

**Har du redan ett projekt för kursen?** Använd samma prompt där och skriv det i chatten. Claude går först igenom det som finns och frågar innan den ändrar något. När projektet läser Markdown-filerna kan du ta bort PDF:erna.

## Har du flera kurser?

Med ett projekt per kurs märker du snart att samma sak behövs i alla: hur du lär dig bäst, hur du vill ha förklaringar och vad som händer i de andra kurserna. Skriver du det i varje projekt glider versionerna isär, och inget projekt ser hela terminen. Ett **second brain för plugget** samlar det på ett ställe som alla kursprojekt läser.

Pluggar du bara en kurs behöver du det inte än. Börja med kursprojektet.

| Det du får | Varför det hjälper |
|---|---|
| `profil.md`: hur du lär dig och vill ha hjälp | Varje kurs förklarar på det sätt som fungerar för dig, utan att du säger det igen |
| `terminen.md`: alla kurser, moment och datum | Claude ser hela terminen när du planerar veckan |
| En rad i varje kursprojekts instruktioner | En regel ändras på ett ställe och gäller i alla kurser |

Den lätta versionen tar några minuter. Klistra in prompten i en ny chatt i det kursprojekt du använder mest.

<div class="startprompt" markdown>

```text
Hjälp mig skapa ett second brain för plugget, den lätta versionen. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/second-brain.md

Mina kurser: (valfritt, Claude hittar kursmapparna annars)
```

</div>

Det kan växa senare, med en uppgiftslista eller ett projekt som håller ordning på det, men först när det skaver. Tecknen står i [kapitel 04](04-hur-systemet-vaxer.md#dags-for-ett-second-brain).

??? begrepp "Begrepp: Second brain"
    --8<-- "second-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#second-brain)

## Så ser det ut

Vill du se hur det hänger ihop? Scrolla, så zoomar diagrammet in en nivå i taget. Exemplet är påhittat men byggt som mitt eget upplägg.

<div class="zoom" markdown>

<div class="zoom-steg" id="student" markdown>

<p class="niva">Nivå 1 · hela upplägget</p>

### Efter en termin

Så kan det se ut när upplägget har vuxit: ett projekt per kurs, några till för studieplanering och sommarjobb, och schemalagda uppgifter som morgonbrevet. I mitten ligger ett **second brain**, en gemensam plats med din profil och studieplan som alla projekt läser, och en **förvaltare**, det projekt som ensamt får ändra där och tar emot förslag från de andra. Till höger kopplingarna till mejl, kalender och kursmapparna.

Du börjar inte här. Du börjar med en kurs, och resten kommer när du behöver det: [Hur systemet växer](04-hur-systemet-vaxer.md).

--8<-- "student/n1.html"

</div>

<div class="zoom-steg" id="student-projekt" markdown>

<p class="niva">Nivå 2 · ett projekt</p>

### Ett kursprojekt

Ett projekt har fyra delar: **instruktioner** för hur Claude ska hjälpa dig, ett **minne** med kursfakta, **arbetsytan** där pluggandet sker och **kursmappen** med materialet. Har du ett second brain läser projektet din profil och studieplanen därifrån, och skriver tillbaka läget och loggen efter varje pass.

Det här är det enda du sätter upp från början. Delarna förklaras i [Byggstenarna](02-byggstenarna.md).

--8<-- "student/student-projekt-n2.html"

</div>

<div class="zoom-steg" id="student-yta" markdown>

<p class="niva">Nivå 3 · inuti projektet</p>

### Var arbetet sker

Tre platser, samma för alla moment. I **trådarna** pratar du med Claude, ett pass i taget. I **artefakterna** ligger det du tittar på, som studieplanen och övningsfrågorna. I **kursmappen** sparas det som ska finnas kvar, med historik.

Slutprodukten lämnar systemet genom dig: på tentan, i kursplattformen eller på seminariet. Mer i [Var saker ligger](06-var-saker-ligger.md).

--8<-- "student/student-projekt-n3.html"

</div>

</div>

## Hur examineras kursen?

Välj de moment kursen har, så visar diagrammen nedan bara dem. Valet skrivs också in i prompten längst ner, men det behövs inte: Claude läser ut momenten ur kursplanen.

<div class="moment-val" markdown="0"><button type="button" data-moment="skriftlig-tenta" aria-pressed="false">Skriftlig tenta</button><button type="button" data-moment="hemtenta-eller-essa" aria-pressed="false">Hemtenta eller essä</button><button type="button" data-moment="inlamningsuppgift" aria-pressed="false">Inlämningsuppgift</button><button type="button" data-moment="presentation" aria-pressed="false">Presentation</button><button type="button" data-moment="muntlig-tenta" aria-pressed="false">Muntlig tenta</button><button type="button" data-moment="laboration" aria-pressed="false">Laboration</button></div>

Varje moment är ett spår från underlag till slutprodukt. Etiketten säger var varje del ligger.

--8<-- "student/student-projekt-moment-skriftlig-tenta.html"
--8<-- "student/student-projekt-moment-hemtenta-eller-essa.html"
--8<-- "student/student-projekt-moment-inlamningsuppgift.html"
--8<-- "student/student-projekt-moment-presentation.html"
--8<-- "student/student-projekt-moment-muntlig-tenta.html"
--8<-- "student/student-projekt-moment-laboration.html"

## Vem gör vad, steg för steg

Diagrammen ovan visar vad som finns. Flödesdiagrammen visar vem som gör vad, och i vilken ordning. Samma varv återkommer i alla projekt: [Varven](05-varven.md).

--8<-- "student/student-projekt-flode-sa-fylls-kursmappen.html"

--8<-- "student/student-projekt-flode-sa-tas-studieplanen-fram.html"

--8<-- "student/student-projekt-flode-sa-gar-ett-pass.html"

## Ett större arbete

Ett examensarbete eller en uppsats är ett större arbete än en tenta. Det görs i faser, och efter varje fas kommer respons innan nästa börjar.

<div class="diagram bred" markdown="0">
<figure>
<div class="scroll"><svg viewBox="0 0 770 150" role="img" aria-labelledby="fast"><title id="fast">Examensarbetets sju faser med respons efter varje fas</title><rect class="box" x="8" y="18" width="98" height="58" rx="10"/><text class="t" x="57" y="44" text-anchor="middle" style="font-size:12.5px">1. Ämne</text><text class="s" x="57" y="62" text-anchor="middle">och fråga</text><path class="rule" d="M107 47H114" stroke-width="2"/><path d="M111 43L115 47L111 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M57 90L65 98L57 106L49 98Z"/><rect class="box" x="116" y="18" width="98" height="58" rx="10"/><text class="t" x="165" y="44" text-anchor="middle" style="font-size:12.5px">2. Data</text><text class="s" x="165" y="62" text-anchor="middle">hitta, tolka</text><path class="rule" d="M215 47H222" stroke-width="2"/><path d="M219 43L223 47L219 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M165 90L173 98L165 106L157 98Z"/><rect class="box" x="224" y="18" width="98" height="58" rx="10"/><text class="t" x="273" y="44" text-anchor="middle" style="font-size:12.5px">3. Metod</text><text class="s" x="273" y="62" text-anchor="middle">och analys</text><path class="rule" d="M323 47H330" stroke-width="2"/><path d="M327 43L331 47L327 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M273 90L281 98L273 106L265 98Z"/><rect class="box" x="332" y="18" width="98" height="58" rx="10"/><text class="t" x="381" y="44" text-anchor="middle" style="font-size:12.5px">4. Resultat</text><text class="s" x="381" y="62" text-anchor="middle">tolkning</text><path class="rule" d="M431 47H438" stroke-width="2"/><path d="M435 43L439 47L435 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M381 90L389 98L381 106L373 98Z"/><rect class="box" x="440" y="18" width="98" height="58" rx="10"/><text class="t" x="489" y="44" text-anchor="middle" style="font-size:12.5px">5. Text</text><text class="s" x="489" y="62" text-anchor="middle">diskussion</text><path class="rule" d="M539 47H546" stroke-width="2"/><path d="M543 43L547 47L543 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M489 90L497 98L489 106L481 98Z"/><rect class="box" x="548" y="18" width="98" height="58" rx="10"/><text class="t" x="597" y="52" text-anchor="middle" style="font-size:12.5px">6. Inlämning</text><path class="rule" d="M647 47H654" stroke-width="2"/><path d="M651 43L655 47L651 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M597 90L605 98L597 106L589 98Z"/><rect class="box" x="656" y="18" width="98" height="58" rx="10"/><text class="t" x="705" y="52" text-anchor="middle" style="font-size:12.5px">7. Presentation</text><path class="balf" d="M705 90L713 98L705 106L697 98Z"/><path class="faint" d="M20 122H750"/><text class="s" x="385" y="142" text-anchor="middle">Respons efter varje fas, från handledare, kamrater eller opponent. Den kan skicka dig tillbaka en fas.</text></svg></div>
<figcaption><b>Sju faser från ämne till presentation</b>Faserna följer samma ordning som en vetenskaplig text: inledning, metod, resultat och diskussion.</figcaption>
</figure>
</div>

- **Du styr i varje steg.** Claude föreslår frågor, hittar källor, förklarar metoder och gör utkast. Du väljer ämne och metod, tolkar resultaten och skriver om varje stycke tills det är ditt. Att låta Claude göra allt är fusk.
- **Uppsättningen görs en gång:** ett projekt, riktlinjer och mall som Markdown, och en plan med faser och datum som handledaren godkänner.
- **Varje fas får en egen chatt.** Ni bollar tills du är nöjd, handledaren eller en kamrat ger respons, och Claude loggar att fasen är klar. Responsen kan skicka dig tillbaka en fas.
- **Handledaren ger respons på frågan, metoden och tolkningen.** Utkasten till texten läser hen sist, före inlämning och presentation.
- **I grupp** har var och en sitt eget projekt och styr sin del. Den gemensamma arbetsytan har jag inget färdigt svar på än.

Samma form, med färre faser, passar rapporter på jobbet och stora beslut hemma: se [Anställd](jobbprojekt.md) och [Privatperson](privatliv.md). Prompten nedan sätter upp ett kursprojekt. Be din Claude lägga in faserna när du börjar på ett större arbete.

## Sammanfattning

| Nivå | Det du ser | Det du gör |
|---|---|---|
| Hela upplägget | Projekt, second brain, förvaltare, kopplingar | Inget än. Med flera kurser: [second brain, lätt version](#har-du-flera-kurser). |
| Ett projekt | Instruktioner, minne, arbetsyta, kursmapp | Skapar projektet och kör prompten |
| Arbetsytan | Trådar, artefakter, kursmappen | Pluggar i trådar, sparar i mappen |
| Momenten | Ett spår per examination | Väljer dina moment ovan |

**Det här får du efter första chatten:** en mapp per kurs med kursinfo, boken kapitel för kapitel och gamla tentor med lösningar, ett **tentaindex** som visar vilka ämnen som återkommer, instruktioner som säger var allt ligger och en prompt för din första riktiga pluggchatt.

Så gick det till när jag gjorde min kurs i Matematiska metoder: [En ny kurs på en eftermiddag](07-satta-upp-ett-projekt.md#en-ny-kurs-pa-en-eftermiddag).

## Kursmappen är ett project brain

Mappen är allt projektet arbetar utifrån: originalen orörda, samma innehåll som Markdown och tentaindexet ovanpå. Ett bolag kallar samma sak sitt company brain. Det du lär dig här fungerar likadant på ett jobb.

??? begrepp "Begrepp: Project brain"
    --8<-- "project-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#project-brain)

??? begrepp "Begrepp: Markdown"
    --8<-- "markdown.md"

    [Se alla begrepp i ordlistan](ordlista.md#markdown)

??? note "Behöver jag GitHub?"
    Nej. En mapp på datorn räcker om du pluggar vid datorn. Ett repo behövs bara om du vill nå materialet från mobilen utan att datorn är igång. Gör du ett, gör det privat. Ett publikt kursrepo innehåller bara rå kursinformation, aldrig inlämningar eller uppgiftsinstruktioner.

---

Nästa steg när kursen är igång: [Individanpassad inlärning](10-individanpassad-inlarning.md), om hur Claude lär sig hur du lär dig. Har du fler kurser, gör samma sak i var och en.
