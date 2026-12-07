---
hide:
  - navigation
  - toc
---

# AI-workflowguide på svenska

*Samma AI för alla. Skillnaden är vad den får att arbeta med.*

<div class="vem" markdown="0">
<h2 id="valj-ditt-exempel">Vem är du?</h2>
<p>Välj det som passar bäst. Du ser hur ett upplägg kan se ut för dig, nivå för nivå, och får en färdig prompt att börja med.</p>
<div class="exempel-val">
<a href="kursprojekt/"><b>Jag pluggar</b><span>Kurser med tentor, inlämningar och presentationer.</span><i>Se exemplet →</i></a>
<a href="jobbprojekt/"><b>Jag jobbar</b><span>Uppdrag och möten, med jobbets regler och konto.</span><i>Se exemplet →</i></a>
<a href="eget-bolag/"><b>Jag driver eget företag</b><span>Kunder, ekonomi och leverans i ett litet företag.</span><i>Se exemplet →</i></a>
<a href="privatliv/"><b>Mitt privatliv</b><span>Jobbsök, maten och privatekonomin.</span><i>Se exemplet →</i></a>
</div>
</div>

## Känner du igen dig?

- Du laddar upp **PDF:er**, i chatten eller i ett projekt.
- Du förklarar vem du är och vad som gäller, **varje gång**.
- Du stannar i **samma chatt i veckor**, och svaren blir sämre.

Räcker det med en punkt? Ja. Då hjälper ett projekt med materialet i ordning, och det tar bara några minuter att komma igång. Du behöver inget system för att börja: vet du vad du vill ha, till exempel en kurs, väljer du ditt exempel ovan.

## Ett system växer i steg

<div class="diagram tre steg" markdown="0">
<figure>
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v1t"><title id="v1t">Ett projekt med regler, material, resultat och minne inuti</title>
<rect class="box proj" x="70" y="26" width="180" height="148" rx="14"/>
<text class="tb proj-t" x="160" y="54" text-anchor="middle">Projekt</text>
<text class="s" x="160" y="84" text-anchor="middle">regler</text>
<text class="s" x="160" y="104" text-anchor="middle">material</text>
<text class="s" x="160" y="124" text-anchor="middle">resultat</text>
<text class="s" x="160" y="144" text-anchor="middle">minne</text>
</svg>
<figcaption><span class="step">Steg 1</span><b>Ett projekt</b>Här börjar alla. För många räcker det.</figcaption>
</figure>
<figure>
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v2t"><title id="v2t">Två projekt som läser från ett gemensamt second brain</title>
<rect class="box proj" x="16" y="20" width="120" height="56" rx="12"/>
<text class="t proj-t" x="76" y="53" text-anchor="middle">Projekt A</text>
<rect class="box proj" x="184" y="20" width="120" height="56" rx="12"/>
<text class="t proj-t" x="244" y="53" text-anchor="middle">Projekt B</text>
<rect class="box sb" x="30" y="108" width="260" height="84" rx="14"/>
<text class="tb sb-t" x="160" y="138" text-anchor="middle">Second brain</text>
<text class="s" x="160" y="158" text-anchor="middle">profil · gemensamma regler</text>
<text class="s" x="160" y="175" text-anchor="middle">uppgifter · läge · logg</text>
<path class="read" d="M86 78L120 114M234 78L200 114"/>
</svg>
<figcaption><span class="step">Steg 2</span><b>Ett second brain</b>När flera projekt behöver samma sak.</figcaption>
</figure>
<figure>
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v3t"><title id="v3t">En förvaltare äger second brain, de andra projekten lämnar förslag</title>
<rect class="box forv" x="90" y="14" width="140" height="50" rx="12"/>
<text class="t forv-t" x="160" y="44" text-anchor="middle">Förvaltare</text>
<rect class="box proj" x="10" y="72" width="80" height="44" rx="10"/>
<text class="t proj-t" x="50" y="99" text-anchor="middle">A</text>
<rect class="box proj" x="230" y="72" width="80" height="44" rx="10"/>
<text class="t proj-t" x="270" y="99" text-anchor="middle">B</text>
<rect class="box sb" x="30" y="128" width="260" height="68" rx="14"/>
<text class="tb sb-t" x="160" y="160" text-anchor="middle">Second brain</text>
<text class="s" x="160" y="178" text-anchor="middle">+ förslag från A och B</text>
<path class="own" d="M160 66V134"/>
<path class="prop" d="M60 118L110 134M260 118L210 134"/>
</svg>
<figcaption><span class="step">Steg 3</span><b>En förvaltare</b>Någon som håller ordning på det.</figcaption>
</figure>
</div>

Du börjar med ett projekt för det du gör mest. Fler projekt kommer av sig själva, och först då behövs ett second brain och någon som förvaltar det.

<div class="startprompt" markdown>

## Vet du inte var du ska börja?

Öppna en **ny chatt** i Claude, utanför alla projekt, och klistra in det här:

```text
Det här är en setup-session. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/setup-session.md

Använd den här chatten bara till att sätta upp mitt arbetssätt, inte till att jobba med mina uppgifter.
```

Claude frågar hur du arbetar i dag och tar det därifrån. Du behöver inte ha ett system och inte läsa något först. [Vad som händer, steg för steg](kom-igang.md).

</div>

<div class="wrap" markdown>

## När du vill bygga vidare

Har du redan ett projekt och vill ta nästa steg? Klistra in det här i en ny chatt i projektet och skriv vad du vill göra på sista raden.

```text
Jag vill bygga vidare på mitt upplägg. Läs AI-workflowguide på svenska:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/llms-full.txt
Guiden beskriver en persons upplägg och är inget facit.
Utgå från hur jag arbetar i dag, fråga var det skaver och föreslå ett nästa steg.
Ställ en fråga i taget.

Det här vill jag göra:
```

</div>

---

Jag heter Arvid och pluggar nationalekonomi i Lund. Exemplen är mallar att utgå från. Mitt eget upplägg är under arbete och finns sist i guiden: [Min setup](09-mitt-system.md) · [Alla kapitel](01-fran-chatt-till-system.md) · [Ordlista](ordlista.md)
