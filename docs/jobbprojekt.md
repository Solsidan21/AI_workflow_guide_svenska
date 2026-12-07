---
hide:
  - navigation
  - toc
---

# Anställd: ett projekt per uppdrag

<div class="sidordning" markdown>

<div class="sek-diagram" markdown>

<div class="zoom zoom-forst" markdown>

<div class="zoom-steg forsta" id="anstalld-oversikt" markdown>

<p class="lofte">Claude som kan ditt uppdrag, i ert format och med era begrepp. Du sätter upp det en gång och slipper förklara bakgrunden i varje chatt.</p>

Siffrorna i bilden är vad du får. Scrolla, så öppnar vi projektet och visar hur.

<p class="liten">För dig som klistrar in samma bakgrund om kunden i början av varje chatt, eller laddar upp riktlinjerna och förra rapporten om och om igen.</p>

<p class="varning-kort"><b>Först:</b> kolla om din arbetsgivare har regler för AI, och fråga din chef om du inte vet. Finns ett jobbkonto, till exempel Claude Team eller Enterprise, använd det för jobbet och lägg inte kunders eller kollegors uppgifter i ditt privata konto.</p>

<p class="liten hoppa"><a href="#sa-kommer-du-igang">Hoppa direkt till prompten</a></p>

--8<-- "anstalld/anstalld-oversikt.html"

<ol class="vinst-lista">
<li><b>Slipper förklara bakgrunden.</b> Projektet kan redan uppdraget.</li>
<li><b>Svar i ert format,</b> med era begrepp.</li>
<li><b>Hela uppdraget på ett ställe,</b> en ny chatt per uppgift.</li>
<li><b>Jobbets data stannar på jobbet,</b> allt ligger på jobbets konto.</li>
</ol>

</div>

<div class="zoom-steg" id="anstalld-projekt" markdown>

<p class="niva">Steg 1 · ditt uppdragsprojekt</p>

### Fyra delar, och en tydlig gräns

**Instruktionerna** säger hur Claude ska arbeta, med bolagets format och dina regler. **Minnet** håller kunden, frågan och vem som granskar. **Arbetsytan** är där du arbetar. **Uppdragsmappen** har underlaget som text. Den är uppdragets project brain.

Till höger bolagets eget company brain, om arbetsgivaren har ett. Projektet läser det men ändrar inget. Till vänster, streckat, ditt eget second brain om du vill ha ett: hur du jobbar, aldrig bolagets data. Har du inget av dem är uppdragsmappen allt projektet behöver.

<p class="liten">Så uppstår siffrorna från översikten: minnet och mappen gör att du slipper förklara (1), instruktionerna ger ert format (2), en chatt per uppgift håller ihop uppdraget (3) och jobbkontot håller datan på jobbet (4).</p>

--8<-- "anstalld/anstalld-projekt-n2-start.html"

</div>

<div class="zoom-steg" id="anstalld-yta" markdown>

<p class="niva">Steg 2 · där du arbetar</p>

### En chatt per uppgift

Du arbetar i chattar, en uppgift i taget. Arbetsplanen och sammanfattningarna öppnas bredvid chatten. Det som ska finnas kvar sparas i uppdragsmappen, så att nästa chatt och dina kollegor vet var arbetet står.

--8<-- "anstalld/anstalld-projekt-n3.html"

</div>

</div>

<details class="note" markdown>
<summary>Vem gör vad, steg för steg</summary>

Samma varv återkommer i alla projekt: [Varven](05-varven.md).

--8<-- "anstalld/anstalld-projekt-flode-sa-startar-ett-uppdrag.html"

--8<-- "anstalld/anstalld-projekt-flode-sa-levereras-det.html"

</details>

</div>

<div class="sek-start" markdown>

<div class="sa-gar" markdown>

<div markdown>

## Så kommer du igång

1. **Skapa ett projekt** i Claude-appen, på jobbets konto om det finns, och döp det efter uppdraget, kunden eller rollen. Inga filer eller instruktioner.
2. **Klistra in prompten** i en ny chatt i projektet. Fyll i uppdraget och det du vet om reglerna.
3. **Svara på frågorna.** Claude frågar vad du får kopiera, säger vad du ska samla och skriver instruktionerna sist.

Har du redan ett projekt för uppdraget? Använd samma prompt där. Claude går först igenom det som finns och frågar innan den ändrar något.

</div>

<div class="startprompt" markdown>

```text
Hjälp mig sätta upp det här projektet för mitt jobb. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md

Bakgrund:
- Mall: jobbprojekt
- Uppdraget, kunden eller rollen:
- Arbetsplatsens regler för AI, om jag vet dem:
```

</div>

</div>

</div>

</div>

## Mer om det här

