---
granskad: 2026-12-21
hide:
  - navigation
  - toc
---

# Privatlivet: jobbsök, mat och pengar

<div class="sidordning" markdown>

<div class="sek-diagram" markdown>

<div class="zoom zoom-forst" markdown>

<div class="zoom-steg forsta" id="privat-oversikt" markdown>

<p class="lofte">Claude som kan ditt jobbsök, din mat eller dina pengar. Börja med ett område. Claude förbereder, och du bestämmer.</p>

Så ser det ut utan projekt: varje chatt börjar från noll. Scrolla, så visar vi skillnaden.

<p class="liten">För dig som skriver om samma ansökan från noll, tänker ut middag varje dag eller stänger kontoutdraget utan att bli klokare.</p>

<p class="liten hoppa"><a href="#sa-kommer-du-igang">Hoppa direkt till prompten</a></p>

--8<-- "privatliv/privat-oversikt-utan.html"

</div>

<div class="zoom-steg" id="privat-med" markdown>

<p class="niva">Med projekt</p>

### Ett projekt per område, i samma form

Varje område i livet får ett eget projekt, här Karriär, och alla är byggda likadant. Siffrorna sitter på den del som ger vinsten. När flera områden behöver samma sak, som din profil, kan den ligga i ett second brain som varje projekt läser. Så blir projekten ett system i stället för lösa chattar.

--8<-- "privatliv/privat-oversikt.html"

<ol class="vinst-lista">
<li><b>Nästa ansökan börjar från förra.</b> CV och brev finns redan.</li>
<li><b>Du bestämmer.</b> Claude förbereder, inget skickas utan ditt ja.</li>
<li><b>Samma form för mat och pengar,</b> i Vardag och Privatekonomi.</li>
<li><b>Privat i ditt eget konto,</b> utan bankinloggningar.</li>
</ol>

</div>

<div class="zoom-steg" id="privat-karriar" markdown>

<p class="niva">Steg 1 · ditt projekt</p>

### Fyra delar, samma i alla områden

**Instruktionerna** säger att inget skickas utan ditt ja. **Minnet** håller bolag, kontakter och vad du har skickat. **Arbetsytan** är där du söker jobb. **Dokumenten** har CV, brev och mallar. Det streckade till vänster är valfritt: ett second brain, för när flera områden behöver samma sak. Det är några textfiler, helst i ett privat repo på [GitHub](github.md).

<p class="liten">Så uppstår siffrorna från översikten: dokumenten och minnet gör att nästa ansökan börjar från förra (1), instruktionerna säger att inget skickas utan ditt ja (2), samma fyra delar fungerar för Vardag och Privatekonomi (3) och allt ligger i ditt eget konto (4).</p>

--8<-- "privatliv/privat-karriar-n2-start.html"

</div>

<div class="zoom-steg" id="privat-karriar-yta" markdown>

<p class="niva">Steg 2 · där du arbetar</p>

### Prata i trådar, spara det som blir kvar

I trådarna pratar du med Claude om bolaget, brevet eller intervjun. Bolag och kontakter hålls i ett ark. Det som skickas sparas som dokument, så nästa ansökan börjar från förra. Inget lämnar projektet förrän du har godkänt exakt den texten.

--8<-- "privatliv/privat-karriar-n3.html"

</div>

</div>

</div>

<div class="sek-start" markdown>

<div class="sa-gar" markdown>

<div markdown>

## Så kommer du igång

