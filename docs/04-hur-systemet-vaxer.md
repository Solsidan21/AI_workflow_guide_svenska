# Kapitel 04 — Hur systemet växer

> *Ingen behöver bygga ett helt system på en gång. Ett system som fungerar växer fram ur ett mindre som fungerade, och varje nytt steg tas först när det förra börjar skava. Här beskriver jag de tre stegen, hur du märker att det är dags för nästa och hur det gick till hos mig.*

!!! abstract "Kort version"
    - Alla börjar med **ett projekt**. Regler, material, resultat och minne ligger inuti, och det räcker länge.
    - När samma sak behövs i två projekt flyttar den ut till ett gemensamt **second brain**: profilen, de gemensamma reglerna, uppgifterna och läget. Projekten läser därifrån och skriver bara sina egna rader.
    - Så fort det finns ett second brain behöver det **en förvaltare**: ett projekt som äger strukturen, tar emot förslag från de andra och städar.
    - Ett fjärde steg är valfritt: **ett eget projekt för större ombyggnader**, när förvaltaren både sköter driften och bygger om.
    - Ta inte ett steg för att guiden har det. Ta det när du märker att du upprepar dig mellan projekt, eller att samma sak står på två ställen.

---

<div class="diagram" markdown="0">
<figure>
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v1t"><title id="v1t">Ett projekt med regler, material, resultat och minne inuti</title>
<rect class="box" x="70" y="26" width="180" height="148" rx="14"/>
<text class="tb" x="160" y="54" text-anchor="middle">Projekt</text>
<text class="s" x="160" y="84" text-anchor="middle">regler</text>
<text class="s" x="160" y="104" text-anchor="middle">material</text>
<text class="s" x="160" y="124" text-anchor="middle">resultat</text>
<text class="s" x="160" y="144" text-anchor="middle">minne</text>
</svg>
<figcaption><span class="step">Steg 1</span><b>Ett projekt</b>Början för alla. Allt ligger inuti.</figcaption>
</figure>
<figure>
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v2t"><title id="v2t">Två projekt som läser från ett gemensamt second brain</title>
<rect class="box" x="16" y="20" width="120" height="56" rx="12"/>
<text class="t" x="76" y="53" text-anchor="middle">Projekt A</text>
<rect class="box" x="184" y="20" width="120" height="56" rx="12"/>
<text class="t" x="244" y="53" text-anchor="middle">Projekt B</text>
<path class="rule" d="M40 116H280M40 186H280"/>
<text class="tb" x="160" y="138" text-anchor="middle">Second brain</text>
<text class="s" x="160" y="158" text-anchor="middle">profil · gemensamma regler</text>
<text class="s" x="160" y="175" text-anchor="middle">uppgifter · läge · logg</text>
<path class="read" d="M86 78L120 114M234 78L200 114"/>
</svg>
<figcaption><span class="step">Steg 2</span><b>Ett second brain</b>När samma sak behövs i två projekt.</figcaption>
</figure>
<figure>
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v3t"><title id="v3t">En förvaltare äger second brain, de andra projekten lämnar förslag</title>
<rect class="box" x="90" y="14" width="140" height="50" rx="12"/>
<text class="t" x="160" y="44" text-anchor="middle">Förvaltare</text>
<rect class="box" x="10" y="72" width="80" height="44" rx="10"/>
<text class="t" x="50" y="99" text-anchor="middle">A</text>
<rect class="box" x="230" y="72" width="80" height="44" rx="10"/>
<text class="t" x="270" y="99" text-anchor="middle">B</text>
<path class="rule" d="M40 136H280M40 190H280"/>
<text class="tb" x="160" y="160" text-anchor="middle">Second brain</text>
<text class="s" x="160" y="178" text-anchor="middle">+ förslag från A och B</text>
<path class="own" d="M160 66V134"/>
<path class="prop" d="M60 118L110 134M260 118L210 134"/>
</svg>
<figcaption><span class="step">Steg 3</span><b>En förvaltare</b>Så fort det finns ett second brain.</figcaption>
</figure>
<figure class="valfri">
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v4t"><title id="v4t">Ett separat projekt för ombyggnader bredvid förvaltaren</title>
<rect class="box" x="16" y="18" width="134" height="50" rx="12"/>
<text class="t" x="83" y="48" text-anchor="middle">Förvaltare</text>
<rect class="box" x="170" y="18" width="134" height="50" rx="12"/>
<text class="t" x="237" y="48" text-anchor="middle">Ombyggnader</text>
<text class="s" x="83" y="88" text-anchor="middle">drift, städning</text>
<text class="s" x="237" y="88" text-anchor="middle">nya projekt, nya regler</text>
<path class="rule" d="M40 126H280M40 186H280"/>
<text class="tb" x="160" y="161" text-anchor="middle">Second brain</text>
<path class="own" d="M83 96V124"/>
<path class="prop" d="M237 96V124"/>
</svg>
<figcaption><span class="step">Valfritt</span><b>Ett projekt för ombyggnader</b>När förvaltaren gör för mycket.</figcaption>
</figure>
</div>

