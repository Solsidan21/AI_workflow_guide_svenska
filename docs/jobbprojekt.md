---
hide:
  - navigation
  - toc
---

# Anställd: ett projekt per uppdrag

*Ett uppdrag, ett projekt och underlaget i en form som Claude läser bra. Samma upplägg som en kurs, med jobbets regler.*

!!! abstract "Kort version"
    - Kolla först vad din arbetsgivare tillåter, och använd jobbets konto om det finns ett.
    - Skapa ett projekt för uppdraget, kunden eller rollen och klistra in prompten längst ner i en ny chatt i projektet.
    - Underlaget görs om till Markdown en gång. Originalen ligger kvar där de ligger.
    - Ditt eget system hålls skilt från jobbets.

## Känner du igen dig?

- Du klistrar in **samma bakgrund om kunden eller uppdraget** i början av varje chatt.
- Du laddar upp **PDF:er**, som riktlinjerna, mallen eller förra rapporten, om och om igen.
- Claude skriver bra, men **inte i ert format eller med era begrepp**.
- Underlaget ligger i **mejl, OneDrive och tre olika mappar**, och du klistrar in det bit för bit.
- Du är den enda i teamet som använder AI på riktigt, och **ingen annan kan ta över** det du byggt.

Det är samma problem som för en student med PDF:er: Claude får underlaget på nytt varje gång, i en form som inte är gjord för den. Mer i [kapitel 01](01-fran-chatt-till-system.md#pdf-problemet).

## Först: vad får du göra?

| Fråga | Varför |
|---|---|
| Har arbetsplatsen regler för AI? | De gäller före allt i den här guiden. Fråga din chef om du inte vet. |
| Har jobbet ett eget konto, till exempel Claude Team eller Enterprise? | Använd det för jobbet. Lägg inte kunders eller kollegors uppgifter i ditt privata konto. |
| Vilket underlag får du kopiera till en mapp på datorn? | Det som inte får flyttas läser Claude där det ligger, om det går, eller inte alls. |

## Så ser det ut

Scrolla, så zoomar diagrammet in en nivå i taget. Exemplet är påhittat: en analytiker med ett kunduppdrag.

<div class="zoom" markdown>

<div class="zoom-steg" id="anstalld" markdown>

<p class="niva">Nivå 1 · hela upplägget</p>

### På jobbet

Så kan det se ut när upplägget har vuxit: ett projekt per uppdrag, ett för möten och uppföljning och ett för din egen utveckling, plus schemalagda uppgifter som morgonbrevet och veckorapporten. I mitten ligger **arbetsanteckningar** i OneDrive som bara du läser, och en **förvaltare** som håller ordning på dem. Till höger kopplingarna till Outlook, kalender, SharePoint, Teams och bolagets system.

Gränsen går vid din setup på jobbet. Bolagets material stannar i bolagets verktyg, och ingenting lämnar bolaget utan dig. Du börjar inte här. Du börjar med ett uppdrag: [Hur systemet växer](04-hur-systemet-vaxer.md).

--8<-- "anstalld/n1.html"

</div>

<div class="zoom-steg" id="anstalld-projekt" markdown>

<p class="niva">Nivå 2 · ett projekt</p>

### Ett uppdrag

Ett projekt har fyra delar: **instruktioner** med bolagets format och dina regler, ett **minne** med kunden, frågan och vem som granskar, **arbetsytan** där analysen och mötena sker och **uppdragsmappen** i SharePoint med originalen. Projektet läser bolagets mallar och läget från arbetsanteckningarna, och skriver tillbaka läget och att göra-listan.

Det här är det enda du sätter upp från början, och projektet slutar när uppdraget är levererat. Delarna förklaras i [Byggstenarna](02-byggstenarna.md).

--8<-- "anstalld/anstalld-projekt-n2.html"

</div>

<div class="zoom-steg" id="anstalld-yta" markdown>

<p class="niva">Nivå 3 · inuti projektet</p>

### Var arbetet sker

Tre platser, samma för alla uppgifter. I **trådarna** pratar du med Claude. I **artefakterna** ligger det du tittar på, som arbetsplanen och sammanfattningarna. I **uppdragsmappen** sparas det som ska finnas kvar, med historik, så att kollegorna når det.

Chefen granskar och du lämnar över till kunden. Kollegorna läser det färdiga i SharePoint. Hur uppgifterna går till visas längre ner. Mer i [Var saker ligger](06-var-saker-ligger.md).

--8<-- "anstalld/anstalld-projekt-n3.html"

</div>

</div>

## Vilka arbetsuppgifter har uppdraget?

Tre återkommande uppgifter. Varje uppgift är ett spår från underlag till slutprodukt. Etiketten säger var varje del ligger.

--8<-- "anstalld/anstalld-projekt-moment-analys.html"

--8<-- "anstalld/anstalld-projekt-moment-presentation.html"

--8<-- "anstalld/anstalld-projekt-moment-mote.html"

## Vem gör vad, steg för steg

Diagrammen ovan visar vad som finns. Flödesdiagrammen visar vem som gör vad, och i vilken ordning. Samma varv återkommer i alla projekt: [Varven](05-varven.md).

--8<-- "anstalld/anstalld-projekt-flode-sa-startar-ett-uppdrag.html"

--8<-- "anstalld/anstalld-projekt-flode-sa-levereras-det.html"

Arbetet går i faser, och alla behövs inte alltid. Först uppdraget: vad som ska fram och för vem, bekräftat av chefen eller kunden. Sedan underlaget: siffror från systemen, rapporter och intervjuer, där en kollega kan säga om det räcker. Därefter bearbetning och slutsats, en kalkyl eller jämförelse och en rekommendation som chefen prövar. Sist utformning och leverans: rapport, presentation eller mejl, och mötet eller beslutet. I varje fas bestämmer du och Claude föreslår, förklarar och gör utkast. Ni bollar tills du är nöjd, sedan får någon annan titta innan du går vidare.

## Sammanfattning

| Nivå | Det du ser | Det du gör |
|---|---|---|
| Hela upplägget | Projekt, arbetsanteckningar, förvaltare, kopplingar | Inget än. Det växer fram. |
| Ett projekt | Instruktioner, minne, arbetsyta, uppdragsmapp | Skapar projektet och kör prompten |
| Arbetsytan | Trådar, artefakter, uppdragsmappen | Arbetar i trådar, sparar i mappen |
| Arbetsuppgifterna | Ett spår per uppgift | Analyserar, presenterar och håller möten |

**Det här får du efter första chatten:** underlaget som Markdown (riktlinjer, mallar och det uppdraget bygger på), instruktioner med era begrepp, ert format och vad Claude inte får göra, och en prompt för din första riktiga arbetschatt.

## Så kommer du igång

1. **Skapa ett projekt** och döp det efter uppdraget, kunden eller rollen. Lägg inte in några filer eller instruktioner än.
2. **Klistra in prompten** i en ny chatt i projektet. Stryk det som inte stämmer och fyll i resten.

<div class="startprompt" markdown>

```text
Hjälp mig sätta upp det här projektet för mitt jobb. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md

Bakgrund:
- Mall: jobbprojekt
- Projektet är: nytt och tomt / redan i bruk, med filer uppladdade
- Uppdraget, kunden eller rollen:
- Arbetsplatsens regler för AI, om jag vet dem:
```

</div>

Claude frågar vad som är tillåtet innan den rör något, säger vad du ska samla och skriver projektets instruktioner sist.

**Har du redan ett projekt för uppdraget?** Använd samma prompt och skriv "redan i bruk". Claude går först igenom det som finns och frågar innan den ändrar något.

## Uppdragsmappen är ett project brain

Mappen är allt projektet arbetar utifrån: originalen orörda och samma innehåll som Markdown. Det är uppdragets project brain. Ett bolag kallar samma sak sitt company brain.

Det som gäller dig som person, till exempel hur du vill ha svar och vad du håller på med privat, hör till ditt eget system. Det som gäller jobbet stannar på jobbet. Inget kopieras mellan dem.

I dag har oftast bara du ett eget system. Bolagets källor är inte strukturerade för det, och kollegorna arbetar inte mot samma underlag. När fler vill arbeta så här behöver ni en gemensam nivå. Hur det kan se ut visar [Företagare](eget-bolag.md#hur-ett-bolag-med-company-brain-hanger-ihop).

??? begrepp "Begrepp: Project brain"
    --8<-- "project-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#project-brain)

---

Fler mallar för arbetslivet finns i [bilagan](bilaga-arbetsliv.md). Nästa steg när uppdraget är igång: [Individanpassad inlärning](10-individanpassad-inlarning.md).

## Nästa varv

<div class="nasta-varv" markdown>

--8<-- "varv/liten-anstalld.html"

<div markdown>

**Uppdraget är ditt första varv.** Du sätter upp det, arbetar i det, ser vad som skaver och justerar. Nästa varv kommer när flera uppdrag behöver samma sak: gemensamma arbetsanteckningar.

Inget av det behöver du nu. [Så växer ett system, varv för varv](04-hur-systemet-vaxer.md)

</div>

</div>
