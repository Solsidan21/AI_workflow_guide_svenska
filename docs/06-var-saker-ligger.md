# Kapitel 06 — Var saker ligger

*När du vet vilken sort något är återstår frågan var det ska ligga. Svaret förgrenar sig på en enda fråga: vill du bara arbeta vid datorn, eller även i mobilen? Här är båda grenarna, platserna jag använder och varför.*

!!! abstract "Kort version"
    - Grundregeln: varje sort har ett original på ett ställe, och allt annat pekar dit.
    - Det som bara ett projekt behöver ligger i projektet. Det som flera behöver ligger i second brain. Det som är stort och ska bearbetas ligger på datorn.
    - Valet som avgör resten är om du vill nå systemet från mobilen. Då måste second brain och reglerna ligga i molnet.
    - Formatet spelar lika stor roll som platsen. Ett kalkylark är billigare och säkrare för Claude att skriva i än ett textdokument.
    - Ta det du redan har. Har du ett Google- eller Microsoft-konto ligger Drive eller OneDrive nära till hands.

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
<text class="s" x="36" y="214">Second brain som filer, gärna ett repo</text>
<text class="s" x="36" y="238">Schemalagda uppgifter körs på datorn</text>
<text class="s" x="36" y="262">Billigast för Claude, historik på köpet</text>
<rect class="box" x="340" y="108" width="280" height="176" rx="12"/>
<text class="tb" x="480" y="136" text-anchor="middle">Även mobilen</text>
<text class="s" x="356" y="166">Original på datorn, Markdown även i molnet</text>
<text class="s" x="356" y="190">Projektinstruktionerna är originalet</text>
<text class="s" x="356" y="214">Second brain i molnet, du väljer tjänst</text>
<text class="s" x="356" y="238">Schemalagda uppgifter körs i molnet</text>
<text class="s" x="356" y="262">Når allt även när datorn är avstängd</text>
</svg>
<figcaption><b>Ett beslutsträd med två grenar</b>Allt annat i tabellen nedan följer av svaret på den första frågan.</figcaption>
</figure>
</div>

## Grundregeln

Varje sort har ett original på ett ställe, och allt annat pekar dit. Står samma regel i projektinstruktionerna, i minnet och i ett gemensamt ark kommer de tre versionerna förr eller senare att säga olika saker, och då vet varken du eller Claude vilken som gäller.

Utöver det räcker tre tumregler:

- Det som bara ett projekt behöver ligger i projektet.
- Det som flera projekt behöver ligger i second brain.
- Det som är stort och ska bearbetas med verktyg ligger på datorn.

## Platstabellen

| Sort | Bara datorn | Även mobilen |
|---|---|---|
| Original | Datorn, i projektets mapp | Beror på källan. En möjlighet är en kopia i molnlagringen |
| Bearbetat material | Datorn, Markdown i samma mapp | Datorn, plus en kopia i molnet (GitHub eller Drive) som projektet kopplas till |
| Regler för ett projekt | CLAUDE.md i mappen är originalet. Projektinstruktionerna pekar dit | Projektinstruktionerna är originalet. Finns en mapp med CLAUDE.md måste den också ligga i molnet |
| Gemensamma regler, profil, uppgifter, läge, logg | Second brain | Second brain |
| Anteckningar och idéer | Second brain, med en statuskolumn | Second brain, samma |
| Second brain självt | Filer på datorn, gärna Markdown i ett repo. Schemalagda uppgifter måste köras på datorn | I molnet: ett Google-ark, OneDrive, ett repo på GitHub eller liknande. Det ska nås från mobilen och av schemalagda uppgifter, och gå att läsa för dig |
| Resultat | Artifacts medan det arbetas, sedan en fil på datorn | Artifacts eller dokument i Claude, sedan Drive om det ska delas |
| Vy | Morgonbrev och liknande ligger utanför projekten. Dashboards tas fram i projekt | Samma |
| Minne | Claude, som restlåda med pekare. Gallras i städsteget | Samma |

Var ditt second brain ska ligga i molnet bestämmer du. Tabellen ger kraven, inte svaret.

## Platserna och vad de är bra på

Tumregeln om vem som läser säger vem något är till för. Här är platserna jag använder, och vad var och en är bra på.

**I ditt Claude-konto** ligger fyra saker som ofta blandas ihop:

- *Projektinstruktioner* är reglerna för hur Claude ska arbeta i projektet. De läses i början av varje chatt, så det som måste gälla varje gång hör hemma här.
- *Projektets kontext* är referensmaterial som Claude kan läsa i alla chattar i projektet: en kursplan, riktlinjer, en mall, en beskrivning av mig. En uppladdad fil är en ögonblicksbild och uppdateras inte av sig själv. En kopplad källa, som mina GitHub-repon, följer med när källan ändras.
- *Minne* är det Claude själv väljer att spara om mig mellan chattar. Det är bra för bestående fakta men går inte att styra exakt, vilket [kapitel 02](02-byggstenarna.md#minne-vad-claude-kommer-ihag-mellan-samtal) går igenom.
- *Chatthistorik och artifacts* är samtalen och de dokument eller sidor Claude har gjort, som jag kan gå tillbaka till.

**Google Drive** (eller OneDrive, Notion och liknande, via en connector) är platsen för det som människor ska läsa och dela, och för det Claude skriver som jag också vill kunna öppna, som min att göra-lista. Schemalagda uppgifter i molnet når det som ligger där, men inte filer på datorn.

**Lokalt på datorn** når jag med Claude-appen på datorn och en lokal mapp, eller med Claude Code. Här ligger det som är stort, det som ska bearbetas med verktyg och det som ska versionshanteras: mitt kursrepo med fulltext och skript, regelfiler som CLAUDE.md och material som jag gör om från PDF till Markdown.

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

## Varför ett ark och inte ett dokument

Jag började med vanliga Google-dokument: en att göra-lista med rubriker och ett statusdokument per kurs. Det fungerade, men det var dyrt och klumpigt för Claude. Att göra-listan var drygt 5 kB text, men när Claude läste den via kopplingen till Google Docs blev det ungefär 186 000 tecken, eftersom hela dokumentets struktur och formatering följer med. För att ändra en rad behövde Claude dessutom räkna ut var i dokumentet texten stod. I ett ark läser Claude bara de kolumner den behöver och skriver en rad i taget. Det blir snabbare, billigare och svårare att göra fel, och det är ett bra exempel på att formatet spelar lika stor roll som platsen.

## Varför inte GitHub för listorna

Att slippa pusha är inget bra argument, eftersom Claude kan pusha själv. Skälet är ett annat. GitHub är byggt för filer och versionshantering, inte för en lista som en människa vill öppna och överblicka. Jag vill kunna gå in i listan i mobilen och se varje sak, och det är enkelt i ett ark men inte i en datafil i ett repo. Till det kommer att varje session måste klona repot innan den kan läsa, och att två som skriver samtidigt kan krocka.

## Om du börjar från noll

Drive är inte det enda svaret. Jag skulle i första hand ta det man redan har. Nästan alla har ett Google- eller Microsoft-konto genom sin mejl, och då ligger Google Drive eller OneDrive nära till hands. Den som redan använder Notion kan använda det, eftersom Notion har en connector där Claude kan läsa och skriva sidor och databaser. GitHub passar enligt mig bättre för material som ska versionshanteras än för listor man vill överblicka.

Det viktiga för mig är att listan finns där Claude, de schemalagda uppgifterna och jag själv når den. Notion tillför inget i mitt fall, eftersom Drive, GitHub och mina lokala filer redan täcker samma behov. Det säger mer om mitt upplägg än om Notion. För den som jobbar i ett team ser frågan annorlunda ut, vilket [bilagan om arbetslivet](bilaga-arbetsliv.md#nar-hjarnorna-ska-prata-med-varandra) tar upp.

Allt som har en fast tid ligger i kalendern. Det som saknar tid ligger i arket. Det är en liten regel, men den gör att jag aldrig behöver fundera på var en uppgift hör hemma.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller i förvaltaren om du har en.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/06-var-saker-ligger.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Fråga först om jag vill nå mitt upplägg från mobilen eller bara arbetar vid datorn.
    Gå sedan igenom var mina regler, mitt material och mina listor ligger i dag, och visa var samma sak har flera original.
    Föreslå det minsta steget som ger varje sort ett original. Ställ en fråga i taget.
    ```

??? info "Källor"
    - Principen om en källa till sanning (single source of truth) och gallring enligt ISO 15489 om informationsförvaltning.
    - [Claudes hjälpsida om minne](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context).

Nästa: [Kapitel 07: Sätta upp ett projekt](07-satta-upp-ett-projekt.md)