<p class="diagram-kalla">Grön linje: läser. Tjock svart linje: äger och skriver. Streckad linje: lämnar förslag.</p>

## Ingen börjar med ett fullt system

Det är lätt att se ett utbyggt upplägg, med många projekt, ett gemensamt ark och schemalagda uppgifter, och tro att man måste bygga allt det för att få ut något. Det är tvärtom. Ett stort upplägg som byggs på en gång blir nästan alltid fel, eftersom reglerna skrivs innan man vet hur man faktiskt arbetar.

Inom systemteori kallas det Galls lag: ett komplext system som fungerar har nästan alltid vuxit fram ur ett enkelt system som fungerade. Ett komplext system som byggs från grunden fungerar sällan, och går inte att laga i efterhand. För ett AI-system betyder det att varje steg ska lösa ett problem du redan har, inte ett du tror att du kommer att få.

## Steg 1: ett projekt

Alla börjar här, och många behöver aldrig mer. Ett projekt i Claude-appen, eller en mapp med en CLAUDE.md, har allt inuti:

- **Regler** för hur Claude ska arbeta, i projektinstruktionerna eller CLAUDE.md.
- **Material** att arbeta med, helst omgjort till Markdown så att Claude läser det billigt och rätt.
- **Resultat**, alltså det som produceras: en plan, en text, en sammanställning.
- **Minne**, som Claude själv för mellan chattarna.

Om det är ditt enda projekt finns inget gemensamt ställe att hämta en beskrivning av dig från. Det gör inget. Det Claude behöver veta om dig står i projektets regler eller växer fram i minnet.

Ett enda projekt med bra material och tydliga regler ersätter mycket av det som annars bor i långa prompter och lösa lappar. Hur du sätter upp det står i [kapitel 07](07-satta-upp-ett-projekt.md).

