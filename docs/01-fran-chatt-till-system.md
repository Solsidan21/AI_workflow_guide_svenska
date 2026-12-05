# Kapitel 01 — Från chatt till system

*Du chattar redan med AI och får bra svar. Det här kapitlet handlar om varför samma modell ger så olika resultat för olika människor, och vad som behövs för att gå från en chatt som börjar om varje gång till ett system som vet vad du håller på med.*

!!! abstract "Kort version"
    - Modellen är densamma för alla som betalar för samma plan. Skillnaden ligger i vad den får arbeta med: regler, material och verktyg.
    - Det som ligger framför Claude när den svarar kallas kontext. Kontext slår långa prompter: en kort fråga i ett projekt med rätt material och tydliga regler ger bättre svar än en perfekt prompt i en tom chatt.
    - Formen på materialet spelar roll. En stor PDF är dyr och läses sämre än samma innehåll som Markdown.
    - Det som stoppar de flesta är inte vad modellen kan, utan tröskeln till att ge den rätt förutsättningar. Den tröskeln är lägre än man tror.
    - Börja där det skaver, inte med ett verktyg.

---

## Samma modell, olika förutsättningar

När du öppnar Claude eller ChatGPT pratar du med en modell från ett av de stora labben. Modellen är densamma för alla som betalar för samma plan. Ändå får en person ut mycket mer av den än en annan, och skillnaden ligger nästan alltid i vad modellen får att arbeta med: vilka regler den följer, vilket material den ser och vilka verktyg den får använda.

Exemplen i kapitlet kommer från mina kurser, men plugget är bara ett fall. Samma sak gäller i ett jobb, i en hobby eller när du ska hålla ordning på vardagen.

## Problemet du redan känner till

Tre saker gnager när du bara chattar. Du upprepar dig: vem du är, hur du vill ha svaret, vad som gäller. Varje samtal börjar från noll, så det du lade en timme på igår är borta idag. Och du kopierar material fram och tillbaka mellan dokument och chattfönster.

Det är inget fel på dina prompter. Det är upplägget runt dem som saknar något, och det går att bygga.

## Vad kontext är

När Claude svarar bygger svaret på all information som finns tillgänglig i det ögonblicket: min fråga, konversationen hittills, uppladdade filer, projektinstruktionerna och projektets kontext, minnet, och när Claude arbetar i en lokal mapp även regelfilerna där, som CLAUDE.md. Det gäller både Claude-appen på datorn med en lokal mapp och Claude Code. Allt det tillsammans är kontexten.