1. **Välj ett område**: Karriär, Vardag eller Privatekonomi. Börja med det som skaver mest.
2. **Skapa ett projekt** i [Claude-appen på datorn](https://claude.ai/download) och döp det efter området. Inga filer eller instruktioner.
3. **Klistra in prompten** i en ny chatt i projektet. Fyll i området och vad du vill ha hjälp med.

Har du redan ett projekt för området? Använd samma prompt där. Claude frågar innan den ändrar något.

</div>

<div class="startprompt" markdown>

```text
Hjälp mig sätta upp det här projektet för något privat. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md

Bakgrund:
- Mall: privat projekt som i guiden
- Området: (Karriär, Vardag eller Privatekonomi)
- Det jag vill ha hjälp med:
```

</div>

</div>

!!! warning "Du säger ja, Claude förbereder"
    Utskick, beställningar och allt som kostar pengar kräver ditt ja. Ge aldrig Claude inloggningar till banken: ladda ner kontoutdraget själv och lägg upp filen. Privata uppgifter stannar i ditt eget konto. Mer i [Dina uppgifter och säkerhet](sakerhet.md).

</div>

</div>

<div class="vinst-rad" markdown="0">
<h2 id="varfor-det-lonar-sig">Varför det lönar sig</h2>
<p class="vr-ingress">Diagrammet visar vad du vinner. Så här går det till i praktiken.</p>
<div class="vr-kort">
<div class="vr"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Högar av PDF:er blir en ordnad lista med textfiler"><g opacity=".55"><rect x="14" y="30" width="58" height="72" rx="6" class="ill-gra" transform="rotate(-8 43 66)"/><rect x="24" y="24" width="58" height="72" rx="6" class="ill-gra2" transform="rotate(5 53 60)"/><rect x="20" y="20" width="58" height="72" rx="6" class="ill-vit"/><text x="49" y="62" text-anchor="middle" class="ill-txt-m">PDF</text></g><path d="M100 60h34" class="ill-pil"/><path d="M128 54l7 6-7 6" class="ill-pil" fill="none"/><g><rect x="150" y="16" width="96" height="18" rx="5" class="ill-vit"/><text x="158" y="29" class="ill-txt">cv.md</text><rect x="150" y="40" width="96" height="18" rx="5" class="ill-bla"/><text x="158" y="53" class="ill-txt-v">brev-mall.md</text><rect x="150" y="64" width="96" height="18" rx="5" class="ill-vit"/><text x="158" y="77" class="ill-txt">sokta-jobb.md</text><rect x="150" y="88" width="96" height="18" rx="5" class="ill-vit"/><text x="158" y="101" class="ill-txt">annonser.md</text></g></svg></div><h3>CV:t en gång, inte varje ansökan</h3><p>CV, gamla brev och jobben du sökt blir text i en mapp. Claude hittar det som passar nästa annons, i stället för att du laddar upp samma PDF igen.</p></div>
<div class="vr"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Utan projekt läses allt vid varje fråga, med projekt bara några filer"><text x="14" y="30" class="ill-txt-m">Allt uppladdat, varje chatt</text><rect x="14" y="38" width="232" height="16" rx="8" class="ill-gra"/><text x="14" y="80" class="ill-txt-b">Bara filerna frågan gäller</text><rect x="14" y="88" width="232" height="16" rx="8" class="ill-spar"/><rect x="14" y="88" width="46" height="16" rx="8" class="ill-bla"/></svg></div><h3>Bara det frågan gäller</h3><p>Utan projekt läser Claude allt du laddar upp, i varje chatt. Med mappen läser Claude bara filerna frågan gäller, så användningen räcker längre.</p></div>
<div class="vr"><div class="ill"><svg viewBox="0 0 260 120" role="img" aria-label="Utan projekt kostar varje fråga mycket. Med projekt kostar set-upen en gång, sedan lite per fråga"><text x="14" y="22" class="ill-txt-m">Utan projekt</text><text x="146" y="22" class="ill-txt-b">Med projekt</text><rect x="18" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="35" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="52" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="69" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="86" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="103" y="62" width="11" height="40" rx="3" class="ill-gra"/><rect x="146" y="30" width="15" height="72" rx="3" class="ill-bla"/><rect x="168" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="185" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="202" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="219" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><rect x="236" y="92" width="11" height="10" rx="3" class="ill-bla" opacity=".55"/><path d="M14 104H118M142 104H250" stroke="#d5dae4" stroke-width="1.5"/><text x="153" y="116" text-anchor="middle" class="ill-txt-b">set-up</text><text x="210" y="116" text-anchor="middle" class="ill-txt-m">varje fråga</text><text x="66" y="116" text-anchor="middle" class="ill-txt-m">varje fråga</text></svg></div><h3>Set-upen kostar en gång</h3><p>Första chatten läser in ditt material och kan ta en del av din användning för stunden. Gör den när du inte behöver Claude de närmaste timmarna, <a href="../12-anvandningen-och-priset/#vad-du-redan-betalar-for">om gränserna</a>. Sedan görs det inte om.</p></div>
</div>
</div>

## Mer om det här

<details class="note" id="det-har-far-du" markdown>
<summary>Det här får du</summary>

Ett projekt som vet vad området gäller och var allt ligger. Claude skriver om det du har till Markdown i en mapp och skriver projektets instruktioner sist. Sedan kan du fråga kort:

- "Skriv ett brev till den här annonsen, utgå från CV:t för liknande roller."
- "Gör veckans meny, det finns ris och linser hemma."
- "Vad stack ut i månadens kontoutdrag?"

<details class="note" markdown>
<summary>Karriär: uppgifterna och hur annonserna bevakas</summary>

Tre uppgifter återkommer i jobbsöket: ansökan, nätverksutskick och intervju. Varje rad är ett spår från underlag till slutprodukt, och etiketten säger var varje del ligger.

--8<-- "privatliv/privat-karriar-moment-ansokan.html"

--8<-- "privatliv/privat-karriar-moment-natverksutskick.html"

--8<-- "privatliv/privat-karriar-moment-intervju.html"

Flödet visar vem som gör vad, och i vilken ordning. Samma varv återkommer i alla projekt: [Varven](05-varven.md).

--8<-- "privatliv/privat-karriar-flode-sa-bevakas-jobbannonser.html"

</details>

<details class="note" id="privat-vardag" markdown>
<summary>Vardag: maten och inköpen</summary>

**Instruktionerna** säger vad du gillar och att köp kräver ditt ja. **Minnet** har favoriter, butik och det som brukar ta slut. **Lagerarket** visar vad som finns hemma, så att mobilen når det.

--8<-- "privatliv/privat-vardag-n2.html"

Arbetsytan har två spår: att planera maten och att beställa hem. Vilken chatt som helst får säga att något är slut, men Vardag äger lagerarket och gör listan. Beställningen läggs först när du har sagt ja.

--8<-- "privatliv/privat-vardag-n3.html"

--8<-- "privatliv/privat-vardag-moment-veckomeny.html"

--8<-- "privatliv/privat-vardag-moment-matbestallning.html"

--8<-- "privatliv/privat-vardag-moment-nagot-ar-slut.html"

--8<-- "privatliv/privat-vardag-flode-sa-bestalls-maten-hem.html"

</details>

<details class="note" id="privat-ekonomi" markdown>
<summary>Privatekonomi: kontoutdrag, budget och sparande</summary>

**Instruktionerna** har kategorier och målet. **Minnet** har fasta kostnader och abonnemang. **Ekonomiarket** har transaktioner och budget. Kontoutdraget laddar du ner själv som fil, eller så hämtar en egen koppling det åt dig.

--8<-- "privatliv/privat-ekonomi-n2.html"

Två spår: månadskollen den 25:e och budgeten en gång per år. Kontoutdragen sparas som original och ändras aldrig. Claude flyttar inga pengar. Ändringar i banken gör du.

--8<-- "privatliv/privat-ekonomi-n3.html"

--8<-- "privatliv/privat-ekonomi-moment-manadskoll.html"

--8<-- "privatliv/privat-ekonomi-moment-budget.html"

--8<-- "privatliv/privat-ekonomi-flode-sa-gar-manadskollen.html"

</details>

<details class="note" markdown>
<summary>Samma flöde för stora beslut</summary>

Inför ett större val, till exempel elavtal, bostad eller resa, passar faserna i [Plugget](kursprojekt.md#ett-storre-arbete). Privat går det ofta snabbare: ibland räcker ett ark med en jämförelse. Kolla uppgifterna mot källan, fråga någon som kan om det är stort och sov på saken.

</details>

<details class="note" markdown>
<summary>Så kan det se ut när det har vuxit</summary>

Tre projekt, ett second brain i mitten som alla läser, en förvaltare som håller ordning på det och några schemalagda uppgifter, till exempel månadskollen den 25:e. Det växer ett steg i taget, när du behöver det: [Hur systemet växer](04-hur-systemet-vaxer.md).

--8<-- "privatliv/n1.html"

</details>

</details>

<details class="note" id="sa-vaxer-det" markdown>
<summary>Så växer det</summary>

<div class="vaxer-sa" markdown>

--8<-- "stegen/privatliv.html"

<div markdown>

**Du börjar med steg 1.** Du sätter upp det första området, använder det, ser vad som skaver och justerar. Det är ett varv. Nästa steg kommer när flera områden behöver samma sak om dig: ett second brain.

Inget av det behöver du nu. [Så växer ett system, varv för varv](04-hur-systemet-vaxer.md)

</div>

</div>

</details>