<details class="note" id="varfor-det-lonar-sig" markdown>
<summary>Varför det lönar sig</summary>

<div class="vinster" markdown="0">
<div class="vinst"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Riktlinjer, mallar och rapporter som PDF:er blir en ordnad lista med textfiler"><g opacity=".55"><rect x="14" y="30" width="58" height="72" rx="6" class="ill-gra" transform="rotate(-8 43 66)"/><rect x="24" y="24" width="58" height="72" rx="6" class="ill-gra2" transform="rotate(5 53 60)"/><rect x="20" y="20" width="58" height="72" rx="6" class="ill-vit"/><text x="49" y="62" text-anchor="middle" class="ill-txt-m">PDF</text></g><path d="M100 60h34" class="ill-pil"/><path d="M128 54l7 6-7 6" class="ill-pil" fill="none"/><g><rect x="150" y="16" width="96" height="18" rx="5" class="ill-vit"/><rect x="150" y="40" width="96" height="18" rx="5" class="ill-bla"/><rect x="150" y="64" width="96" height="18" rx="5" class="ill-vit"/><rect x="150" y="88" width="96" height="18" rx="5" class="ill-vit"/><text x="158" y="29" class="ill-txt">uppdraget.md</text><text x="158" y="53" class="ill-txt-v">riktlinjer.md</text><text x="158" y="77" class="ill-txt">mall-rapport.md</text><text x="158" y="101" class="ill-txt">forra-rapporten.md</text></g></svg></div><h3>Underlaget en gång, inte varje chatt</h3><p>Riktlinjer, mallar och tidigare leveranser görs om till text en gång. Sedan hittar Claude rätt avsnitt själv, och du slutar ladda upp samma filer.</p></div>
<div class="vinst"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Ett allmänt utkast blir ett utkast i bolagets mall"><g opacity=".55"><rect x="14" y="20" width="76" height="84" rx="6" class="ill-vit"/><rect x="24" y="32" width="56" height="6" rx="3" class="ill-gra"/><rect x="24" y="46" width="48" height="6" rx="3" class="ill-gra"/><rect x="24" y="60" width="56" height="6" rx="3" class="ill-gra"/><rect x="24" y="74" width="40" height="6" rx="3" class="ill-gra"/><rect x="24" y="88" width="52" height="6" rx="3" class="ill-gra"/></g><path d="M104 60h28" class="ill-pil"/><path d="M126 54l7 6-7 6" class="ill-pil" fill="none"/><rect x="150" y="14" width="96" height="92" rx="6" class="ill-vit"/><rect x="150" y="14" width="96" height="22" rx="6" class="ill-bla"/><text x="198" y="29" text-anchor="middle" class="ill-txt-v">Bolagets mall</text><text x="160" y="52" class="ill-txt-b">Sammanfattning</text><rect x="160" y="58" width="70" height="5" rx="2.5" class="ill-gra"/><text x="160" y="78" class="ill-txt-b">Rekommendation</text><rect x="160" y="84" width="60" height="5" rx="2.5" class="ill-gra"/><rect x="160" y="94" width="48" height="5" rx="2.5" class="ill-gra"/></svg></div><h3>Ert format och era begrepp</h3><p>Instruktionerna har bolagets mallar, ord och tonläge. Utkasten ser ut som era dokument från början, så du lägger tiden på innehållet.</p></div>
<div class="vinst"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Ditt eget till vänster och jobbets konto till höger, med en gräns emellan"><rect x="14" y="24" width="92" height="72" rx="8" class="ill-spar"/><text x="60" y="52" text-anchor="middle" class="ill-txt-m">Ditt eget</text><text x="60" y="68" text-anchor="middle" class="ill-txt-m">hur du jobbar</text><rect x="128" y="12" width="4" height="96" rx="2" class="ill-gra2"/><rect x="154" y="24" width="92" height="72" rx="8" class="ill-vit"/><rect x="154" y="24" width="92" height="22" rx="8" class="ill-bla"/><text x="200" y="39" text-anchor="middle" class="ill-txt-v">Jobbets konto</text><rect x="166" y="56" width="68" height="14" rx="4" class="ill-gra"/><text x="200" y="66" text-anchor="middle" class="ill-txt">Uppdraget</text><rect x="166" y="76" width="68" height="14" rx="4" class="ill-gra"/><text x="200" y="86" text-anchor="middle" class="ill-txt">Kunden</text></svg></div><h3>Jobbet stannar på jobbet</h3><p>Kunduppgifter och interna dokument ligger i jobbets projekt och inget annat ställe. Ditt eget får gärna veta hur du jobbar, men aldrig något om bolaget.</p></div>
<div class="vinst"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Uppdragsmappen läses av en kollega och av chefen"><rect x="14" y="36" width="104" height="48" rx="8" class="ill-bla"/><text x="66" y="56" text-anchor="middle" class="ill-txt-v">Uppdragsmappen</text><text x="66" y="71" text-anchor="middle" class="ill-txt-v">med historik</text><path d="M128 50l40-18" class="ill-pil"/><path d="M128 70l40 18" class="ill-pil"/><circle cx="192" cy="24" r="9" class="ill-gra2"/><rect x="178" y="36" width="28" height="12" rx="6" class="ill-gra2"/><text x="214" y="36" class="ill-txt">Kollega</text><circle cx="192" cy="80" r="9" class="ill-gra2"/><rect x="178" y="92" width="28" height="12" rx="6" class="ill-gra2"/><text x="214" y="92" class="ill-txt">Chefen</text></svg></div><h3>Någon annan kan ta över</h3><p>Det du bygger ligger i uppdragsmappen, inte bara i dina chattar. En kollega kan ta över, och chefen ser vad slutsatserna bygger på.</p></div>
</div>

