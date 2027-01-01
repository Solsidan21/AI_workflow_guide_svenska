---
granskad: 2027-01-01
hide:
  - navigation
  - toc
---

# Jobbet: ett projekt per uppdrag

<div class="sidordning" markdown>

<div class="sek-diagram" markdown>

<div class="zoom zoom-forst" markdown>

<div class="zoom-steg forsta" id="anstalld-oversikt" markdown>

<p class="lofte">Claude som kan ditt uppdrag, i ert format och med era begrepp. Du sätter upp det en gång och slipper förklara bakgrunden i varje chatt.</p>

Så ser det ut utan projekt: varje chatt börjar från noll. Scrolla, så visar vi skillnaden.

<p class="liten">För dig som klistrar in samma bakgrund om kunden i början av varje chatt, eller laddar upp riktlinjerna och förra rapporten om och om igen.</p>

<p class="varning-kort"><b>Först:</b> kolla om din arbetsgivare har regler för AI, och fråga din chef om du inte vet. Finns ett jobbkonto, till exempel Claude Team eller Enterprise, använd det för jobbet och lägg inte kunders eller kollegors uppgifter i ditt privata konto. Mer om det i <a href="../sakerhet/">Dina uppgifter och säkerhet</a>.</p>

<p class="liten hoppa"><a href="#sa-kommer-du-igang">Hoppa direkt till prompten</a></p>

--8<-- "anstalld/anstalld-oversikt-utan.html"

</div>

<div class="zoom-steg" id="anstalld-med" markdown>

<p class="niva">Med projekt</p>

### Ett projekt per uppdrag, i samma form

Varje uppdrag får ett eget projekt, och alla är byggda likadant. Siffrorna sitter på den del som ger vinsten. Det som gäller alla uppdrag, som bolagets regler, ligger i company brain och läses av varje projekt. Så blir projekten ett system i stället för lösa chattar.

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

<div class="vinst-rad" markdown="0">
<h2 id="varfor-det-lonar-sig">Varför det lönar sig</h2>
<p class="vr-ingress">Diagrammet visar vad du vinner. Så här går det till i praktiken. Se också <a href="../skillnaden/#en-vanlig-arbetsvecka">en vanlig arbetsvecka, förr och nu</a>.</p>
<div class="vr-kort">
<div class="vr"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Högar av PDF:er blir en ordnad lista med textfiler"><g opacity=".55"><rect x="14" y="30" width="58" height="72" rx="6" class="ill-gra" transform="rotate(-8 43 66)"/><rect x="24" y="24" width="58" height="72" rx="6" class="ill-gra2" transform="rotate(5 53 60)"/><rect x="20" y="20" width="58" height="72" rx="6" class="ill-vit"/><text x="49" y="62" text-anchor="middle" class="ill-txt-m">PDF</text></g><path d="M100 60h34" class="ill-pil"/><path d="M128 54l7 6-7 6" class="ill-pil" fill="none"/><g><rect x="150" y="16" width="104" height="18" rx="5" class="ill-vit"/><text x="158" y="29" class="ill-txt">riktlinjer.md</text><rect x="150" y="40" width="104" height="18" rx="5" class="ill-bla"/><text x="158" y="53" class="ill-txt-v">rapportmall.md</text><rect x="150" y="64" width="104" height="18" rx="5" class="ill-vit"/><text x="158" y="77" class="ill-txt">forra-rapporten.md</text><rect x="150" y="88" width="104" height="18" rx="5" class="ill-vit"/><text x="158" y="101" class="ill-txt">kunden.md</text></g></svg></div><h3>Underlaget en gång, inte varje chatt</h3><p>Riktlinjer, mallen och förra rapporten görs om till text en gång. Sedan hittar Claude rätt avsnitt själv, och du slutar ladda upp samma PDF:er.</p></div>
<div class="vr"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Utan projekt läses allt vid varje fråga, med projekt bara några filer"><text x="14" y="30" class="ill-txt-m">Alla uppladdade filer, varje chatt</text><rect x="14" y="38" width="232" height="16" rx="8" class="ill-gra"/><text x="14" y="80" class="ill-txt-b">Bara avsnitten uppgiften gäller</text><rect x="14" y="88" width="232" height="16" rx="8" class="ill-spar"/><rect x="14" y="88" width="46" height="16" rx="8" class="ill-bla"/></svg></div><h3>Bara det uppgiften gäller</h3><p>Utan projekt läses varje uppladdad fil från början, i varje chatt. Med uppdragsmappen läser Claude bara det uppgiften behöver, så användningen räcker längre.</p></div>
<div class="vr"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Utan projekt kostar varje fråga mycket. Med projekt kostar set-upen en gång, sedan lite per fråga"><text x="14" y="22" class="ill-txt-m">Utan projekt</text><text x="146" y="22" class="ill-txt-b">Med projekt</text><rect x="18" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="35" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="52" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="69" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="86" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="103" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="146" y="30" width="15" height="72" rx="3" class="ill-bla"/><rect x="168" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="185" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="202" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="219" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="236" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><path d="M14 104H118M142 104H250" stroke="#d5dae4" stroke-width="1.5"/><text x="153" y="116" text-anchor="middle" class="ill-txt-b">set-up</text><text x="210" y="116" text-anchor="middle" class="ill-txt-m">varje fråga</text><text x="66" y="116" text-anchor="middle" class="ill-txt-m">varje fråga</text></svg></div><h3>Set-upen kostar en gång</h3><p>Första chatten läser in underlaget och kan ta en del av din användning för stunden. Gör den när du inte behöver Claude de närmaste timmarna, <a href="../12-anvandningen-och-priset/#vad-du-redan-betalar-for">om gränserna</a>. Sedan görs det inte om.</p></div>
</div>
</div>

