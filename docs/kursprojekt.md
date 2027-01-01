---
granskad: 2027-01-01
hide:
  - navigation
  - toc
---

# Plugget: ett projekt per kurs

<div class="sidordning" markdown>

<div class="sek-diagram" markdown>

<div class="zoom zoom-forst" markdown>

<div class="zoom-steg forsta" id="student-oversikt" markdown>

<p class="lofte">Kursen ligger som text i ett projekt. Du slipper ladda upp föreläsningarna igen, och en kort fråga räcker.</p>

Så ser det ut utan projekt: varje chatt börjar från noll. Scrolla, så visar vi skillnaden.

<p class="liten">För dig som laddar upp föreläsningsbilderna inför varje pass, eller förklarar kursen i början av varje chatt.</p>

<p class="hoppa"><a href="#sa-kommer-du-igang"><b>Hoppa direkt till prompten</b></a>. Det tar några minuter av din tid, helst vid en dator.</p>

--8<-- "student/student-oversikt-utan.html"

</div>

<div class="zoom-steg" id="student-med" markdown>

<p class="niva">Med projekt</p>

### Ett projekt per kurs, i samma form

Varje kurs får ett eget projekt, och alla är byggda likadant. Siffrorna sitter på den del som ger vinsten. Har du flera kurser kan det som gäller alla, som hur du lär dig bäst, ligga på ett ställe som varje projekt läser. Så blir projekten ett system i stället för lösa chattar.

--8<-- "student/student-oversikt.html"

<ol class="vinst-lista">
<li><b>En kort fråga räcker.</b> Kursen är redan förklarad.</li>
<li><b>Svar som följer din kurs,</b> rätt kapitel och begrepp.</li>
<li><b>Anpassat efter examinationen,</b> tenta, inlämning eller presentation.</li>
<li><b>Mindre användning per fråga,</b> eftersom materialet redan är text.</li>
</ol>

</div>

<div class="zoom-steg" id="student-projekt" markdown>

<p class="niva">Steg 1 · ditt kursprojekt</p>

### Fyra delar, samma i alla kurser

