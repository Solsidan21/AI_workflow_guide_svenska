---
hide:
  - navigation
  - toc
---

# Företagare: eget företag eller ledning

<div class="sidordning" markdown>

<div class="sek-diagram" markdown>

<div class="zoom zoom-forst" markdown>

<div class="zoom-steg forsta" id="smaforetagare-oversikt" markdown>

<p class="lofte">Claude som kan ett arbetsflöde i ditt bolag. Du börjar med det som tar mest tid, och resten växer fram när det behövs.</p>

Siffrorna i bilden är vad du får. Scrolla, så öppnar vi projektet och visar hur.

<p class="liten">För dig som klistrar in samma offertmall, prislista eller kundinfo i chatten varje gång, eller där det viktigaste om hur ni gör sitter i ditt huvud.</p>

<p class="liten hoppa"><a href="#sa-kommer-du-igang">Hoppa direkt till prompten</a></p>

--8<-- "smaforetagare/smaforetagare-oversikt.html"

<ol class="vinst-lista">
<li><b>Du slipper klistra in samma sak.</b> Priser och kunder finns redan.</li>
<li><b>Svar du kan följa tillbaka</b> till kvittot eller fakturan.</li>
<li><b>Du har kvar kontrollen.</b> Originalen är orörda och du godkänner.</li>
<li><b>Ett company brain som du äger,</b> när fler delar behöver det.</li>
</ol>

</div>

<div class="zoom-steg" id="smaforetagare-projekt" markdown>

<p class="niva">Steg 1 · ditt första projekt</p>

### Fyra delar för ett arbetsflöde

**Instruktionerna** säger hur bolaget bokförs. **Minnet** håller kunder, priser och vem som gör vad. **Underlaget** är kvitton och fakturor som text, med originalen kvar orörda. **Arbetsytan** är där arbetet görs. Det streckade till vänster kommer senare: bolagets company brain, som du äger.

<p class="liten">Så uppstår siffrorna från översikten: minnet håller priser och kunder (1), underlaget som text gör varje svar spårbart (2), instruktionerna säger att du godkänner (3) och det streckade till vänster blir bolagets company brain (4).</p>

--8<-- "smaforetagare/smaforetagare-projekt-n2-start.html"

</div>

<div class="zoom-steg" id="smaforetagare-yta" markdown>

<p class="niva">Steg 2 · där arbetet sker</p>

### Inget skickas utan ditt ja

Du pratar med Claude i chattar. Konteringar och fakturautkast väntar som förslag tills du godkänner dem. Det som är klart hamnar i bokföringen.

--8<-- "smaforetagare/smaforetagare-projekt-n3.html"

</div>

</div>

<details class="note" markdown>
<summary>Vem gör vad, steg för steg</summary>

Samma varv återkommer i alla projekt: [Varven](05-varven.md).

--8<-- "smaforetagare/smaforetagare-projekt-flode-sa-bokfors-ett-kvitto.html"

--8<-- "smaforetagare/smaforetagare-projekt-flode-sa-skickas-en-faktura.html"

</details>

</div>

<div class="sek-start" markdown>

<div class="sa-gar" markdown>

<div markdown>

## Så kommer du igång