??? begrepp "Begrepp: Projekt"
    --8<-- "projekt.md"

    [Se alla begrepp i ordlistan](ordlista.md#projekt)

## Steg 2: ett second brain

Nästa steg kommer när du har två projekt och märker att samma sak behövs i båda. Det kan vara hur du vill ha förklaringar, vad du arbetar med just nu eller en lista över vad som ska göras. Antingen skriver du då samma sak två gånger, och de två versionerna glider isär, eller så flyttar du ut det till ett gemensamt ställe.

Det gemensamma stället kallar jag ett second brain, efter Tiago Forte. Det har en del per sort av information:

- **Profil**: vem du är, hur du lär dig, vad du har gjort.
- **Gemensamma regler**: det som ska gälla i alla projekt.
- **Uppgifter**: vad som ska göras, med en kolumn för område.
- **Läge och logg**: varje områdes senaste läge, och vad som har hänt.
- **Anteckningar och idéer**: tankar som inte är uppgifter eller resultat än.

Projekten läser därifrån, och varje projekt skriver bara sina egna rader. Kursprojektet skriver sin kurs läge, inte de andras. Det är principen en skrivare per dokument, som [kapitel 03](03-tio-sorters-information.md#en-skrivare-per-dokument-manga-lasare) går igenom.

Profilen och de gemensamma reglerna behöver inte skrivas för hand från början. De växer när projekten använder dem och föreslår tillägg.

Var second brain ska ligga bestämmer du. Kraven är att Claude når det från alla projekt, att schemalagda uppgifter når det om du vill ha sådana och att du själv kan läsa det. [Kapitel 06](06-var-saker-ligger.md) går igenom alternativen.

??? begrepp "Begrepp: Second brain"
    --8<-- "second-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#second-brain)

## Steg 3: en förvaltare

Så fort det finns ett second brain behöver någon äga det. Annars lägger varje projekt till det det behöver, i sin egen form, och efter några veckor finns samma sak på tre ställen med tre olika namn.

Förvaltaren är ett vanligt projekt som har det som uppgift. Det äger strukturen i second brain och reglerna för hur det används, och det städar: tar bort dubbletter, markerar det gamla som upphävt och gallrar minnet. De andra projekten ändrar inte i profilen eller de gemensamma reglerna själva. De lägger ett förslag, som en ny rad med status förslag, och förvaltaren fastställer det, avvisar det eller ändrar formen. Det fungerar ungefär som en pull request i programmering.

Inom datahantering kallas rollen dataförvaltare, data steward på engelska. Poängen är densamma där: varje del av den gemensamma informationen har en ägare, och alla andra läser.

??? info "Varför inte låta alla skriva fritt?"
    Det går så länge projekten är få. Men en ändring i en gemensam regel slår igenom i alla projekt, och Claude i ett kursprojekt ser inte hur regeln används i jobbsöket. Med förslag och en förvaltare blir varje ändring av det gemensamma ett medvetet beslut, och du ser vad som föreslogs och varför.

## Ett valfritt fjärde steg: ett projekt för ombyggnader

Förvaltaren sköter driften: arket, städningen, förslagen. Med tiden kan det också bli där du bygger om, till exempel när ett område ska bli ett eget projekt eller när du vill ändra hur alla projekt hänger ihop. Då blandas två sorters arbete i samma projekt. Driften behöver vara förutsägbar, och ombyggnaden behöver utrymme att pröva saker.

Märker du att förvaltaren gör för mycket kan du skapa ett eget projekt för större ombyggnader. Det äger metoderna för hur du bygger, och lämnar ändringar i de andra projekten som förslag eller som färdiga prompter att klistra in.

Det här steget behövs inte för de flesta. Låt förvaltaren göra båda tills det skaver.

## Hur du vet att det är dags

| Det här händer | Det kan vara dags för |
|---|---|
| Du förklarar samma sak om dig själv i flera projekt | Ett second brain med en profil |
| Du för samma regel i flera projekts instruktioner, och de har börjat skilja sig åt | Gemensamma regler i second brain |
| Du har att göra-punkter i flera projekt och ingen överblick | En gemensam uppgiftslista |
| Samma sak står på flera ställen i second brain, eller projekten skriver i varandras delar | En förvaltare |
| Förvaltarens chattar handlar mer om att bygga om än om att sköta | Ett projekt för ombyggnader |

Inget av det är bråttom. Ett steg som tas för tidigt blir en struktur som ingen använder, och den kostar mer att underhålla än den ger.

## Så växte mitt fram

Mitt eget system har gått igenom alla stegen, men inte i den ordning jag hade planerat.

1. **Ett projekt per kurs.** Varje kurs fick en mapp med materialet i Markdown och en CLAUDE.md. Det var där det mesta av nyttan kom.
2. **Ett projekt som höll koll på helheten.** När jag hade flera kurser, ett jobbsök och en vardag som behövde ordning fick ett projekt en att göra-lista och läsa kursernas lägesrapporter. Projektet hette Hjärnan, och ett morgonbrev började sammanfatta dagen.
3. **Hjärnan gjorde för mycket.** Det var både förvaltare, jobbsök, idéverkstad och ombyggnadsprojekt. Jobbet bröts ut till ett eget projekt, och ombyggnaderna av setupen fick ett eget projekt.
4. **Ett riktigt second brain.** I december 2026 slog jag ihop mina två ark till ett, Second Brain, med en flik per sort: uppgifter, plugg, profil, regler och anteckningar. Hjärnan bytte namn till Second Brain Admin och blev bara förvaltare. De andra projekten lägger förslag som rader med status förslag.

Jag hade kunnat stanna efter första steget. Det jag lärde mig av att inte göra det är att varje steg blev rätt först när jag hade märkt problemet själv. Steg 3 visar vad som händer när en roll växer utan att någon säger stopp, och det är därför varven i [kapitel 05](05-varven.md) finns.

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller i förvaltaren om du har en.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/04-hur-systemet-vaxer.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du vet om mig och mina projekt, och fråga bara om det som saknas.
    Säg vilket steg jag är på, och om något av tecknen i tabellen "Hur du vet att det är dags" stämmer på mig.
    Föreslå ett nästa steg bara om det löser ett problem jag redan har. Annars säg att jag kan stanna här.
    Ställ en fråga i taget.
    ```

??? info "Källor"
    - John Gall, *Systemantics: How Systems Work and Especially How They Fail* (1975). Ursprunget till Galls lag.
    - Tiago Forte, *Building a Second Brain* (2022). Begreppet second brain.
    - DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan (2017). Dataförvaltare och ägarskap av gemensam information.