## Mer om det här

<details class="note" id="jobbet-och-det-privata" markdown>
<summary>Jobbet och det privata</summary>

Tre saker kan kallas hjärnor. Bara den första behövs.

| | Vem äger den | Vad finns där | Vem läser |
|---|---|---|---|
| **Project brain**, uppdragsmappen | Uppdraget, alltså bolaget | Underlaget som text, originalen orörda | Projektet, kollegor och chefen |
| **Company brain**, om det finns | Bolaget | Gemensamma mallar, rutiner och läget i bolaget | Projektet läser, men ändrar inget |
| **Second brain**, valfritt | Du | Hur du jobbar och vill ha hjälp | Dina egna projekt |

Inget kopieras från jobbet till ditt eget. Alla arbetsgivare har inte ett company brain, och då räcker uppdragsmappen. Hur ett bolag med ett sådant hänger ihop visar [Eget företag](eget-bolag.md#hur-ett-bolag-med-company-brain-hanger-ihop). Orden förklaras i [ordlistan](ordlista.md#project-brain).

</details>

<details class="note" id="microsoft-365" markdown>
<summary>Om ni använder Microsoft 365</summary>

Arbetar ni i Outlook, Teams och SharePoint kan Claude läsa din mejl, din kalender och dina filer genom en koppling, i stället för att du kopierar in dem. Den ser bara det du själv kommer åt. Vad du kan göra på egen hand beror på vilket Microsoft-konto det är:

| | Privat konto | Jobbets konto |
|---|---|---|
| **Vem slår på det** | Du själv | It-avdelningen godkänner kopplingen en gång för hela bolaget. Det gäller även om du har Claude privat. |
| **Mejl och kalender** | Läsa och söka i Outlook | Läsa och söka i Outlook, och se när ett möte passar |
| **Filer** | Din egen OneDrive | OneDrive och SharePoint: Word, Excel, PowerPoint, PDF och textfiler |
| **Teams** | Nej | Chattar och kanaler. Utskrifter av möten om it har slagit på dem. |
| **Skicka och ändra** | Ja | Om it har skrivverktygen på. Lägger bolaget till kopplingen nu är de på från början. |

Claude frågar innan den skickar eller ändrar, utom i läget Auto eller när du har valt Always allow. Vill du godkänna varje mejl själv, välj Manual om du har det valet i rutan där du skriver. Mer om det: [Dina uppgifter och säkerhet](sakerhet.md#vad-far-en-koppling-lasa-och-gora).

**Så frågar du it-avdelningen:** "Jag vill använda Claudes koppling till Microsoft 365. Är den godkänd hos oss, och får jag använda den med jobbets mejl och filer?" Är svaret nej fungerar projektet ändå. Då laddar du ned det du får kopiera till uppdragsmappen, som i diagrammet ovan.

!!! info "Läget januari 2027"
    Kopplingen finns i alla abonnemang. Den som godkänner den för ett jobbkonto är en global administratör i Microsoft Entra. Ett privat Microsoft-konto går att koppla till Free, Pro, Max och Ultra. På Team och Enterprise slår dessutom en ägare av Claude-kontot på den i organisationens inställningar. Skrivverktygen är på från början hos organisationer som lade till kopplingen efter den 9 november 2026, och it kan stänga av dem ett och ett. OneNote går inte att läsa, och Claude kan inte bifoga filer i mejl den vägen.

    Källor, lästa 1 januari 2027: [Set up the Microsoft 365 connector](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector) och [säkerhetsguiden för kopplingen](https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide). Det ändras, kontrollera själv.

Använder ni Google på jobbet finns motsvarande kopplingar till Gmail, Kalender och Drive.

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

Flera projekt, ett second brain som bara du läser och schemalagda uppgifter som veckorapporten. Second brain ligger i ett verktyg som jobbet tillåter, här OneDrive. Bolagets material stannar i bolagets verktyg. Det växer ett steg i taget, när du behöver det: [kapitel 04](04-hur-systemet-vaxer.md).

--8<-- "anstalld/n1.html"

</details>

Hur Claude lär sig hur du lär dig: [Individanpassad inlärning](10-individanpassad-inlarning.md).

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
