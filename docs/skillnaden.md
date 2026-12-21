---
granskad: 2026-12-21
---

# Skillnaden: lösa chattar eller ett system

*Du använder redan AI. Så här skiljer sig lösa chattar från ett AI-system, berättat från min egen kurs, en vanlig arbetsvecka och mitt jobbsök.*

!!! abstract "Kort version"
    - Förr började varje chatt från noll. Jag laddade upp PDF:er och förklarade kursen igen.
    - Nu tar en ny kurs några minuter av min tid. Sedan vet Claude kursen, tentorna och hur jag lär mig.
    - Jag skriver "hur gör jag nu?" och får svar på rätt uppgift, förklarat så att jag förstår första gången.
    - På jobbet blir veckorapporten ett utkast att rätta i stället för ett tomt dokument. [En vanlig arbetsvecka](#en-vanlig-arbetsvecka).
    - I jobbsöket hittar Claude annonserna och gör CV och brev. Jag läser, justerar och skickar.
    - Jag byggde det för att slippa det som är tråkigt och tar energi.
    - Det är samma modell. Skillnaden är vad den har att arbeta med.

---

<div class="sk-chattar" markdown="0">
<figure class="sk-chatt sk-fore">
<figcaption>Förr: en lös chatt</figcaption>
<p class="sk-du">Jag läser flervariabelanalys på Lunds universitet. Jag är ekonomistudent och har läst envariabelanalys, så förklara på den nivån. Använd samma notation som kursboken. Här är föreläsningen <span class="sk-fil">F7.pdf</span> och en skärmbild av uppgiften. Det är uppgift 11 i avsnitt 13.5.</p>
<p class="sk-ai">Här är en lösning med Lagranges metod ...</p>
<p class="sk-du">Vi har inte gått igenom den än. Kan du förklara på ett annat sätt?</p>
</figure>
<figure class="sk-chatt sk-nu">
<figcaption>Nu: i kursprojektet</figcaption>
<p class="sk-du">hur gör jag nu?</p>
<p class="sk-ai">Du är på 13.5 uppgift 11, den sista i dagens pass. Den bygger på kedjeregeln från i tisdags. Börja med att rita nivåkurvorna, som du brukar ...</p>
</figure>
</div>
<p class="diagram-kalla">Samma fråga, samma modell. Till höger vet Claude redan kursen, planen och hur jag tänker.</p>

Jobbar du i stället för att plugga? Hoppa till [en vanlig arbetsvecka](#en-vanlig-arbetsvecka).

## Varför jag byggde det

Jag byggde inte systemet för att det är roligt att bygga system. Jag byggde det för att slippa det som är tråkigt.

Så fort något tar energi eller tid utan att ge något tillbaka frågar jag mig: kan Claude göra det här åt mig? Det kan vara stort eller litet:

- **Att skriva samma långa prompt** varje gång. Då skriver jag den en gång, i projektets instruktioner.
- **Att peka och rätta** gång på gång för att svaret blev fel. Då lägger jag in en regel, så att det blir rätt nästa gång.
- **Att söka jobb**, som är mycket arbete och tar lång tid. Då frågar jag om det går att automatisera, och det mesta gick.

Varje gång något skaver blir systemet lite bättre. Det är hela metoden.

??? note "Så kan du tänka själv"
    Lägg märke till när du suckar. Upprepar du dig, rättar du samma fel eller gör du samma sak varje vecka? Det är där ett projekt, en regel eller en schemalagd uppgift gör mest nytta. Listan finns i [kapitel 01](01-fran-chatt-till-system.md#borja-dar-det-skaver).

## Förr och nu

| | Förr, lösa chattar | Nu, ett kursprojekt |
|---|---|---|
| **Ny kurs** | Inget. Jag laddade upp PDF:er inför varje pass. | Ett projekt på några minuter av min tid. Claude hämtar och sorterar resten. |
| **Varje chatt** | Förklara kurs, nivå och notation igen. | Inget att förklara. Det står redan i projektet. |
| **En fråga** | Skärmbild och uppgiftens nummer. | "Hur gör jag nu?" |
| **Förklaringar** | Fråga igen tills det klickar. | Förklarat på mitt sätt första gången. |
| **Inför tentan** | Gissa vad som är viktigt. | En studieplan byggd på hur tentorna brukar se ut. |
| **Tidigare kurser** | Varje kurs börjar från noll. | Claude vet vad jag kan och vad som är nytt. |

## En kurs uppsatt på en kvart

När en ny kurs börjar skapar jag ett projekt och klistrar in en prompt. Claude säger vilka filer jag ska ladda ned från lärplattformen, jag klickar på länkarna och skriver "klar". Medan jag gör annat blir kursboken, föreläsningarna och de gamla tentorna text i en mapp.

Min insats är några minuter. Efter en kvart har jag ett projekt som kan kursen.

??? note "Så gick det till för Matematiska metoder"
    Kursen blev en mapp med Markdown på drygt tjugo minuter. Sju subagenter gjorde samtidigt om kursboken, 185 övningsproblem och 28 gamla tentor. Detaljerna står i [kapitel 07](07-satta-upp-ett-projekt.md#en-ny-kurs-pa-en-eftermiddag).

## Jag behöver aldrig fråga två gånger

Jag lär mig nerifrån och upp och vill förstå varför en regel gäller innan jag använder den. Det står i min profil, som alla kursprojekt läser. Därför förklarar Claude ett nytt begrepp med en konkret bild och bygger på det jag redan kan, i stället för att ge mig en formel att memorera.

Förr frågade jag om tills förklaringen passade. Nu passar den oftast första gången, och när den inte gör det justerar jag regeln en gång.

??? note "Hur Claude lär sig hur jag lär mig"
    Profilen och reglerna har vuxit fram av att jag har sagt till när något inte fungerade. Hela arbetssättet, steg för steg, står i [kapitel 08](10-individanpassad-inlarning.md).

## "Hur gör jag nu?" räcker

Jag sitter med papper och penna och räknar. När jag kör fast skriver jag bara "hur gör jag nu?". Dagens pass ligger i studieplanen och chatten vet vilka uppgifter jag redan har gjort, så Claude vet vilken uppgift jag sitter med.

Jag behöver inte skriva av uppgiften eller säga var i boken jag är.

## Claude vet vad jag redan kan

Alla mina kurser ligger i samma mapp, en undermapp per kurs. Varje kursprojekt får läsa de andra kursernas material och mina anteckningar om hur det gick. Därför kan studieplanen säga:

- **Det här kan du redan**, från envariabelanalysen. Repetera snabbt.
- **Det här är nytt**, och det är här tiden ska läggas.
- **Det här kan du återanvända**, som metoden från förra kursens inlämning.

Jag vet exakt vad jag behöver göra inför tentan, eftersom planen utgår från mig och inte från en genomsnittlig student.

## Tentorna, analyserade

De gamla tentorna blir text tillsammans med resten av kursen. Claude går igenom dem och gör ett index:

- vilka ämnen som kommer nästan varje gång,
- hur tentan brukar vara uppbyggd, och hur poängen fördelas,
- vilka uppgiftstyper jag har övat på och vilka jag inte har rört.

Studieplanen bygger på det indexet. Gamla tentor blir testet i slutet, inte det första jag öppnar.

## Varför det fungerar

Det är ingen bättre modell. Det är fyra saker som finns kvar mellan chatterna:

| Del | Vad den gör här |
|---|---|
| **Instruktioner** | Säger vilken kurs det är, hur den examineras och hur Claude ska hjälpa mig. |
| **Kursmappen** | Hela kursen som text, med tentaindex och studieplan. |
| **Läget** | Var jag är i planen och vad som gick fel förra passet. |
| **Profilen** | Hur jag lär mig och vad jag har läst, delad mellan alla kurser. |

Tillsammans är det ett litet AI-system. Samma delar finns i arbetsveckan och jobbsöket nedan, och de kan växa till fler områden. Det börjar med ett projekt.

??? begrepp "Begrepp: Projekt"
    --8<-- "projekt.md"

    [Se alla begrepp i ordlistan](ordlista.md#projekt)

??? begrepp "Begrepp: Second brain"
    --8<-- "second-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#second-brain)

??? note "Ärligt talat"
    Det är inte magiskt. Ibland gissar Claude fel uppgift och jag får säga vilken. Ibland är en förklaring fel, och då rättar jag den mot boken. Set-upen tar några minuter av min tid, men den första chatten läser hela kursen och tar mycket av [användningen för stunden](12-anvandningen-och-priset.md#vad-du-redan-betalar-for). Och profilen var inte bra från början. Den blev bra av att jag justerade den när något skavde.

## En vanlig arbetsvecka

Samma skillnad syns på jobbet. Exemplet är påhittat, men arbetsflödet är det som prompten på [Jobbet](jobbprojekt.md) sätter upp.

<div class="sk-chattar" markdown="0">
<figure class="sk-chatt sk-fore">
<figcaption>Förr: en lös chatt, fredag 15.10</figcaption>
<p class="sk-du">Skriv en veckorapport till min chef. Högst en halv sida, med rubrikerna Klart, Pågår och Behöver beslut. Hon vill ha siffrorna först. Här är förra veckans <span class="sk-fil">rapport.docx</span> och mina anteckningar. Offerten gick iväg i onsdags, tror jag.</p>
<p class="sk-ai">Här är ett utkast till en veckorapport på en och en halv sida ...</p>
<p class="sk-du">För långt. Och mötet med kunden saknas, det står i kalendern.</p>
</figure>
<figure class="sk-chatt sk-nu">
<figcaption>Nu: i projektet Veckorapporten</figcaption>
<p class="sk-du">veckorapporten</p>
<p class="sk-ai">Utkastet är klart, en halv sida i ert format. Två saker att kontrollera: offerten skickades i onsdags men jag hittar inget svar, och leveransen har flyttats till den 14:e i kalendern. Ska den stå under Behöver beslut?</p>
</figure>
</div>
<p class="diagram-kalla">Projektet har redan formatet, förra rapporten och en koppling till mejl och kalender som jobbet har godkänt.</p>

| | Förr, lösa chattar | Nu, i ett projekt |
|---|---|---|
| **Rapporten** | Leta i mejl, kalender och anteckningar. Förklara formatet igen. | Ett utkast i ert format, med det som är oklart listat. |
| **Mötena** | Anteckningar i ett dokument som ingen öppnar igen. | Beslut, vem som gör vad och datum i en lista som följer med till nästa möte. |
| **Kundmejl** | Leta upp vad ni kom överens om och börja från ett tomt svar. | Ett utkast som bygger på det ni har bestämt och på hur du brukar skriva. |
| **Din del** | Allt. | Läsa, rätta och skicka. Claude skickar inget själv. |

Kolla först vad arbetsplatsen tillåter. Får Claude inte läsa mejl och kalender klistrar du in veckans punkter själv, och resten fungerar likadant.

### Hur mycket tid är det?

Det beror på dig, så lita inte på någon annans siffra. Forskningen ger ändå en storleksordning:

- I [ett experiment med 453 yrkesverksamma](https://news.mit.edu/2023/study-finds-chatgpt-boosts-worker-productivity-writing-0714) tog korta skrivuppgifter 40 procent kortare tid med ChatGPT, och texterna fick 18 procent högre betyg. Forskarna räknar med mindre på riktigt, eftersom fakta måste kontrolleras.
- I [ett försök i brittiska staten](https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report/microsoft-365-copilot-experiment-cross-government-findings-report-html) uppskattade anställda att Microsofts Copilot sparade 26 minuter om dagen. [Ett av departementen](https://www.civilserviceworld.com/news/article/dbt-trial-finds-copilot-saves-staff-time-but-doesnt-improve-productivity) såg också sparad tid, men inget bevis för att mer blev gjort.

**Mät själv.** Skriv upp hur lång tid rapporten tar två fredagar innan du sätter upp projektet och två fredagar efter, med läsning och rättning inräknat. Ett räkneexempel: går den från 60 till 20 minuter är det 40 minuter i veckan, drygt 30 timmar på 46 arbetsveckor. Blir skillnaden liten, börja med en annan uppgift.

## Samma sak i jobbsöket

Mitt karriärprojekt vet vad jag vill jobba med och har hela min profil: vad jag har gjort, vad jag är bra på och hur jag skriver. Därför gör jag knappt några ansökningar från grunden längre.

| | Förr | Nu |
|---|---|---|
| **Hitta annonser** | Scrolla jobbsajter och spara länkar. | Claude söker efter roller som passar och sparar dem i en lista. |
| **Sökningen** | Samma sökord varje gång. | Justeras efter vilka annonser jag har valt och valt bort. |
| **CV** | Ett CV till alla. | Anpassat till rollen, ur mitt grund-CV. |
| **Personligt brev** | Börja från ett tomt dokument. | Ett utkast för just den rollen och det bolaget, i min ton. |
| **Min del** | Allt. | Läsa, ändra det som inte låter som jag, ladda upp och skicka. |

??? note "Så fungerar det"
    En schemalagd uppgift går igenom nya annonser två gånger i veckan och skriver de som passar i listan över annonser, med en mening om varför. När jag har valt en roll gör Claude CV:t ur mitt grund-CV, utan att lägga till något som inte står där, och ett brevutkast. Allt som skickas sparas exakt som det skickades. Mallen för projektet finns i [Privatlivet](privatliv.md).

---

## Vill du ha samma sak?

- **Pluggar du?** Prompten finns på [Plugget](kursprojekt.md#sa-kommer-du-igang). Det tar några minuter.
- **Jobbar du?** Prompten finns på [Jobbet](jobbprojekt.md#sa-kommer-du-igang). Börja med en sak som återkommer varje vecka.
- **Söker du jobb?** Jobbsöket finns under [Privatlivet](privatliv.md).
- **Något annat?** Samma idé fungerar för [ett eget företag](eget-bolag.md).
- **Vill du förstå hur?** Fortsätt med [Kapitel 01: Från chatt till system](01-fran-chatt-till-system.md).
