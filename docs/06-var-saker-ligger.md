---
granskad: 2026-12-21
---

# Kapitel 06: Var saker ligger

*En fråga avgör det mesta: vill du nå systemet från mobilen?*

!!! abstract "Kort version"
    - Varje sort har ett original på ett ställe. Allt annat pekar dit.
    - Ett projekt behöver det: i projektet. Flera behöver det: i second brain. Stort och ska bearbetas: på datorn.
    - Vill du nå det från mobilen måste second brain och reglerna ligga i molnet.
    - Ta det du redan har, till exempel Drive eller OneDrive.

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

Står samma regel på tre ställen kommer de förr eller senare att säga olika saker. Ge därför varje sort ett original och låt resten peka dit.

Se det i ett exempel: [Plugget](kursprojekt.md) · [Jobbet](jobbprojekt.md) · [Eget företag](eget-bolag.md) · [Privatlivet](privatliv.md). Diagrammen visar var arbetet sker i varje exempel.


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

## Platserna och vad de är bra på

- **Claude-kontot**: projektinstruktioner (läses varje gång), projektets kontext (referensmaterial, kopplade källor följer med när de ändras), minne och artifacts.
- **Drive, OneDrive eller liknande**: det människor ska läsa och dela, och listor som Claude skriver och du vill kunna öppna. Når även schemalagda uppgifter i molnet.
- **Datorn**: det som är stort, ska bearbetas med verktyg eller versionshanteras, som mitt kursrepo.

Jag kom långt med bara projekt och Drive. Datorn blev intressant först när Claude skulle arbeta med många filer på en gång.

## Varför ett ark och inte ett dokument

Min att göra-lista var 5 kB text som Google-dokument, men blev 186 000 tecken när Claude läste den, eftersom all formatering följer med. I ett ark läser Claude bara de kolumner den behöver och skriver en rad i taget. Formatet spelar lika stor roll som platsen.

Ett ark är enklast att börja med. Själv har jag gått vidare till ett privat repo på GitHub, där varje uppgift är ett ärende och resten är Markdown-filer. Då har varje ändring en historik, och jag når allt från mobilen. Det passar dig som redan är van vid GitHub.

## Om du börjar från noll

Ta det du redan har: Google Drive eller OneDrive genom din mejl, eller Notion om du använder det. Det viktiga är att Claude, de schemalagda uppgifterna och du själv når det. Det som har en fast tid ligger i kalendern, resten i arket.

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