1. **Välj ett arbetsflöde.** Det som tar mest tid eller där misstag kostar mest. Bara ett.
2. **Skapa ett projekt** i [Claude-appen på datorn](https://claude.ai/download) och döp det efter arbetsflödet. Inga filer eller instruktioner.
3. **Klistra in prompten** i en ny chatt i projektet. Stryk det som inte stämmer och fyll i resten.

Har du redan ett projekt? Skriv "redan i bruk". Claude frågar innan den ändrar något.

</div>

<div class="startprompt" markdown>

```text
Hjälp mig sätta upp det här projektet för ett arbetsflöde i mitt företag. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md

Bakgrund:
- Mall: bolagsprojekt
- Bolaget, hur många vi är och vilket konto vi har:
- Uppgifter: (till exempel löpande bokföring, fakturering, moms)
- Arbetsflödet:
```

</div>

</div>

</div>

</div>

## Mer om det här

<details class="note" id="varfor-det-lonar-sig" markdown>
<summary>Varför det lönar sig</summary>

<div class="vinster" markdown="0">
<div class="vinst"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Samma mall inklistrad i varje chatt blir en kort fråga i ett projekt som redan har mallen"><g opacity=".55"><rect x="14" y="14" width="78" height="26" rx="6" class="ill-gra"/><text x="53" y="31" text-anchor="middle" class="ill-txt-m">offertmall</text><rect x="14" y="47" width="78" height="26" rx="6" class="ill-gra2"/><text x="53" y="64" text-anchor="middle" class="ill-txt-m">prislista</text><rect x="14" y="80" width="78" height="26" rx="6" class="ill-gra"/><text x="53" y="97" text-anchor="middle" class="ill-txt-m">kundinfo</text></g><path d="M104 60h28" class="ill-pil"/><path d="M126 54l7 6-7 6" class="ill-pil" fill="none"/><rect x="148" y="22" width="100" height="22" rx="11" class="ill-bla"/><text x="198" y="37" text-anchor="middle" class="ill-txt-v">Offert, kund X</text><rect x="148" y="54" width="100" height="48" rx="10" class="ill-vit"/><rect x="158" y="65" width="70" height="6" rx="3" class="ill-gra"/><rect x="158" y="77" width="80" height="6" rx="3" class="ill-gra"/><rect x="158" y="89" width="52" height="6" rx="3" class="ill-gra"/></svg></div><h3>Du slipper klistra in samma sak</h3><p>Mallen, priserna och hur ni brukar göra finns redan i projektet. En kort fråga räcker.</p></div>
<div class="vinst"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Ett svar pekar tillbaka på filen det bygger på, och originalet ligger kvar orört"><rect x="14" y="30" width="96" height="60" rx="10" class="ill-bla"/><text x="62" y="54" text-anchor="middle" class="ill-txt-v">Svar från Claude</text><text x="62" y="72" text-anchor="middle" class="ill-txt-v">enligt hyra.md</text><path d="M122 60h22" class="ill-pil"/><path d="M138 54l7 6-7 6" class="ill-pil" fill="none"/><rect x="156" y="22" width="90" height="26" rx="6" class="ill-vit"/><text x="201" y="39" text-anchor="middle" class="ill-txt">avtal/hyra.md</text><rect x="156" y="72" width="90" height="26" rx="6" class="ill-spar"/><text x="201" y="89" text-anchor="middle" class="ill-txt-m">original, orört</text><path d="M201 50v20" stroke="#c3cad8" stroke-width="2" stroke-dasharray="3 3"/></svg></div><h3>Svar som går att följa tillbaka</h3><p>Underlaget blir text, och originalen ligger kvar. Du ser vilket kvitto eller avtal ett svar bygger på.</p></div>
<div class="vinst"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Claude lägger fram förslag, och först när du säger ja blir det bokfört eller skickat"><rect x="14" y="40" width="72" height="40" rx="8" class="ill-vit"/><text x="50" y="64" text-anchor="middle" class="ill-txt">Förslag</text><path d="M94 60h20" class="ill-pil"/><path d="M108 54l7 6-7 6" class="ill-pil" fill="none"/><circle cx="140" cy="60" r="18" class="ill-bla"/><text x="140" y="64" text-anchor="middle" class="ill-txt-v">Ja</text><path d="M166 60h20" class="ill-pil"/><path d="M180 54l7 6-7 6" class="ill-pil" fill="none"/><rect x="194" y="40" width="54" height="40" rx="8" class="ill-vit"/><text x="221" y="64" text-anchor="middle" class="ill-txt">Klart</text><text x="140" y="104" text-anchor="middle" class="ill-txt-b">Du godkänner alltid</text></svg></div><h3>Du har kvar kontrollen</h3><p>Konteringar, fakturor och kundsvar läggs fram som förslag. Inget bokförs eller skickas utan ditt ja.</p></div>
<div class="vinst"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Tre arbetsflöden läser samma regler och priser från bolagets company brain"><rect x="14" y="12" width="84" height="24" rx="12" class="ill-vit"/><text x="56" y="28" text-anchor="middle" class="ill-txt">Ekonomi</text><rect x="14" y="48" width="84" height="24" rx="12" class="ill-vit"/><text x="56" y="64" text-anchor="middle" class="ill-txt">Offerter</text><rect x="14" y="84" width="84" height="24" rx="12" class="ill-vit"/><text x="56" y="100" text-anchor="middle" class="ill-txt">Kundfrågor</text><path d="M104 24L150 52M104 60H150M104 96L150 68" class="ill-pil" fill="none"/><rect x="156" y="30" width="92" height="60" rx="10" class="ill-bla"/><text x="202" y="55" text-anchor="middle" class="ill-txt-v">Company brain</text><text x="202" y="71" text-anchor="middle" class="ill-txt-v">regler, priser</text></svg></div><h3>Ett company brain som du äger</h3><p>När fler delar behöver samma regler, priser och mallar flyttar de till en gemensam plats. Alla läser samma sak.</p></div>
</div>

</details>

<details class="note" id="det-har-far-du" markdown>
<summary>Det här får du</summary>

Underlaget som text i en mapp på datorn, och instruktioner som säger var allt ligger.

```text
Ekonomi/
├── 00_index/      översikt: vad som finns och var
├── 01_regler/     hur bolaget bokförs och fakturerar
├── 02_underlag/   kvitton, fakturor och avtal som text
├── _original/     filerna som de kom in, orörda
└── CLAUDE.md      vad som ligger var
```

Det är arbetsflödets [project brain](ordlista.md#project-brain). Sedan kan du fråga kort:

- "Kontera kvittona från förra veckan."
- "Vad skiljer den här månaden från förra?"

<details class="note" markdown>
<summary>Uppgifterna som återkommer varje månad</summary>

--8<-- "smaforetagare/smaforetagare-projekt-moment-lopande-bokforing.html"

--8<-- "smaforetagare/smaforetagare-projekt-moment-fakturering.html"

--8<-- "smaforetagare/smaforetagare-projekt-moment-moms.html"

--8<-- "smaforetagare/smaforetagare-projekt-moment-manadens-siffror.html"

</details>

</details>

<details class="note" id="hur-ett-bolag-med-company-brain-hanger-ihop" markdown>
<summary>Hur ett bolag med company brain hänger ihop</summary>

När nästa arbetsflöde behöver samma regler, till exempel priserna, flyttar de till en gemensam plats: bolagets **company brain**. Till skillnad från en anställd äger du den själv.

Varje person har kvar sitt eget second brain. Bolaget äger bara det gemensamma, och privata saker hamnar aldrig i company brain. Din kalender och dina privata projekt hör till ditt eget system: [set-up-prompten](kom-igang.md).

<details class="note" markdown>
<summary>Reglerna som håller det i ordning</summary>

- **Originalen sparas orörda.** Claude arbetar i texten som tagits ur dem.
- **Samma struktur överallt,** så att alla hittar rätt.
- **En skrivare per dokument.** Ekonomin skriver månadens siffror, du skriver regler och priser, och en förvaltare tar emot förslag.
- **Var det ligger beror på vem som läser:** [platstabellen](06-var-saker-ligger.md).

</details>

<details class="note" markdown>
<summary>Så kan det se ut när det har vuxit</summary>

Ett projekt per del av bolaget, och i mitten ett company brain med en förvaltare. Du börjar inte här. Det växer ett steg i taget: [kapitel 04](04-hur-systemet-vaxer.md).

--8<-- "smaforetagare/n1.html"

</details>

</details>

<details class="note" id="sa-vaxer-det" markdown>
<summary>Så växer det</summary>

<div class="vaxer-sa" markdown>

--8<-- "stegen/foretagare.html"

<div markdown>

**Du börjar med steg 1.** Du sätter upp det första arbetsflödet, använder det, ser vad som skaver och justerar. Det är ett varv. Nästa steg kommer när fler delar av bolaget behöver samma regler: ett company brain.

Inget av det behöver du nu. [Så växer ett system, varv för varv](04-hur-systemet-vaxer.md)

</div>

</div>

</details>