</details>

<details class="note" id="jobbet-och-det-privata" markdown>
<summary>Jobbet och det privata</summary>

Tre saker kan kallas hjärnor. Bara den första behövs.

| | Vem äger den | Vad finns där | Vem läser |
|---|---|---|---|
| **Project brain**, uppdragsmappen | Uppdraget, alltså bolaget | Underlaget som text, originalen orörda | Projektet, kollegor och chefen |
| **Company brain**, om det finns | Bolaget | Gemensamma mallar, rutiner och läget i bolaget | Projektet läser, men ändrar inget |
| **Second brain**, valfritt | Du | Hur du jobbar och vill ha hjälp | Dina egna projekt |

Inget kopieras från jobbet till ditt eget. Alla arbetsgivare har inte ett company brain, och då räcker uppdragsmappen. Hur ett bolag med ett sådant hänger ihop visar [Företagare](eget-bolag.md#hur-ett-bolag-med-company-brain-hanger-ihop). Orden förklaras i [ordlistan](ordlista.md#project-brain).

</details>

<details class="note" id="det-har-far-du" markdown>
<summary>Det här får du</summary>

En mapp med uppdragets underlag som text som Claude läser snabbt, och instruktioner med era begrepp, ert format och vad Claude inte får göra. Till exempel:

```text
Kundanalys/
├── 00_uppdraget/     vad som ska fram, för vem och vem som granskar
├── 01_underlag/      rapporter, siffror och intervjuer
├── 02_riktlinjer/    bolagets mallar, format och begrepp
├── 03_leveranser/    utkast och det som har lämnats
├── _original/        filerna du fick kopiera, orörda
└── CLAUDE.md         vad som ligger var
```

Originalen i SharePoint eller Drive ligger kvar där de ligger. Sedan kan du fråga kort:

- "Gör ett utkast till sammanfattningen enligt vår mall."
- "Vad säger underlaget om kostnaderna, och var står det?"
- "Förbered mig inför mötet med kunden på torsdag."

<details class="note" markdown>
<summary>Vilka arbetsuppgifter har ett uppdrag?</summary>

Tre uppgifter i exemplet, var och en ett spår från underlag till leverans. Claude tar själv reda på vilka uppgifter ditt uppdrag har.

--8<-- "anstalld/anstalld-projekt-moment-analys.html"

--8<-- "anstalld/anstalld-projekt-moment-presentation.html"

--8<-- "anstalld/anstalld-projekt-moment-mote.html"

</details>

<details class="note" markdown>
<summary>Så kan det se ut när det har vuxit</summary>

Flera projekt, ett second brain som bara du läser och schemalagda uppgifter som veckorapporten. Bolagets material stannar i bolagets verktyg. Det växer ett steg i taget, när du behöver det: [kapitel 04](04-hur-systemet-vaxer.md).

--8<-- "anstalld/n1.html"

</details>

Fler mallar för arbetslivet finns i [bilagan](bilaga-arbetsliv.md). Hur Claude lär sig hur du lär dig: [Individanpassad inlärning](10-individanpassad-inlarning.md).

</details>

<details class="note" id="sa-vaxer-det" markdown>
<summary>Så växer det</summary>

<div class="vaxer-sa" markdown>

--8<-- "stegen/anstalld.html"

<div markdown>

**Du börjar med steg 1.** Du sätter upp uppdraget, arbetar i det, ser vad som skaver och justerar. Det är ett varv. Nästa steg kommer när flera uppdrag behöver samma sak om dig: ett eget second brain.

Inget av det behöver du nu. [Så växer ett system, varv för varv](04-hur-systemet-vaxer.md)

</div>

</div>

</details>
