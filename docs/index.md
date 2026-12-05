# AI-workflowguide på svenska

*Samma AI-modeller finns tillgängliga för alla. Det som skiljer ett generiskt svar från ett användbart är vad modellen får att arbeta med, och med en vanlig prenumeration kan du bygga ett eget upplägg som ger den rätt förutsättningar. Här beskriver jag hur jag har gjort och varför, så att du kan jämföra med ditt.*

## Från chatt till system

De flesta använder AI som en chatt: du frågar, får ett svar och börjar om från noll nästa gång. Med ett eget upplägg vet Claude redan vem du är, vad du arbetar med, var ditt material ligger och hur du vill ha hjälp, innan du har skrivit något. Grunden är ett arbetsrum per sak du gör, med materialet i en form som Claude läser bra och tydliga regler för hur Claude ska arbeta där. Det kan vara ett projekt i Claude-appen eller en lokal mapp med en CLAUDE.md. Det är samma byggstenar. Allt annat kan byggas ovanpå när du behöver det, till exempel ett projekt som håller koll på helheten eller ett morgonbrev. Inget av det kräver att du kan programmera.

Guiden är en mall och inget facit. Den beskriver mitt upplägg så att du kan utvärdera ditt eget, och den går att använda på två sätt. Du kan klistra in prompten nedan i din Claude och ha ett samtal om hur du arbetar och vad som kan bli bättre. Eller så slår du upp en viss del här på sajten när du vill förstå hur något fungerar.

## Ett system växer i steg

Ingen behöver bygga allt på en gång. Alla börjar med ett projekt. När samma sak behövs i två projekt flyttar den ut till ett gemensamt second brain, och så fort det finns ett behöver det en förvaltare som håller ordning. Varje steg tas först när det förra börjar skava.

<div class="diagram tre" markdown="0">
<figure>
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v1t"><title id="v1t">Ett projekt med regler, material, resultat och minne inuti</title>
<rect class="box" x="70" y="26" width="180" height="148" rx="14"/>
<text class="tb" x="160" y="54" text-anchor="middle">Projekt</text>
<text class="s" x="160" y="84" text-anchor="middle">regler</text>
<text class="s" x="160" y="104" text-anchor="middle">material</text>
<text class="s" x="160" y="124" text-anchor="middle">resultat</text>
<text class="s" x="160" y="144" text-anchor="middle">minne</text>
</svg>
<figcaption><span class="step">Steg 1</span><b>Ett projekt</b>Början för alla. Allt ligger inuti.</figcaption>
</figure>
<figure>
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v2t"><title id="v2t">Två projekt som läser från ett gemensamt second brain</title>
<rect class="box" x="16" y="20" width="120" height="56" rx="12"/>
<text class="t" x="76" y="53" text-anchor="middle">Projekt A</text>
<rect class="box" x="184" y="20" width="120" height="56" rx="12"/>
<text class="t" x="244" y="53" text-anchor="middle">Projekt B</text>
<path class="rule" d="M40 116H280M40 186H280"/>
<text class="tb" x="160" y="138" text-anchor="middle">Second brain</text>
<text class="s" x="160" y="158" text-anchor="middle">profil · gemensamma regler</text>
<text class="s" x="160" y="175" text-anchor="middle">uppgifter · läge · logg</text>
<path class="read" d="M86 78L120 114M234 78L200 114"/>
</svg>
<figcaption><span class="step">Steg 2</span><b>Ett second brain</b>När samma sak behövs i två projekt.</figcaption>
</figure>
<figure>
<svg viewBox="0 0 320 200" role="img" aria-labelledby="v3t"><title id="v3t">En förvaltare äger second brain, de andra projekten lämnar förslag</title>
<rect class="box" x="90" y="14" width="140" height="50" rx="12"/>
<text class="t" x="160" y="44" text-anchor="middle">Förvaltare</text>
<rect class="box" x="10" y="72" width="80" height="44" rx="10"/>
<text class="t" x="50" y="99" text-anchor="middle">A</text>
<rect class="box" x="230" y="72" width="80" height="44" rx="10"/>
<text class="t" x="270" y="99" text-anchor="middle">B</text>
<path class="rule" d="M40 136H280M40 190H280"/>
<text class="tb" x="160" y="160" text-anchor="middle">Second brain</text>
<text class="s" x="160" y="178" text-anchor="middle">+ förslag från A och B</text>
<path class="own" d="M160 66V134"/>
<path class="prop" d="M60 118L110 134M260 118L210 134"/>
</svg>
<figcaption><span class="step">Steg 3</span><b>En förvaltare</b>Så fort det finns ett second brain.</figcaption>
</figure>
</div>

