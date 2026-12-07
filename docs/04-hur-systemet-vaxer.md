# Kapitel 04 — Hur systemet växer

*Ingen bygger allt på en gång. Varje steg tas först när det förra skaver.*

!!! abstract "Kort version"
    - Alla börjar med **ett projekt**. Det räcker länge.
    - När samma sak behövs i två projekt flyttar den till ett gemensamt **second brain**.
    - Så fort det finns ett second brain behöver det **en förvaltare** som äger det.
    - Valfritt: **ett eget projekt för ombyggnader**, när förvaltaren gör för mycket.

---

--8<-- "varv/stor.html"

Varje varv har fyra steg: du sätter upp något, använder det, ser vad som skaver och städar. De två sista måste du bestämma dig för, se [Varven](05-varven.md). Varven nedan är byggstenarna i den ordning de brukar behövas.

<div class="diagram steg" markdown="0">
<figure>
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v1t"><title id="v1t">Ett projekt med regler, material, resultat och minne inuti</title>
<rect class="box proj" x="70" y="26" width="180" height="148" rx="14"/>
<text class="tb proj-t" x="160" y="54" text-anchor="middle">Projekt</text>
<text class="s" x="160" y="84" text-anchor="middle">regler</text>
<text class="s" x="160" y="104" text-anchor="middle">material</text>
<text class="s" x="160" y="124" text-anchor="middle">resultat</text>
<text class="s" x="160" y="144" text-anchor="middle">minne</text>
</svg>
<figcaption><span class="step">Steg 1</span><b>Ett projekt</b>Början för alla. Allt ligger inuti.</figcaption>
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
<figcaption><span class="step">Steg 2</span><b>Ett second brain</b>När samma sak behövs i två projekt.</figcaption>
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
<figcaption><span class="step">Steg 3</span><b>En förvaltare</b>Så fort det finns ett second brain.</figcaption>
</figure>
<figure class="valfri">
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v4t"><title id="v4t">Ett separat projekt för ombyggnader bredvid förvaltaren</title>
<rect class="box forv" x="16" y="18" width="134" height="50" rx="12"/>
<text class="t forv-t" x="83" y="48" text-anchor="middle">Förvaltare</text>
<rect class="box" x="170" y="18" width="134" height="50" rx="12"/>
<text class="t" x="237" y="48" text-anchor="middle">Ombyggnader</text>
<text class="s" x="83" y="88" text-anchor="middle">drift, städning</text>
<text class="s" x="237" y="88" text-anchor="middle">nya projekt, nya regler</text>
<rect class="box sb" x="30" y="118" width="260" height="72" rx="14"/>
<text class="tb sb-t" x="160" y="161" text-anchor="middle">Second brain</text>
<path class="own" d="M83 96V124"/>
<path class="prop" d="M237 96V124"/>
</svg>
<figcaption><span class="step">Valfritt</span><b>Ett projekt för ombyggnader</b>När förvaltaren gör för mycket.</figcaption>
</figure>
</div>

<p class="diagram-kalla">Tjock orange linje: äger och skriver. Grå streckad linje: läser. Tunn orange prickad linje: lämnar förslag.</p>

Ett stort system som byggs på en gång blir nästan alltid fel, eftersom reglerna skrivs innan du vet hur du arbetar. Inom systemteori heter det Galls lag: ett komplext system som fungerar har vuxit fram ur ett enkelt som fungerade.

Se det i ett exempel: [Student](kursprojekt.md) · [Anställd](jobbprojekt.md) · [Företagare](eget-bolag.md) · [Privatperson](privatliv.md). Där syns hela upplägget som diagram som du kan zooma i.


## Steg 1: ett projekt

Ett projekt i Claude-appen, eller en mapp med CLAUDE.md, har allt inuti: regler, material, resultat och minne. Många behöver aldrig mer. Hur du sätter upp det står i [kapitel 07](07-satta-upp-ett-projekt.md).

