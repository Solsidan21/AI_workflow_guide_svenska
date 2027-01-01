---
granskad: 2027-01-01
---

# Kapitel 06: Var saker ligger

*En fråga avgör det mesta: vill du nå systemet från mobilen?*

!!! abstract "Kort version"
    - Varje sort har ett original på ett ställe. Allt annat pekar dit.
    - Ett projekt behöver det: i projektet. Flera behöver det: i second brain. Stort och ska bearbetas: på datorn.
    - Second brain läggs i ett **privat repo på GitHub**. Då når varje projekt det, även från mobilen.
    - Listor där du sorterar och räknar får ligga i ett ark. Det du delar med andra ligger i Drive eller OneDrive.
    - Allt som bär systemet är textfiler som **du äger** och kan ta med dig.

---

<div class="diagram bred" markdown="0">
<figure>
<svg viewBox="0 0 640 300" role="img" aria-labelledby="tradt"><title id="tradt">Beslutsträd: bara datorn eller även mobilen, och vad det betyder för var saker ligger</title>
<rect class="box" x="190" y="14" width="260" height="50" rx="12"/>
<text class="t" x="320" y="44" text-anchor="middle">Vill du nå det från mobilen?</text>
<path class="rule" d="M320 64V88M160 88H480M160 88V108M480 88V108"/>
<text class="s" x="150" y="84" text-anchor="end">nej</text><text class="s" x="490" y="84">ja</text>
<rect class="box" x="20" y="108" width="280" height="176" rx="12"/>
<text class="tb" x="160" y="136" text-anchor="middle">Bara datorn</text>
<text class="s" x="36" y="166">Original och Markdown i projektets mapp</text>
<text class="s" x="36" y="190">CLAUDE.md är originalet för reglerna</text>
<text class="s" x="36" y="214">Second brain i ett repo eller en mapp</text>
<text class="s" x="36" y="238">Schemalagt i mappen kräver datorn på</text>
<text class="s" x="36" y="262">Billigast för Claude, historik på köpet</text>
<rect class="box" x="340" y="108" width="280" height="176" rx="12"/>
<text class="tb" x="480" y="136" text-anchor="middle">Även mobilen</text>
<text class="s" x="356" y="166">Original på datorn, Markdown även i molnet</text>
<text class="s" x="356" y="190">Projektinstruktionerna är originalet</text>
<text class="s" x="356" y="214">Second brain i ett privat repo på GitHub</text>
<text class="s" x="356" y="238">Schemalagda uppgifter körs i molnet</text>
<text class="s" x="356" y="262">Når allt även när datorn är avstängd</text>
</svg>
<figcaption><b>Ett beslutsträd med två grenar</b>Allt annat i tabellen nedan följer av svaret på den första frågan.</figcaption>
</figure>
</div>

## Grundregeln

Står samma regel på tre ställen kommer de förr eller senare att säga olika saker. Ge därför varje sort ett original och låt resten peka dit.

Se det i ett exempel: [Plugget](kursprojekt.md) · [Jobbet](jobbprojekt.md) · [Eget företag](eget-bolag.md) · [Privatlivet](privatliv.md). Diagrammen visar var arbetet sker i varje exempel.


## Platstabellen

| Sort | Bara datorn | Även mobilen |
|---|---|---|
| Original | Datorn, i projektets mapp | Beror på källan. En möjlighet är en kopia i molnlagringen |
| Bearbetat material | Datorn, Markdown i samma mapp | Datorn, plus en kopia i molnet (GitHub eller Drive) som projektet kopplas till |
| Regler för ett projekt | CLAUDE.md i mappen är originalet. Projektinstruktionerna pekar dit | Projektinstruktionerna är originalet. Finns en mapp med CLAUDE.md måste den också ligga i molnet |
| Gemensamma regler, profil, uppgifter, läge, logg | Second brain | Second brain |
| Anteckningar och idéer | Second brain, med en status | Second brain, samma |
| Second brain självt | Markdown-filer i ett privat repo eller i en mapp. Schemalagda uppgifter måste köras på datorn om filerna bara ligger där | Markdown-filer i ett privat repo på GitHub. Det nås från mobilen och av schemalagda uppgifter, och du kan läsa och ändra filerna själv |
| Resultat | Artifacts medan det arbetas, sedan en fil på datorn | Artifacts eller dokument i Claude, sedan Drive om det ska delas |
| Vy | Morgonbrev och liknande ligger utanför projekten. Dashboards tas fram i projekt | Samma |
| Minne | Claude, som restlåda med pekare. Gallras i städsteget | Samma |