Använder du redan Claude flitigt, med flera projekt, men känner att de inte hänger ihop? Då är det oftast steg 2 och 3 som saknas. [Kapitel 04](04-hur-systemet-vaxer.md) går igenom stegen och hur du märker att det är dags, och [kapitel 03](03-tio-sorters-information.md) vad som ska ligga var.

## Känner du igen dig?

- **Du skriver långa prompter** och förklarar vem du är och vad som gäller, varje gång.
- **Det tar tid att komma igång i en ny chatt**, så du stannar i samma chatt i veckor eller månader. Men Claude har inte koll på allt i en så lång chatt. Det äldre komprimeras, detaljer faller bort och svaren blir sämre, samtidigt som varje nytt meddelande drar mer av din användning.
- **Du laddar upp samma filer om och om igen**, gärna stora PDF:er som gör svaren sämre.
- **Du slår i användningsgränsen**, fast du bara pluggar eller jobbar.
- **Det du ska göra finns i huvudet** eller på lösa lappar, och ingen håller koll på helheten.

Det är de problemen jag har försökt lösa. [Kapitel 01](01-fran-chatt-till-system.md) förklarar varför kontext slår långa prompter, och [kapitel 12](12-anvandningen-och-priset.md#varfor-langa-chattar-blir-dyra) varför en lång chatt blir både sämre och dyrare än flera korta.

**Har du redan ett genomtänkt upplägg?** Kanske har du flera projekt, lokala mappar med CLAUDE.md och till och med ett projekt som håller koll på helheten. Då kan setup-sessionen ändå vara värd att testa. Jag kan inte lova några stora förändringar. Se den snarare som en utvärdering av det du redan har, på samma sätt som jag själv hela tiden prövar och förbättrar mitt eget upplägg. Claude frågar vilka projekt du har och ger dig en prompt till det viktigaste, så att utvärderingen görs inne i projektet, där instruktionerna, materialet och chattarna finns.

## Börja här: en setup-session med din egen Claude

Du behöver inte läsa guiden för att komma igång. Öppna en helt ny chatt i Claude (eller ChatGPT), utanför alla projekt, och klistra in det här:

```text
Det här är en setup-session. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/setup-session.md

Använd den här chatten bara till att sätta upp mitt arbetssätt, inte till att jobba med mina uppgifter.
```

Claude frågar hur du arbetar i dag och vad du använder den till, och anpassar sig efter det.

Det du gör i sessionen är att lägga grunden, inte att bygga ett stort upplägg på en gång. Har du inga projekt skapar du ett för det du främst vill få gjort, till exempel ett examensarbete. Har du redan projekt eller lokala mappar med regelfiler utgår Claude från dem och börjar med det viktigaste. I båda fallen sätts projektet upp inifrån: materialet görs om till Markdown och instruktionerna skrivs efter det. Sedan är du igång med ditt arbete. Grunden gör att du senare kan bygga vidare utan att börja om: fler projekt, ett projekt som håller koll på helheten, ett morgonbrev som sammanfattar dagen eller ett upplägg anpassat efter hur du lär dig bäst. [Kom igång](kom-igang.md) beskriver vad som händer steg för steg.

## När du vill bygga vidare

När grunden fungerar och du vill ta nästa steg, till exempel ett nytt projekt, ett morgonbrev eller en bättre ordning på dina filer: öppna en ny chatt i det projekt det gäller, eller en ny chatt utanför projekt om det gäller helheten, och klistra in det här. Claude läser hela guiden och utgår från hur du arbetar i dag.

```text
Jag vill bygga vidare på mitt upplägg. Läs AI-workflowguide på svenska:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/llms-full.txt
Guiden beskriver en persons upplägg och är inget facit.
Utgå från hur jag arbetar i dag, fråga var det skaver och föreslå ett nästa steg.
Ställ en fråga i taget.

Det här vill jag göra:
```

Skriv det du vill göra på sista raden, eller lämna den tom om du vill att Claude ska föreslå något. Guiden här på sajten är till för när du vill förstå varför, och både setup-sessionen och Claude länkar hit när det passar.

## Hitta det du behöver

| Om du undrar | Läs |
|---|---|
| Vad händer i setup-sessionen, och varför en egen chatt för den? | [Kom igång](kom-igang.md) |
| Varför får andra ut mer av samma AI, och måste jag skriva långa prompter? | [01 Från chatt till system](01-fran-chatt-till-system.md) |
| Vad är skillnaden mellan projekt, mappar och Claude Code, och hur fungerar regler i lager? | [02 Byggstenarna](02-byggstenarna.md) |
| Var ska saker ligga, och vem får skriva vad? | [03 Tio sorters information](03-tio-sorters-information.md) |
| Behöver jag bygga ett stort system direkt? | [04 Hur systemet växer](04-hur-systemet-vaxer.md) |
| Hur håller jag reglerna aktuella när upplägget växer? | [05 Varven](05-varven.md) |
| Datorn, Drive, GitHub eller Claude: var lägger jag vad? | [06 Var saker ligger](06-var-saker-ligger.md) |
| Hur sätter jag upp ett projekt, och hur gör jag om PDF:er till Markdown? | [07 Sätta upp ett projekt](07-satta-upp-ett-projekt.md) |
| Hur gör jag ett examensarbete eller en rapport med Claude utan att Claude skriver den? | [08 Ett arbete från start till slut](08-ett-arbete-fran-start-till-slut.md) |
| Hur ser ditt eget system ut, och hur kom du dit? | [09 Mitt system](09-mitt-system.md) |
| Hur får jag ett upplägg som passar hur jag lär mig? | [10 Individanpassad inlärning](10-individanpassad-inlarning.md) |
| Vilken modell ska jag använda, och varför känns det som att AI plötsligt kan mer? | [11 Modellerna och tröskeln](11-modellerna-och-troskeln.md) |
| Varför slår jag i användningsgränsen, och behöver jag betala för fler AI-tjänster? | [12 Användningen och priset](12-anvandningen-och-priset.md) |
| Hur ser det här ut på ett jobb? | [Bilaga: Arbetslivet](bilaga-arbetsliv.md) |
| Vad betyder ett ord? | [Ordlista](ordlista.md) |

Varje kapitel börjar med en kort version på några rader och slutar med en prompt som du klistrar in i en ny chatt i ett av dina projekt, så att du gör kapitlets steg tillsammans med din Claude. Nya begrepp förklaras i hopfällda rutor som du fäller ut vid behov.

## Vem jag är

Jag heter Arvid och läser nationalekonomi vid Lunds universitet. Jag har byggt upp ett upplägg med Claude som gör att jag slipper börja om varje gång: ett projekt per kurs och område, material som Claude läser bra, regler som Claude följer och några schemalagda uppgifter som håller ordning på helheten.

Jag visar allt med mina egna kurser som exempel, framför allt flervariabelanalys. Plugget är exemplet, inte ämnet. Mitt upplägg bygger på tre saker som finns överallt: material som är ordnat så att en AI kan navigera i det, regler som talar om hur jag vill arbeta, och en rutin som håller läget uppdaterat. Det fungerar lika bra i ett jobb, en hobby eller i vardagen.

## Tesen: du betalar redan för det viktigaste

Alla som betalar för en prenumeration når i praktiken samma modeller. Ändå upplever folk helt olika nytta av dem, och förklaringen är vad modellen får att arbeta med. Det mesta av det kan du ordna själv. För mig har några projekt eller mappar med tydliga regler, välordnat material och ett par schemalagda uppgifter räckt långt. Den som har Claude eller ChatGPT har sällan anledning att också betala för en rad separata AI-tjänster som var och en gör en liten del av samma sak.

Claude är huvudspåret eftersom det är det jag använder. ChatGPT och Codex tas upp där det finns en motsvarighet.

!!! info "Bra att veta"
    Verktygen och priserna ändras snabbt, så kontrollera aktuella uppgifter hos leverantören. I repots [`templates/`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates) finns färdiga mallar med regelfiler och skills för private equity, konsultarbete och marknadsföring.
