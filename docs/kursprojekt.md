---
hide:
  - navigation
  - toc
---

# Student: ett projekt per kurs

*Claude som kan din kurs. Det tar några minuter av din tid, och sedan räcker en kort fråga hela terminen.*

<p class="fakta"><span><b>Några minuter</b> av din tid</span><span><b>Hela terminen</b> med samma projekt</span><span><b>Mindre användning</b> per fråga</span></p>

För dig som laddar upp föreläsningsbilderna inför varje pass, eller förklarar kursen i början av varje chatt.

<div class="sa-gar" markdown>

<div markdown>

## Så kommer du igång

1. **Skapa ett projekt** i [Claude-appen på datorn](https://claude.ai/download) och döp det efter kursen. Inga filer eller instruktioner.
2. **Klistra in prompten** i en ny chatt i projektet. Fyll i kursen och lärosätet.
3. **Logga in** på lärplattformen när Claude ber om det och klicka på länkarna Claude ger dig. Skriv "klar" när filerna är nedladdade, så sorterar Claude dem medan du gör annat.

Har du redan ett projekt för kursen? Använd samma prompt där. Claude frågar innan den ändrar något.

</div>

<div class="startprompt" markdown>

```text
Hjälp mig sätta upp det här projektet för en kurs. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/kursprojekt.md

Kursen:
Lärosäte:
- Examinerande moment: (valfritt, Claude hittar dem annars)
```

</div>

</div>

<p class="liten">Bara webbläsaren? Det går också, men då laddar du själv ned filerna och upp dem i projektet.</p>

## Det här får du

En mapp på datorn med hela kursen som text som Claude läser snabbt, och instruktioner som säger var allt ligger.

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

Så gick det till för min egen kurs: [En ny kurs på en eftermiddag](07-satta-upp-ett-projekt.md#en-ny-kurs-pa-en-eftermiddag).

## Varför det lönar sig

| | Utan kursprojekt | Med kursprojekt |
|---|---|---|
| **Svaren** | Bygger på PDF:er som Claude bara delvis har läst | Följer kursens bok, beteckningar och gamla tentor |
| **Din tid** | Du förklarar kursen och ni går fram och tillbaka | En kort fråga räcker, och tiden går till att plugga |
| **Användningen** | Hela PDF:en läses om vid varje fråga | Claude läser bara de filer frågan gäller |

<details class="note" markdown>
<summary>Setupen är en investering i användning</summary>

Första chatten läser hela kursen och skriver om den. Det kostar en del av din användning, och med en stor kurs kan du slå i taket för stunden. Gör den när du inte behöver Claude de närmaste timmarna: den gränsen nollställs efter fem timmar, se [kapitel 10](12-anvandningen-och-priset.md#vad-du-redan-betalar-for). Arbetet behöver inte göras om. Sedan läser varje pluggchatt några små filer i stället för hela kursen, så risken att slå i taket när du pluggar blir mycket mindre.

</details>

## Hur examineras kursen?

Välj det som stämmer. Claude läser också ut det ur kursplanen, så valet behövs inte, men det skrivs in i prompten ovan.

<div class="moment-val" markdown="0"><button type="button" data-moment="skriftlig-tenta" aria-pressed="false">Skriftlig tenta</button><button type="button" data-moment="hemtenta-eller-essa" aria-pressed="false">Hemtenta eller essä</button><button type="button" data-moment="inlamningsuppgift" aria-pressed="false">Inlämningsuppgift</button><button type="button" data-moment="presentation" aria-pressed="false">Presentation</button><button type="button" data-moment="muntlig-tenta" aria-pressed="false">Muntlig tenta</button><button type="button" data-moment="laboration" aria-pressed="false">Laboration</button></div>

<ul class="mom-rader">
<li class="mom-rad" data-moment="skriftlig-tenta"><b>Skriftlig tenta:</b> Claude gör ett tentaindex av gamla tentor, övar med frågor i tentans stil och rättar mot facit.</li>
<li class="mom-rad" data-moment="hemtenta-eller-essa"><b>Hemtenta eller essä:</b> Claude granskar dina utkast mot bedömningskriterierna. Texten skriver du.</li>
<li class="mom-rad" data-moment="inlamningsuppgift"><b>Inlämningsuppgift:</b> Claude går igenom instruktionen och kriterierna med dig och ger respons, utan att lösa uppgiften åt dig.</li>
<li class="mom-rad" data-moment="presentation"><b>Presentation:</b> Claude hjälper dig hitta budskapet och övar med frågor från publiken.</li>
<li class="mom-rad" data-moment="muntlig-tenta"><b>Muntlig tenta:</b> Claude låter dig förklara och ställer följdfrågor.</li>
<li class="mom-rad" data-moment="laboration"><b>Laboration:</b> Claude går igenom instruktionen i förväg och hjälper dig felsöka data och resonemang.</li>
</ul>

<details class="note" markdown>
<summary>Se varje moment som diagram</summary>

Varje moment är ett spår från underlag till slutprodukt. Etiketten säger var varje del ligger.

--8<-- "student/student-projekt-moment-skriftlig-tenta.html"
--8<-- "student/student-projekt-moment-hemtenta-eller-essa.html"
--8<-- "student/student-projekt-moment-inlamningsuppgift.html"
--8<-- "student/student-projekt-moment-presentation.html"
--8<-- "student/student-projekt-moment-muntlig-tenta.html"
--8<-- "student/student-projekt-moment-laboration.html"

</details>

<details class="note" markdown>
<summary>Vem gör vad, steg för steg</summary>

Samma varv återkommer i alla projekt: [Varven](05-varven.md).

--8<-- "student/student-projekt-flode-sa-fylls-kursmappen.html"

--8<-- "student/student-projekt-flode-sa-tas-studieplanen-fram.html"

--8<-- "student/student-projekt-flode-sa-gar-ett-pass.html"

</details>

## Har du flera kurser?

Då kan kurserna dela ett **second brain**: en profil med hur du lär dig och en fil med terminens alla datum, som varje kursprojekt läser. Du slipper säga samma sak i varje kurs, och Claude ser hela terminen. Pluggar du bara en kurs behöver du det inte.

<details class="note" markdown>
<summary>Prompten för den lätta versionen, några minuter</summary>

Klistra in den i en ny chatt i det kursprojekt du använder mest.

<div class="startprompt" markdown>

```text
Hjälp mig skapa ett second brain för plugget, den lätta versionen. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/second-brain.md

Mina kurser: (valfritt, Claude hittar kursmapparna annars)
```

</div>

Du får `profil.md` och `terminen.md` i en gemensam mapp, och en rad att lägga i varje kursprojekts instruktioner. Mer än så behövs inte förrän det skaver: [kapitel 04](04-hur-systemet-vaxer.md#dags-for-ett-second-brain).

</details>

## Så kan det se ut efter en termin

Scrolla, så zoomar diagrammet in från helheten till ett kursprojekt. Du börjar med nivå 2, ett projekt. Resten kommer när du behöver det.

<div class="zoom" markdown>

<div class="zoom-steg" id="student" markdown>

<p class="niva">Nivå 1 · hela upplägget</p>

### Efter en termin

Ett projekt per kurs och några till, till exempel för sommarjobbet. I mitten ett second brain som alla läser, och en förvaltare som håller ordning på det. Till höger kopplingarna till mejl, kalender och kursmapparna. Så växer det: [kapitel 04](04-hur-systemet-vaxer.md).

--8<-- "student/n1.html"

</div>

<div class="zoom-steg" id="student-projekt" markdown>

<p class="niva">Nivå 2 · ett projekt</p>

### Ett kursprojekt

Det enda du sätter upp från början: instruktioner, ett minne med kursfakta, platsen där du pluggar och kursmappen. Delarna förklaras i [Byggstenarna](02-byggstenarna.md).

--8<-- "student/student-projekt-n2.html"

</div>

<div class="zoom-steg" id="student-yta" markdown>

<p class="niva">Nivå 3 · inuti projektet</p>

### Var arbetet sker

Du pluggar i chattar, ett pass i taget. Det du tittar på, som studieplanen, ligger bredvid chatten. Det som ska finnas kvar sparas i kursmappen. Mer i [Var saker ligger](06-var-saker-ligger.md).

--8<-- "student/student-projekt-n3.html"

</div>

</div>

## Ett större arbete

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

Samma form passar rapporter på jobbet och stora beslut hemma: se [Anställd](jobbprojekt.md) och [Privatperson](privatliv.md).

</details>

## Nästa steg

- **Plugga med Claude:** hur Claude lär sig hur du lär dig, i [kapitel 08](10-individanpassad-inlarning.md).
- **Nästa kurs:** samma prompt i ett nytt projekt.
- **Ord du inte känner igen:** [Ordlistan](ordlista.md), till exempel [Markdown](ordlista.md#markdown) och [project brain](ordlista.md#project-brain), som är vad kursmappen kallas.