**Instruktionerna** är dina regler: hur Claude ska hjälpa dig. **Kursmappen** är ditt material. **Arbetsytan** är chattarna där du pluggar. **Minnet** fyller Claude på själv, med kursfakta som datum och kursbok. Det streckade till vänster behöver du inte nu. Det är till för den som vill att [flera kurser](#har-du-flera-kurser) delar något.

<p class="liten">Så uppstår siffrorna från översikten: minnet och instruktionerna gör att en kort fråga räcker (1), kursmappen ger svar som följer kursen (2), instruktionerna läser hur kursen examineras (3) och materialet som text gör varje fråga billigare (4).</p>

--8<-- "student/student-projekt-n2-start.html"

</div>

<div class="zoom-steg" id="student-yta" markdown>

<p class="niva">Steg 2 · där du pluggar</p>

### En chatt per pass

Du pluggar i chattar, ett pass i taget. Studieplanen och övningsfrågorna öppnas bredvid chatten. Det som ska finnas kvar sparas i kursmappen, så nästa chatt vet var du är.

--8<-- "student/student-projekt-n3.html"

</div>

</div>

<details class="note" markdown>
<summary>Vem gör vad, steg för steg</summary>

Samma varv återkommer i alla projekt: [Varven](05-varven.md).

--8<-- "student/student-projekt-flode-sa-fylls-kursmappen.html"

--8<-- "student/student-projekt-flode-sa-tas-studieplanen-fram.html"

--8<-- "student/student-projekt-flode-sa-gar-ett-pass.html"

</details>

</div>

<div class="sek-start" markdown>

<div class="sa-gar" markdown>

<div markdown>

## Så kommer du igång

**Det går med ett gratiskonto**, med andra lärplattformar än Canvas och innan kursen har börjat. Har du Pro, skapa projektet i [Claude-appen på en dator](https://claude.ai/download). Där kan Claude läsa en mapp på datorn, och Claude visar hur du kopplar den.

1. **Skapa ett projekt** på [claude.ai/projects](https://claude.ai/projects) eller i appen, helst vid en dator, och döp det efter kursen. Inga filer eller instruktioner.
2. **Klistra in prompten** i en ny chatt i projektet. Fyll i kursen och lärosätet.
3. **Hämta filerna.** Claude säger vilka. Du loggar in själv på lärplattformen och laddar ned dem. På gratiskontot bifogar du dem sedan i chatten, de 20 viktigaste först. Skriv "klar", så skriver Claude om dem till text.

**Välj en stund när du inte behöver Claude till annat.** Första gången läses allt material. Det tar ofta under en halvtimme och kan göra slut på det du får använda Claude just då. Gränsen nollställs efter fem timmar, även på [gratiskontot](https://support.claude.com/en/articles/8114491-get-started-with-claude).

</div>

<div class="startprompt" markdown>

```text
Hjälp mig sätta upp det här projektet för en kurs. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/kursprojekt.md

Kursen:
Lärosäte:
```

</div>

</div>

<p class="liten" id="vad-gor-prompten">Länken i prompten är <a href="https://github.com/Solsidan21/AI_workflow_guide_svenska/blob/main/setup/kursprojekt.md">en vanlig text på svenska</a> som säger åt Claude hur kursen sätts upp. Claude läser det du laddar upp, mappar du godkänner och kursens sidor när du har loggat in. Den ändrar inte dina original och frågar aldrig efter lösenordet.</p>

<details class="note" id="passar-det-dig" markdown>
<summary>Redan ett projekt eller bara mobilen?</summary>

- **Redan ett projekt för kursen:** använd samma prompt där. Claude frågar innan den ändrar något.
- **Projektet är ett enda långt samtal i stället för en lista med chattar:** skriv prompten i samtalet.
- **Annan lärplattform än Canvas:** det fungerar så länge du kan ladda ned filerna.
- **Kursen har inte börjat:** gör det ändå. Claude tar det som är öppet, till exempel kursplanen, och fyller på när resten läggs upp.
- **Bara mobilen:** det går, men det är många filer att ladda ned och upp. Spara sidan till nästa gång du sitter vid en dator. Säg till Claude att du vill plugga på mobilen, så läggs texterna där mobilen når dem.

</details>

</div>

</div>

<div class="vinst-rad" markdown="0">
<h2 id="varfor-det-lonar-sig">Varför det lönar sig</h2>
<p class="vr-ingress">Diagrammet visar vad du vinner. Så här går det till i praktiken.</p>
<div class="vr-kort">
<div class="vr"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Högar av PDF:er blir en ordnad lista med textfiler"><g opacity=".55"><rect x="14" y="30" width="58" height="72" rx="6" class="ill-gra" transform="rotate(-8 43 66)"/><rect x="24" y="24" width="58" height="72" rx="6" class="ill-gra2" transform="rotate(5 53 60)"/><rect x="20" y="20" width="58" height="72" rx="6" class="ill-vit"/><text x="49" y="62" text-anchor="middle" class="ill-txt-m">PDF</text></g><path d="M100 60h34" class="ill-pil"/><path d="M128 54l7 6-7 6" class="ill-pil" fill="none"/><g><rect x="150" y="16" width="96" height="18" rx="5" class="ill-vit"/><text x="158" y="29" class="ill-txt">kap-03.md</text><rect x="150" y="40" width="96" height="18" rx="5" class="ill-bla"/><text x="158" y="53" class="ill-txt-v">kap-04.md</text><rect x="150" y="64" width="96" height="18" rx="5" class="ill-vit"/><text x="158" y="77" class="ill-txt">tenta-juni.md</text><rect x="150" y="88" width="96" height="18" rx="5" class="ill-vit"/><text x="158" y="101" class="ill-txt">tentaindex.md</text></g></svg></div><h3>PDF:er räcker inte</h3><p>Ligger föreläsningarna som PDF i projektet läser Claude dem bara delvis. Som text, en fil per kapitel, hittar Claude rätt sida och följer bokens beteckningar.</p></div>
<div class="vr"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Utan projekt läses allt vid varje fråga, med projekt bara några filer"><text x="14" y="30" class="ill-txt-m">Hela PDF:en, varje fråga</text><rect x="14" y="38" width="232" height="16" rx="8" class="ill-gra"/><text x="14" y="80" class="ill-txt-b">Bara filerna frågan gäller</text><rect x="14" y="88" width="232" height="16" rx="8" class="ill-spar"/><rect x="14" y="88" width="46" height="16" rx="8" class="ill-bla"/></svg></div><h3>Några små filer per fråga</h3><p>Utan projekt läses hela PDF:en vid varje fråga. Med kursmappen läser Claude bara filerna frågan gäller, så gränsen räcker längre i tentaveckan.</p></div>
<div class="vr"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Utan projekt kostar varje fråga mycket. Med projekt kostar set-upen en gång, sedan lite per fråga"><text x="14" y="22" class="ill-txt-m">Utan projekt</text><text x="146" y="22" class="ill-txt-b">Med projekt</text><rect x="18" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="35" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="52" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="69" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="86" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="103" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="146" y="30" width="15" height="72" rx="3" class="ill-bla"/><rect x="168" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="185" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="202" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="219" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="236" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><path d="M14 104H118M142 104H250" stroke="#d5dae4" stroke-width="1.5"/><text x="153" y="116" text-anchor="middle" class="ill-txt-b">set-up</text><text x="210" y="116" text-anchor="middle" class="ill-txt-m">varje fråga</text><text x="66" y="116" text-anchor="middle" class="ill-txt-m">varje fråga</text></svg></div><h3>Set-upen kostar en gång</h3><p>Första chatten läser hela kursen och kan ta mycket av din användning för stunden. Gör den när du inte behöver Claude de närmaste timmarna, <a href="../12-anvandningen-och-priset/#vad-du-redan-betalar-for">på Pro nollställs gränsen efter fem timmar</a>. Sedan fyller du bara på med det som är nytt.</p></div>
</div>
</div>

## Mer om det här

<details class="note" id="det-har-far-du" markdown>
<summary>Det här får du</summary>

En mapp med kursen som text som Claude läser snabbt, och instruktioner som säger var allt ligger. Mappen ligger på din dator eller bland projektets filer. På gratisplanen blir det i stället några samlade textfiler i projektet, med det viktigaste först.

```text
Kurskod/
├── 00_index/         översikt och tentaindex: vilka ämnen som återkommer
├── 01_kursmaterial/  kursplan, föreläsningar och övningar
├── 02_bok/           boken, ett kapitel per fil
├── 05_tentor/        gamla tentor med lösningar
├── _original/        filerna du laddade ned, orörda
└── CLAUDE.md         vad som ligger var
```

Sedan kan du fråga kort:

- "Vilka ämnen kommer oftast på tentan?"
- "Förklara kapitel 4 med ett exempel från föreläsningen."
- "Rätta min lösning på uppgift 3 mot facit."
- "Förhör mig på kapitel 2, en fråga i taget, tills jag kan alla namn."

Så gick det till för min egen kurs: [En ny kurs på en eftermiddag](07-satta-upp-ett-projekt.md#en-ny-kurs-pa-en-eftermiddag).

</details>

<details class="note" id="har-du-flera-kurser" markdown>
<summary>Har du flera kurser?</summary>

Då kan kurserna dela ett **second brain**: en profil med hur du lär dig och en fil med terminens alla datum, som varje kursprojekt läser. Du slipper säga samma sak i varje kurs, och Claude ser hela terminen. Pluggar du bara en kurs behöver du det inte.

<details class="note" markdown>
<summary>Prompten för den lätta versionen</summary>

Klistra in den i en ny chatt i det kursprojekt du använder mest.

<div class="startprompt" markdown>

```text
Hjälp mig skapa ett second brain för plugget, den lätta versionen. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/second-brain.md

Mina kurser: (valfritt, Claude hittar kursmapparna annars)
```

</div>

Du får `profil.md` och `terminen.md` i ett privat repo på GitHub, eller i en gemensam mapp på datorn om du hellre vill det, och en rad att lägga i varje kursprojekts instruktioner. Har du aldrig använt GitHub står det steg för steg i [GitHub från noll](github.md). Mer än så behövs inte förrän det skaver: [kapitel 04](04-hur-systemet-vaxer.md#dags-for-ett-second-brain).

</details>

<details class="note" markdown>
<summary>Så kan det se ut efter en termin</summary>

Ett projekt per kurs och några till, till exempel för sommarjobbet. I mitten ett second brain som alla läser, och en förvaltare som håller ordning på det. Det växer ett steg i taget, när du behöver det: [kapitel 04](04-hur-systemet-vaxer.md).

--8<-- "student/n1.html"

</details>

</details>

<details class="note" id="ett-storre-arbete" markdown>
<summary>Ett större arbete</summary>

Ett examensarbete eller en uppsats görs i faser, med respons efter varje fas. Samma projekt fungerar. Be din Claude lägga in faserna när du börjar.

<details class="note" markdown>
<summary>Så går ett större arbete till</summary>

<div class="diagram bred" markdown="0">
<figure>
<div class="scroll"><svg viewBox="0 0 770 150" role="img" aria-labelledby="fast"><title id="fast">Examensarbetets sju faser med respons efter varje fas</title><rect class="box" x="8" y="18" width="98" height="58" rx="10"/><text class="t" x="57" y="44" text-anchor="middle" style="font-size:12.5px">1. Ämne</text><text class="s" x="57" y="62" text-anchor="middle">och fråga</text><path class="rule" d="M107 47H114" stroke-width="2"/><path d="M111 43L115 47L111 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M57 90L65 98L57 106L49 98Z"/><rect class="box" x="116" y="18" width="98" height="58" rx="10"/><text class="t" x="165" y="44" text-anchor="middle" style="font-size:12.5px">2. Data</text><text class="s" x="165" y="62" text-anchor="middle">hitta, tolka</text><path class="rule" d="M215 47H222" stroke-width="2"/><path d="M219 43L223 47L219 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M165 90L173 98L165 106L157 98Z"/><rect class="box" x="224" y="18" width="98" height="58" rx="10"/><text class="t" x="273" y="44" text-anchor="middle" style="font-size:12.5px">3. Metod</text><text class="s" x="273" y="62" text-anchor="middle">och analys</text><path class="rule" d="M323 47H330" stroke-width="2"/><path d="M327 43L331 47L327 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M273 90L281 98L273 106L265 98Z"/><rect class="box" x="332" y="18" width="98" height="58" rx="10"/><text class="t" x="381" y="44" text-anchor="middle" style="font-size:12.5px">4. Resultat</text><text class="s" x="381" y="62" text-anchor="middle">tolkning</text><path class="rule" d="M431 47H438" stroke-width="2"/><path d="M435 43L439 47L435 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M381 90L389 98L381 106L373 98Z"/><rect class="box" x="440" y="18" width="98" height="58" rx="10"/><text class="t" x="489" y="44" text-anchor="middle" style="font-size:12.5px">5. Text</text><text class="s" x="489" y="62" text-anchor="middle">diskussion</text><path class="rule" d="M539 47H546" stroke-width="2"/><path d="M543 43L547 47L543 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M489 90L497 98L489 106L481 98Z"/><rect class="box" x="548" y="18" width="98" height="58" rx="10"/><text class="t" x="597" y="52" text-anchor="middle" style="font-size:12.5px">6. Inlämning</text><path class="rule" d="M647 47H654" stroke-width="2"/><path d="M651 43L655 47L651 51" class="rule" fill="none" stroke-width="2"/><path class="balf" d="M597 90L605 98L597 106L589 98Z"/><rect class="box" x="656" y="18" width="98" height="58" rx="10"/><text class="t" x="705" y="52" text-anchor="middle" style="font-size:12.5px">7. Presentation</text><path class="balf" d="M705 90L713 98L705 106L697 98Z"/><path class="faint" d="M20 122H750"/><text class="s" x="385" y="142" text-anchor="middle">Respons efter varje fas, från handledare, kamrater eller opponent. Den kan skicka dig tillbaka en fas.</text></svg></div>
<figcaption><b>Sju faser från ämne till presentation</b>Faserna följer samma ordning som en vetenskaplig text: inledning, metod, resultat och diskussion.</figcaption>
</figure>
</div>

- **Du styr i varje steg.** Claude föreslår frågor, hittar källor, förklarar metoder och gör utkast. Du väljer ämne och metod, tolkar resultaten och skriver om varje stycke tills det är ditt. Att låta Claude göra allt är fusk.
- **Uppsättningen görs en gång:** ett projekt, riktlinjer och mall som Markdown, och en plan med faser och datum som handledaren godkänner.
- **Varje fas får en egen chatt.** Ni bollar tills du är nöjd, handledaren eller en kamrat ger respons, och Claude loggar att fasen är klar.
- **I grupp** har var och en sitt eget projekt och styr sin del. Den gemensamma arbetsytan har jag inget färdigt svar på än.

Samma form passar rapporter på jobbet och stora beslut hemma: se [Jobbet](jobbprojekt.md) och [Privatlivet](privatliv.md).

</details>

</details>

<details class="note" id="nasta-steg" markdown>
<summary>Nästa steg</summary>

<div class="vaxer-sa" markdown>

--8<-- "stegen/student.html"

<div markdown>

**Du börjar med steg 1.** Du sätter upp kursprojektet, pluggar i det, ser vad som skaver och justerar. Det är ett varv. Har du flera kurser kan de dela din profil och terminens datum: [Har du flera kurser?](#har-du-flera-kurser)

Inget av det behöver du nu. [Så växer ett system, varv för varv](04-hur-systemet-vaxer.md)

</div>

</div>

- **Plugga med Claude:** hur Claude lär sig hur du lär dig, i [kapitel 08](10-individanpassad-inlarning.md).
- **Nästa kurs:** samma prompt i ett nytt projekt.
- **Ord du inte känner igen:** [Ordlistan](ordlista.md), till exempel [Markdown](ordlista.md#markdown) och [project brain](ordlista.md#project-brain), som är vad kursmappen kallas.

</details>
