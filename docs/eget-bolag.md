---
hide:
  - navigation
  - toc
---

# Företagare: eget företag eller ledning

*Ett arbetsflöde i taget, och ett company brain som växer fram när fler delar behöver samma sak.*

!!! abstract "Kort version"
    - Välj **ett arbetsflöde** som tar mycket tid, till exempel ekonomin, offerter eller kundfrågor.
    - Skapa ett projekt för det och klistra in prompten längst ner. Underlaget blir Markdown, med originalen kvar orörda.
    - När fler delar av bolaget behöver samma regler och underlag blir det bolagets **company brain**.
    - Varje person har kvar sitt eget system. Bolaget äger bara det gemensamma.

## Känner du igen dig?

- Du laddar upp **PDF:er** eller klistrar in samma offertmall, prislista eller kundinfo i chatten varje gång.
- Det viktigaste om hur ni gör sitter **i ditt huvud och i din mejl**.
- De anställda använder AI **var för sig**, med olika verktyg och olika resultat.
- Ni betalar för **flera AI-tjänster** som gör ungefär samma sak.
- Ett svar från Claude är bra, men **ingen vet vilket underlag det bygger på**.

## Så ser det ut

Scrolla, så zoomar diagrammet in en nivå i taget. Exemplet är ett påhittat litet bolag, byggt som mitt eget upplägg.

<div class="zoom" markdown>

<div class="zoom-steg" id="smaforetagare" markdown>

<p class="niva">Nivå 1 · hela upplägget</p>

### Ett litet bolag

Så kan det se ut när upplägget har vuxit: ett projekt per del av bolaget (försäljning och kunder, ekonomi, marknadsföring, leverans) och schemalagda uppgifter som morgonbrev, mejlkoll och fakturakoll på måndagar. I mitten ligger bolagets **company brain** som alla projekt läser och skriver i (en gemensam plats för regler, kunder och priser), och en **förvaltare**, det projekt som ensamt får ändra där och tar emot förslag från de andra. Till höger kopplingarna till mejl, kalender, bokföringssystem och betalningar.

Det är samma tre regler som för en person: **läs därifrån, skriv där du äger, kopiera aldrig.** Varje del av bolaget skriver bara det den äger, så att det finns en skrivare per dokument. Bolaget äger det gemensamma. Varje person har kvar sitt eget system, och det du som ägare vill ha för egen del hör dit.

Du börjar inte här. Du börjar med ett arbetsflöde, och resten kommer när fler behöver samma sak: [Hur systemet växer](04-hur-systemet-vaxer.md).

--8<-- "smaforetagare/n1.html"

</div>

<div class="zoom-steg" id="smaforetagare-projekt" markdown>

<p class="niva">Nivå 2 · ett projekt</p>

### Ekonomiprojektet

Ett projekt har fyra delar: **instruktioner** för hur bolaget bokförs, ett **minne** med leverantörer och återkommande poster, **arbetsytan** där bokföring och fakturering sker och **underlaget** med kvitton och fakturor som filer. Projektet läser regler, kunder och priser från company brain och skriver tillbaka månadens siffror och vad som ska göras.

Det här är det enda du sätter upp från början, för det arbetsflöde som tar mest tid. Delarna förklaras i [Byggstenarna](02-byggstenarna.md).

--8<-- "smaforetagare/smaforetagare-projekt-n2.html"

</div>

<div class="zoom-steg" id="smaforetagare-yta" markdown>

<p class="niva">Nivå 3 · inuti projektet</p>

### Var arbetet sker

Tre platser, samma för alla uppgifter. I **trådarna** pratar du med Claude, och där tas avvikelser, frågor om konton och påminnelser upp. Som **förslag** ligger konteringar och fakturautkast i bokföringssystemet och väntar på ditt ja. I **bokföringen**, huvudboken, ligger det som är klart: verifikat, skickade fakturor och momsdeklarationer.

Inget bokförs eller skickas förrän du har godkänt. Betalningar via banken och momsen går genom dig. Mer i [Var saker ligger](06-var-saker-ligger.md).

--8<-- "smaforetagare/smaforetagare-projekt-n3.html"

</div>

</div>

## Vilka uppgifter återkommer?

Ekonomin är samma uppgifter varje månad. Välj de du vill se. Diagrammen nedan visar bara dem, och valet skrivs in i prompten längst ner.

<div class="moment-val" data-rad="- Uppgifter:" markdown="0"><button type="button" data-moment="lopande-bokforing" aria-pressed="false">Löpande bokföring</button><button type="button" data-moment="fakturering" aria-pressed="false">Fakturering</button><button type="button" data-moment="moms" aria-pressed="false">Moms</button><button type="button" data-moment="manadens-siffror" aria-pressed="false">Månadens siffror</button></div>

Varje uppgift är ett spår från underlag till slutprodukt. Etiketten säger var varje del ligger.