??? begrepp "Begrepp: Projekt"
    --8<-- "projekt.md"

    [Se alla begrepp i ordlistan](ordlista.md#projekt)

## Steg 2: ett second brain

Med två projekt märker du att samma sak behövs i båda: hur du vill ha förklaringar, vad du håller på med, vad som ska göras. Skriver du det två gånger glider versionerna isär. Flytta det i stället till ett gemensamt ställe, ett second brain (efter Tiago Forte), med profil, gemensamma regler, uppgifter, läge och anteckningar.

Projekten läser därifrån och skriver bara sina egna rader. Var det ligger väljer du i [kapitel 06](06-var-saker-ligger.md).

??? begrepp "Begrepp: Second brain"
    --8<-- "second-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#second-brain)

## Steg 3: en förvaltare

Utan en ägare lägger varje projekt till det det behöver, och snart står samma sak på tre ställen. Förvaltaren är ett vanligt projekt som äger strukturen och städar. De andra projekten lägger förslag, och förvaltaren fastställer eller avvisar, ungefär som en pull request. Inom datahantering heter rollen data steward.

## Ett valfritt fjärde steg: ett projekt för ombyggnader

Drift ska vara förutsägbar, ombyggnad behöver pröva saker. Märker du att förvaltaren mest bygger om kan ombyggnaderna få ett eget projekt, som lämnar ändringar i andra projekt som förslag eller prompter att klistra in. De flesta behöver det inte.

## Hur du vet att det är dags

Varje steg har sina tecken. Känner du igen ett av dem är det dags för steget. Känner du inte igen något kan du stanna där du är.

### Dags för ett första projekt

- Du laddar upp PDF:er, i chatten eller i ett projekt, och inget har gjort om dem till text som Claude läser bra. Det kan vara kursboken, en rapport, ett avtal eller en offertmall. Bara det här tecknet räcker.
- Du förklarar vad uppsatsen handlar om, vad kunden vill eller hur ni gör på jobbet, i början av varje chatt.
- Du klistrar in samma offertmall, prislista eller riktlinjer i chatten varje gång.
- Du letar efter "den där chatten" där det bra svaret fanns.
- Du stannar i samma chatt i veckor, och användningsgränsen tar slut tidigare än förr.

**Steget:** ett projekt för det du gör mest, med materialet som Markdown. Det finns färdiga vägar för [en kurs](kursprojekt.md), [ett jobb](jobbprojekt.md) och [ett bolag](eget-bolag.md).

### Dags för ett second brain

- Du har ett projekt per kurs eller kund och skriver hur du vill ha hjälp i vart och ett.
- Samma regel, till exempel "skriv aldrig text åt mig", står i flera projekts instruktioner, och de har börjat skilja sig åt.
- Tentor, inlämningar, jobbpass och privata ärenden ligger i olika projekt, och ingen ser hela veckan.

**Steget:** ett gemensamt second brain med en profil, gemensamma regler och en uppgiftslista. Pluggar du finns en lätt version för flera kurser, med prompt: [Har du flera kurser?](kursprojekt.md#har-du-flera-kurser)

### Dags för en förvaltare

- Samma sak står på flera ställen i second brain.
- Projekten skriver i varandras delar, och du vet inte vilken version som gäller.
- Listan växer men ingen städar.

**Steget:** en förvaltare som äger second brain.

### Dags för ett projekt för ombyggnader

- Förvaltarens chattar handlar mer om att bygga om än om att sköta.

**Steget:** ett eget projekt för ombyggnader.

Ett steg som tas för tidigt blir en struktur som ingen använder.

## Så växte mitt fram

1. **Ett projekt per kurs.** Där kom det mesta av nyttan.
2. **Ett projekt för helheten**, med att göra-lista och morgonbrev. Det gjorde snart för mycket.
3. **Jobbet och ombyggnaderna bröts ut** till egna projekt.
4. **Ett riktigt second brain** i december 2026: ett ark med en flik per sort och en förvaltare som bara förvaltar.

Varje steg blev rätt först när jag hade märkt problemet själv. Mer i [Min setup](09-mitt-system.md).

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller i förvaltaren om du har en.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/04-hur-systemet-vaxer.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du vet om mig och mina projekt, och fråga bara om det som saknas.
    Säg vilket steg jag är på, och om något av tecknen under "Hur du vet att det är dags" stämmer på mig.
    Föreslå ett nästa steg bara om det löser ett problem jag redan har. Annars säg att jag kan stanna här.
    Ställ en fråga i taget.
    ```

??? info "Källor"
    - John Gall, *Systemantics: How Systems Work and Especially How They Fail* (1975). Ursprunget till Galls lag.
    - Tiago Forte, *Building a Second Brain* (2022). Begreppet second brain.
    - DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan (2017). Dataförvaltare och ägarskap av gemensam information.

Nästa: [Kapitel 05: Varven](05-varven.md)