## Platserna och vad de är bra på

- **Claude-kontot**: projektinstruktioner (läses varje gång), projektets kontext (referensmaterial, kopplade källor följer med när de ändras), minne och artifacts.
- **Ett privat repo på GitHub**: second brain och andra textfiler som flera projekt läser. Varje ändring har en historik, och schemalagda uppgifter i molnet når det.
- **Drive, OneDrive eller liknande**: det människor ska läsa och dela, och listor i ett ark. Når även schemalagda uppgifter i molnet.
- **Datorn**: det som är stort, ska bearbetas med verktyg eller versionshanteras, som mitt kursrepo.

Jag kom långt med bara projekt och Drive. Datorn blev intressant först när Claude skulle arbeta med många filer på en gång.

## Varför ett repo för second brain

Mitt första second brain var ett ark. Nu är det Markdown-filer i ett privat repo, och det är det jag rekommenderar från början. En lång regel är svår att läsa i en cell, och ett repo ger mer:

- **Alla når samma version.** Projekten, mobilen och schemalagda uppgifter läser samma filer.
- **Historik.** Varje ändring syns med datum, och en gammal version går att ta tillbaka.
- **Förslag före ändring.** Claude kan lämna en ändring som en pull request, som du läser innan den gäller.
- **Lite att läsa.** Claude öppnar bara den fil uppgiften behöver.

Är GitHub nytt för dig, räkna med en kvart för att komma igång: [GitHub från noll](github.md). Har du bara ett projekt behöver du varken second brain eller GitHub.

## När ett ark är bättre än ett dokument { #varfor-ett-ark-och-inte-ett-dokument }

Listor med många rader, som en budget eller sökta jobb, hör hemma i ett ark. Där kan du sortera och räkna, och Claude läser bara de kolumner den behöver.

Undvik att lägga listor i ett Google-dokument. Min att göra-lista var 5 kB text men blev 186 000 tecken när Claude läste den, eftersom all formatering följde med. Formatet spelar lika stor roll som platsen.

## Du äger ditt system

Det viktigaste i ditt system är text: reglerna, profilen, det bearbetade materialet och anteckningarna. Ligger de som Markdown i ett repo eller en mapp är de dina, och du kan läsa dem utan Claude. Vill du byta till en annan AI går grunden att flytta, men bytet är inte gratis:

| Del | Följer den med? |
|---|---|
| Material som Markdown | Ja, som det är |
| Second brain i ett repo eller en mapp | Ja, som det är |
| Regler och projektinstruktioner | Texten följer med, men behöver skrivas om. En annan AI läser dem på ett annat sätt och har andra verktyg |
| Skills | De är textfiler. Innehållet går att använda, men provas igen |
| Minnet | Går att [exportera som textfiler](https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude) |
| Schemalagda uppgifter och kopplingar | Nej, de sätts upp på nytt |
| Chattar | Räkna inte med det. Skriv ned det viktiga i en fil medan du arbetar |

Filerna har olika namn men samma roll. Claude Code läser `CLAUDE.md`, eller [`AGENTS.md`](https://code.claude.com/docs/en/memory#agents-md) om det inte finns någon `CLAUDE.md`. OpenAI:s Codex läser [`AGENTS.md`](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Projekt med egna instruktioner och filer finns i både Claude och ChatGPT.

Två vanor håller systemet flyttbart: det som ska gälla länge står i en fil och inte bara i minnet, och originalen ligger kvar hos dig.

## Om du börjar från noll

Lägg materialet i en mapp på datorn och kom igång med ett projekt. När ett andra projekt behöver samma sak skapar du ett privat repo för second brain. Det som har en fast tid ligger i kalendern.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller i förvaltaren om du har en.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/06-var-saker-ligger.md
    Guiden beskriver en persons AI-system och är inget facit. Ta det som passar mig.
    Fråga först om jag vill nå mitt system från mobilen eller bara arbetar vid datorn.
    Gå sedan igenom var mina regler, mitt material och mina listor ligger i dag, och visa var samma sak har flera original.
    Föreslå det minsta steget som ger varje sort ett original. Ställ en fråga i taget.
    ```

??? info "Källor"
    - Principen om en källa till sanning (single source of truth) och gallring enligt ISO 15489 om informationsförvaltning.
    - [Claudes hjälpsida om minne](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context) och om att [exportera minnet](https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude).
    - [OpenAI om AGENTS.md i Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

Nästa: [Kapitel 07: Sätta upp ett projekt](07-satta-upp-ett-projekt.md)