--8<-- "smaforetagare/smaforetagare-projekt-moment-lopande-bokforing.html"
--8<-- "smaforetagare/smaforetagare-projekt-moment-fakturering.html"
--8<-- "smaforetagare/smaforetagare-projekt-moment-moms.html"
--8<-- "smaforetagare/smaforetagare-projekt-moment-manadens-siffror.html"

## Vem gör vad, steg för steg

Diagrammen ovan visar vad som finns. Flödesdiagrammen visar vem som gör vad, och i vilken ordning. Samma varv återkommer i alla projekt: [Varven](05-varven.md).

--8<-- "smaforetagare/smaforetagare-projekt-flode-sa-bokfors-ett-kvitto.html"

--8<-- "smaforetagare/smaforetagare-projekt-flode-sa-skickas-en-faktura.html"

## Hur ett bolag med company brain hänger ihop

Det som inte syns i diagrammen:

- **Originalen sparas orörda.** Kvitton, avtal och fakturor sparas som de kom in och ändras aldrig. Det Claude arbetar i är Markdown som extraherats ur dem, och ark behålls som ark. Då går det att följa ett svar tillbaka till originalet.
- **Samma struktur överallt.** Varje kund och varje arbetsflöde har samma upplägg, så att alla, och alla Claude, hittar rätt. Den som kan mest om en sak äger den.
- **En skrivare per dokument.** Ekonomin skriver månadens siffror, du skriver regler och priser, och kunskapen har en förvaltare som tar emot förslag. Det är så en gemensam resurs hålls i ordning.
- **Var det ligger beror på vem som läser.** Kvitton och färdiga resultat hör hemma där människor redan är, som Drive eller SharePoint. Regler och kunskap som Claude ändrar fungerar bäst som Markdown med historik, och data som ska räknas på i ett ark eller en databas. Se [platstabellen](06-var-saker-ligger.md).

## Sammanfattning

| Nivå | Det du ser | Det du gör |
|---|---|---|
| Hela upplägget | Projekt per del av bolaget, company brain, förvaltare, kopplingar | Inget än. Det växer fram. |
| Ett projekt | Instruktioner, minne, arbetsyta, underlag | Skapar projektet och kör prompten |
| Arbetsytan | Trådar, förslag, bokföringen | Godkänner i trådarna |
| Uppgifterna | Ett spår per återkommande uppgift | Väljer dina uppgifter ovan |

**Från ett projekt till ett company brain:**

| Steg | Vad som händer |
|---|---|
| **Ett arbetsflöde** | Ett projekt med underlaget som Markdown, originalen orörda och regler för hur Claude arbetar. Det är arbetsflödets [project brain](ordlista.md#project-brain). |
| **Fler arbetsflöden** | Samma regler behövs på flera ställen, till exempel tonen mot kunder och priserna. De flyttar till en gemensam plats. |
| **Fler personer** | Den gemensamma platsen blir bolagets company brain, med en skrivare per del och någon som förvaltar den. Varje person har kvar sitt eget system. |

## Så kommer du igång

1. **Välj ett arbetsflöde.** Det som tar mest tid eller där misstag kostar mest. Bara ett.
2. **Skapa ett projekt** och döp det efter arbetsflödet. Lägg inte in några filer eller instruktioner än.
3. **Klistra in prompten** i en ny chatt i projektet. Stryk det som inte stämmer och fyll i resten.

<div class="startprompt" markdown>

```text
Hjälp mig sätta upp det här projektet för ett arbetsflöde i mitt företag. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md

Bakgrund:
- Mall: bolagsprojekt
- Projektet är: nytt och tomt / redan i bruk, med filer uppladdade
- Bolaget, hur många vi är och vilket konto vi har:
- Uppgifter: (till exempel löpande bokföring, fakturering, moms)
- Arbetsflödet:
```

</div>

Har du redan ett projekt för arbetsflödet? Skriv "redan i bruk". Claude går först igenom det som finns och frågar innan den ändrar något.

??? begrepp "Begrepp: Project brain"
    --8<-- "project-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#project-brain)

---

Du är också en person. Det du som ägare vill ha för egen del, som din kalender och dina privata projekt, hör till ditt eget system. Börja gärna med [setup-prompten](kom-igang.md). Om du vill se hur en kurs läggs upp: [Student: ett kursprojekt](kursprojekt.md).

## Nästa varv

<div class="nasta-varv" markdown>

--8<-- "varv/liten-foretagare.html"

<div markdown>

**Det första arbetsflödet är ditt första varv.** Du sätter upp det, använder det, ser vad som skaver och justerar. Nästa varv kommer när fler delar av bolaget behöver samma regler: ett company brain.

Inget av det behöver du nu. [Så växer ett system, varv för varv](04-hur-systemet-vaxer.md)

</div>

</div>