??? begrepp "Begrepp: Kontext"
    --8<-- "kontext.md"

    [Se alla begrepp i ordlistan](ordlista.md#kontext)

Tänk dig en konsult som ska analysera ett bolag. Får konsulten bara orden "analysera bolaget" blir svaret generiskt. Får konsulten årsredovisningen, en branschrapport, en beskrivning av vad jag letar efter och en mall för rapporten, blir resultatet ett helt annat. Konsulten blev inte smartare. Förutsättningarna blev bättre. Samma sak gäller en AI.

## Kontextfönstret är ett skrivbord

Varje modell kan hålla en viss mängd information i huvudet åt gången. Den gränsen kallas kontextfönster.

??? begrepp "Begrepp: Kontextfönster"
    --8<-- "kontextfonster.md"

    [Se alla begrepp i ordlistan](ordlista.md#kontextfonster)

Tänk på det som ett skrivbord. Det rymmer en viss mängd papper. Lägger jag dit en hel bokhylla blir det fullt, och något hamnar på golvet. I ett långt samtal kan de tidigaste detaljerna bli mindre tydliga, vilket är en begränsning och inget fel. Mängden mäts i tokens.

??? begrepp "Begrepp: Token"
    --8<-- "token.md"

    [Se alla begrepp i ordlistan](ordlista.md#token)

Praktiskt betyder det att jag startar ett nytt samtal inom samma projekt när ett blir långt, så att instruktionerna och filerna finns kvar men historiken börjar om. I Claude Code kan jag köra `/compact` för att sammanfatta samtalet och frigöra plats. Och jag lägger bara på skrivbordet det jag behöver.

## PDF-problemet

De flesta har sina viktigaste dokument som PDF, till exempel kursböcker, rapporter och avtal. Formatet är byggt för att människor ska läsa på en skärm, inte för att en AI ska arbeta med det. Modellen måste ta in hela dokumentet för att hitta tre rader, så en lång bok kostar många tokens varje gång. Tabeller och formler översätts dessutom ofta dåligt.

Samma innehåll som Markdown, ett enkelt textformat med rubriker, listor och tabeller, kostar en bråkdel och läses exakt som det står.

??? begrepp "Begrepp: Markdown"
    --8<-- "markdown.md"

    [Se alla begrepp i ordlistan](ordlista.md#markdown)

Lösningen är inte att sluta använda PDF. Jag bearbetar dem till Markdown en gång, arbetar mot den versionen och sparar originalet som källa. Hur det går till beskrivs i [kapitel 07](07-satta-upp-ett-projekt.md#fran-pdf-till-markdown), och vad det betyder för kostnaden i [kapitel 12](12-anvandningen-och-priset.md#varfor-langa-chattar-blir-dyra).

## Kort fråga, rätt svar

Så här såg det ut när jag arbetade i en vanlig chatt. Varje gång jag ville ha hjälp med en uppgift skrev jag ungefär så här:

```text
Jag läser flervariabelanalys på Lunds universitet, kursen MATB21. Jag är
ekonomistudent och har läst envariabelanalys, så förklara på den nivån.
Använd samma notation som kursboken, till exempel ∇f för gradienten.
Visa varje steg och motivera varför du gör det. Svara på svenska, avsluta
med en kort kontroll av resultatet. Uppgiften är uppgift 11 i avsnitt 13.5.
```

Det är fem rader som jag skrev om och om igen, och glömde jag en av dem fick jag ett svar som inte passade. Med ett projekt som är uppsatt skriver jag i stället:

```text
uppgift 11 i 13.5
```

eller:

```text
förklara gradienten igen
```

Det räcker, eftersom projektinstruktionerna redan säger vilken kurs det är, vilken nivå jag ligger på, vilken notation som gäller och att varje steg ska motiveras. Kursboken ligger i projektets kontext, så Claude vet vad uppgift 11 i 13.5 är utan att jag klistrar in den. Hur ett sådant projekt sätts upp står i [kapitel 07](07-satta-upp-ett-projekt.md).

Det är därför jag har byggt mitt upplägg som jag har gjort. Jag lägger arbetet en gång, i instruktioner, filer och regler, och sedan kostar varje fråga nästan ingenting att ställa.

## Tröskeln, inte förmågan

Mycket av det som för två år sedan krävde en terminal går i dag att göra i Claude-appen, med ett projekt, en kopplad mapp och en uppgift du beskriver. Förmågan fanns redan i en vanlig prenumeration. Det som saknades för de flesta var vägen in: att veta hur man ger modellen rätt material och regler.

Det finns ett begrepp för glappet mellan vad en modell kan och vad folk har kommit på att göra med den: förmågeöverhäng, capability overhang på engelska. Min tes är att en stor del av det glappet har suttit i tröskeln, inte i modellen. [Kapitel 11](11-modellerna-och-troskeln.md#min-tes-om-troskeln) går igenom tesen och vad som talar för och emot den.

För dig betyder det att du inte behöver vänta på nästa modell. Det du kan göra redan nu är att ge den du har bättre förutsättningar. Resten av guiden handlar om hur.

## Börja där det skaver

Jag skulle börja där problemet finns, inte med ett verktyg. Upprepar du dig hjälper instruktioner, i ett projekt eller en CLAUDE.md. Laddar du upp samma filer gång på gång hjälper det att lägga materialet på ett ställe där Claude når det. Vill du att något ska hända utan att du ber om det finns schemalagda uppgifter. Vet du inte var det skaver kan setup-sessionen på sidan [Kom igång](kom-igang.md) ta reda på det tillsammans med dig.

Modellen blir inte smartare av att du byter verktyg. Det som förändras är vad den har att jobba med. Nästa kapitel går igenom byggstenarna, och kapitel 03 till 06 hur de blir ett system som håller.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [setup-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/01-fran-chatt-till-system.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Fråga vad jag upprepar i mina prompter i dag och vad som skaver mest.
    Hjälp mig sedan att flytta det till projektinstruktioner eller material, så att mina frågor kan bli kortare.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 02: Byggstenarna](02-byggstenarna.md)
