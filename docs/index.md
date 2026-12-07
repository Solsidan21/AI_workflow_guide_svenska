---
hide:
  - navigation
  - toc
---

# AI-workflowguide på svenska

*Samma AI för alla. Skillnaden är vad den får att arbeta med.*

<div class="topp" markdown>

<div class="topp-problem" markdown>

## Känner du igen dig?

- Du laddar upp **PDF:er**, i chatten eller i ett projekt.
- Du förklarar vem du är och vad som gäller, **varje gång**.
- Du stannar i **samma chatt i veckor**, och svaren blir sämre.

Räcker det med en punkt? Då hjälper ett projekt med materialet i ordning. Det tar några minuter.

</div>

<div class="topp-vaxer" markdown>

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
<figcaption><span class="step">Steg 1</span><b>Ett projekt</b>Här börjar alla, för det du gör mest. För många räcker det.</figcaption>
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


</div>

</div>

<div class="vem" markdown="0">
<h2 id="valj-ditt-exempel">Vad beskriver dig bäst, för det du vill göra i Claude?</h2>
<p>Du kan känna igen dig i flera. Välj det du vill börja med och bygga först, så får du se hur det kan se ut och en färdig prompt.</p>
<div class="exempel-val">
<a href="kursprojekt/"><b>Student</b><span>Kurser, tentor, inlämningar och presentationer.</span></a>
<a href="jobbprojekt/"><b>Anställd</b><span>Uppdrag och möten, med jobbets regler och konto.</span></a>
<a href="eget-bolag/"><b>Företagare</b><span>Driver eget eller leder ett mindre företag: kunder, ekonomi, leverans.</span></a>
<a href="privatliv/"><b>Privatperson</b><span>Jobbsök, vardag och privatekonomi.</span></a>
</div>
</div>


<div class="prompter" markdown>

<div class="startprompt" markdown>

## Vet du inte var du ska börja?

<p class="for">För dig som inte vet vad du vill ha, eller har flera projekt och vill få ordning på dem.</p>

Klistra in i en **ny chatt utanför alla projekt**. Claude frågar hur du arbetar i dag och sätter upp grunden. Den jobbar inte med dina uppgifter.

```text
Det här är en set-up-session. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/setup-session.md

Använd den här chatten bara till att sätta upp mitt arbetssätt, inte till att jobba med mina uppgifter.
```

[Vad som händer, steg för steg](kom-igang.md)

</div>

<div class="startprompt" markdown>

## När du vill bygga vidare

<p class="for">För dig som redan har ett projekt som fungerar och vill ta nästa steg.</p>

Klistra in i en **ny chatt i projektet** och skriv vad du vill på sista raden, till exempel "ett gemensamt ställe för mina kurser" eller "ett morgonbrev".

```text
Jag vill bygga vidare på mitt upplägg. Läs AI-workflowguide på svenska:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/llms-full.txt
Guiden beskriver en persons upplägg och är inget facit.
Utgå från hur jag arbetar i dag, fråga var det skaver och föreslå ett nästa steg.
Ställ en fråga i taget.

Det här vill jag göra:
```

[Hur ett system växer](04-hur-systemet-vaxer.md)

</div>

</div>

---

Jag heter Arvid och pluggar nationalekonomi i Lund. Exemplen är mallar att utgå från. Mitt eget upplägg är under arbete och finns sist i guiden: [Min set-up](09-mitt-system.md) · [Alla kapitel](01-fran-chatt-till-system.md) · [Ordlista](ordlista.md)
