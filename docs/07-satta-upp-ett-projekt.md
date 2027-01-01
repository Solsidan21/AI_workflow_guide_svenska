---
granskad: 2026-12-21
---

# Kapitel 07: Sätta upp ett projekt

*Materialet först, sedan arbetet, sist instruktionerna.*

!!! abstract "Kort version"
    - Ordningen: **materialet**, **arbetet**, **instruktionerna**. Instruktioner som skrivs före materialet blir inaktuella direkt.
    - Navigerbart material med regler slår maxat material.
    - PDF:er görs om till Markdown en gång. Originalen rörs aldrig.
    - Blir ett projekt för stort bryter du ut en del, samma dag.

---

Se det i ett exempel: [Plugget](kursprojekt.md) · [Jobbet](jobbprojekt.md) · [Eget företag](eget-bolag.md) · [Privatlivet](privatliv.md). Varje sida har en startprompt som sätter upp projektet.


## Ordningen

1. **Skapa projektet och döp det.** Inget mer.
2. **Materialet.** Låt Claude skriva om originalen till Markdown i en egen mapp, gärna med flera subagenter samtidigt.
3. **Förstå arbetet.** Vad ska göras, med vem, och vad ska komma ut?
4. **Instruktionerna.** De kartlägger: vad projektet gäller, var materialet ligger och hur Claude hanterar det den producerar.
5. **Börja arbeta.** Resten av reglerna kommer med användningen ([kapitel 05](05-varven.md)).

## Mer material ger inte automatiskt bättre svar

Modellen förstår redan materialet. Den vet bara inte var den ska titta. Två studenter har samma kursbok: den ena i en hög, den andra i en pärm med flikar och innehållsförteckning. Den andra hittar svaret på tio sekunder.

## Namn och mappar är instruktioner

`07_fulltext/kap_13/13.5.md` säger vad filen är. `dokument/fil3.pdf` gör det inte. Beskrivande namn, samma mönster överallt och originalen skilda från det du gjort. Be Claude bygga strukturen.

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

Samma skelett i varje kurs gör att Claude hittar rätt direkt. Se [repot för Flervariabelanalys](https://github.com/Solsidan21/Flervariabelanalys_ht26).

## Från PDF till Markdown

1. **Samla** originalen i en mapp och behåll dem.
2. **Extrahera.** Be Claude skriva om dem till Markdown, en fil per avsnitt. Dela efter avsnitt, inte sida, så att inget tappas.
3. **Ge projektet filerna.** Koppla mappen på datorn (betald plan), ladda upp filerna i projektet eller lägg dem i ett repo. De två sista når du från mobilen, och i ett projekt med koordinator behövs en av dem för att trådarna i molnet ska nå filerna.

En hel kursbok som PDF kostar tusentals tokens varje gång. Som Markdown läser Claude bara avsnittet frågan gäller. Behöver du Word eller PDF i slutet konverterar Claude då.

??? begrepp "Begrepp: Markdown"
    --8<-- "markdown.md"

    [Se alla begrepp i ordlistan](ordlista.md#markdown)

## En ny kurs på en eftermiddag

Matematiska metoder blev en mapp med Markdown på drygt tjugo minuter. Det som gäller vilket material som helst:

- **Jag hämtar, Claude säger vad.** Materialet låg bakom inloggning. Claude sa vad jag skulle ladda ned, eller hämtade det i appens webbläsare där jag var inloggad.
- **Sju subagenter samtidigt** gjorde om kursboken, 185 övningsproblem och 28 gamla tentor, plus ett index över vilka ämnen som återkommer.
- **En överlämning när något avbryts**, så att nästa chatt fortsätter i stället för att börja om.
- **Claude märker sitt eget.** Egna lösningar där facit saknades fick etiketten "Kommentar (Claude)".
- **Instruktionerna kartlägger.** Jag strök arbetssättet ur första versionen. Hur jag ska plugga kommer jag fram till i projektet, och för hur jag lär mig pekar instruktionerna på min profil i stället för att kopiera den.
- **Det som inte går att ångra** fick jag säga ja till själv.

Vill du göra samma sak med din kurs finns en färdig prompt på sidan [Skapa ett kursprojekt](kursprojekt.md).

??? begrepp "Begrepp: Subagent"
    --8<-- "subagent.md"

    [Se alla begrepp i ordlistan](ordlista.md#subagent)

## Ett projekt per område

Varje kurs har ett eget projekt. Kontexten blir ren och varje kurs får sina egna regler. Second brain och förvaltare ([kapitel 04](04-hur-systemet-vaxer.md)) behövs inte för att ett projekt ska fungera.

## När ett projekt blir för stort

Gör det i ett svep, samma dag. Det gamla projektet skriver en överlämning. Det nya skapas med bara ett namn och startas med en prompt som pekar på överlämningen. Sist städas det gamla och får en pekare.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i projektet du vill sätta upp eller se över.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/07-satta-upp-ett-projekt.md
    Guiden beskriver en persons AI-system och är inget facit. Ta det som passar mig.
    Fråga vad projektet ska användas till och hur mitt material ser ut i dag.
    Hjälp mig sedan att strukturera materialet till Markdown i en egen mapp innan vi skriver några instruktioner. Originalfilerna ska inte ändras.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 08: Individanpassad inlärning](10-individanpassad-inlarning.md)
