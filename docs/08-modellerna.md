# Kapitel 08 — Modellerna

*Claude, ChatGPT och Gemini erbjuder var sin trappa av modeller. Det mesta av det som skiljer dem märks i verktygen runt omkring, mindre i modellerna själva.*

!!! abstract "Kort version"
    - Anthropic har en trappa av modeller, från Haiku via Sonnet och Opus till Mythos-nivån. Högre nivå betyder bättre förmåga, men också högre pris och snabbare förbrukning av användningsgränsen.
    - Jag väljer den billigaste nivån som klarar uppgiften och går upp först när resultatet inte räcker. Det sparar på gränsen, och toppmodellen behövs sällan i mitt vardagsarbete.
    - Benchmarks är användbara för att se grov skillnad, men små skillnader i toppen märks sällan i vardagsbruk.
    - Min tes är att toppmodellerna hos de stora bolagen är ungefär lika bra utanför avancerad kodning. Därför jämför jag hellre produkterna: verktyg, integrationer och appar.
    - Modellnamn och priser ändras ofta. De ligger i en daterad ruta, så att resten av kapitlet håller längre.

---

I de här kapitlen har jag mest skrivit "Claude" som om det vore en sak. I själva verket är det en familj av modeller, och valet mellan dem påverkar både kvalitet, hastighet och hur snabbt du når användningsgränsen som kapitel 10 handlar om. Det här kapitlet går igenom trappan och ger mig anledning att säga något om hur mycket modellvalet egentligen spelar roll.

## Vad en modell är

??? begrepp "Begrepp: Modell"
    --8<-- "modell.md"

    [Se alla begrepp i ordlistan](ordlista.md#modell)

Namnet du ser, till exempel Claude-appen, ChatGPT, Claude Code eller Codex, är en produkt. Under den ligger en eller flera modeller. Produkten är modellen plus allt som sitter runt den. En del av det är funktioner som finns i flera produkter: projekt, minne, filhantering, connectors till andra tjänster och schemalagda uppgifter. Skillnaden mellan modell, produkt och funktion är det kapitlet bygger på.

## Anthropics trappa

Anthropic har sina modeller i nivåer, från billig och snabb till kraftfull och dyr.

| Nivå | Typisk användning |
|---|---|
| Haiku | Genomläsning, sortering, kontroller, enkel extraktion |
| Sonnet | Skrivande, research, vardaglig problemlösning |
| Opus | Långa uppgifter, kodning, krävande kunskapsarbete |
| Mythos-nivån | De svåraste avvägningarna och längsta agentiska uppgifterna |

Priserna i rutan nedan gäller API:t, alltså det man betalar när man bygger egna program. Som privatperson med abonnemang betalar du inte per token, men siffrorna är ett bra relativt mått. Toppnivån kostar fyra gånger så mycket som Sonnet per token. Det säger något om hur mycket mer beräkning som ligger bakom varje svar, och det är beräkningen som äter av din användningsgräns. Toppmodellen drar alltså gränsen snabbare än de andra, och Anthropic skriver det uttryckligen om Fable.

Vilka modeller som ingår i vilken plan ändras ofta. Titta i appen eller på Anthropics sida om din plan innan du räknar med något.

!!! info "Läget november 2026"
    - **Modeller:** Claude Haiku 5.5, Sonnet 5.5 och Opus 5.5. Mythos-nivån finns publikt som Claude Fable 5.2, medan Mythos 5.2 bara finns för en begränsad krets. Anthropic rekommenderar Opus som standardval.
    - **API-pris per miljon tokens (indata / utdata):** Haiku 5.5 från 0,10 / 0,50 dollar (dyrare över 100 000 tokens), Sonnet 5.5 2 / 10, Opus 5.5 4 / 20 och Fable 5.2 8 / 40 dollar.
    - **Fable per plan:** finns inte på Free. På Pro körs den mot usage credits, alltså extra betalning. På Max och Ultra ingår den, och du kan lägga upp till hälften av veckogränsen på Fable utan extra kostnad. Den delen är ingen extra kvot utan en del av samma veckogräns.

    Källor: [claude.com/pricing](https://claude.com/pricing) och [Anthropics supportsida om Fable](https://support.claude.com/en/articles/15424964). Kontrollera själv, det ändras.

Så här använder jag nivåerna:

- Haiku när jag vill att något ska läsas igenom eller kontrolleras, till exempel att gå igenom ett kapitel och lista vad som inte stämmer med reglerna.
- Sonnet till det mesta: förklaringar, research, skrivande och att bygga vidare på mitt upplägg.
- Opus när en uppgift är lång och har många delar som måste hänga ihop.
- Fable bara när jag fastnat på en svår avvägning och vill ha den bästa bedömningen, inte för rutinarbete.

Det är min egen tumregel, och den beror på att jag vill hushålla med gränsen. Anthropic själva rekommenderar Opus som standardval, så har du gott om utrymme i din plan finns det inget fel i att ligga högre än jag. Själv börjar jag på en lägre nivå och går upp först när resultatet inte räcker.

## Motsvarigheter hos OpenAI och Google

OpenAI har en liknande trappa, men i ChatGPT följer modellen mer av planen än av ett eget val: gratisnivån får en mindre modell och de betalda planerna en större, med fler tänkenivåer ju dyrare planen är. Codex, OpenAIs produkt för kodning och agentarbete, har precis som Claude Code stöd för subagenter med eget modellval. Jag har inte hittat API-priser för OpenAIs senaste modeller och påstår därför inget om dem.

Google har Gemini i två huvudspår, Pro och Flash, där Flash är den snabba och billiga och Pro den kraftfulla. Versionsnumren byts snabbt och jag har inte kunnat fastställa vilken som i dag är toppmodellen i Gemini-appen, så jag låter bli att ange någon.

!!! info "Läget november 2026: ChatGPT"
    Enligt OpenAIs hjälpsida drivs de betalda planerna av GPT-6 Sol, medan Free och Go får GPT-5.6 Luna. Pro har dessutom GPT-6 Pro. Källa: [help.openai.com](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt). Namnen byts ofta, så räkna med att det här är inaktuellt snart.

Trappstrukturen, med en billig, en mellan och en dyr nivå, är det som består.

## Vad benchmarks säger och inte säger

När en ny modell släpps följer en tabell med siffror. Några vanliga:

- SWE-bench Verified: riktiga felrapporter från öppna kodprojekt där modellen ska skriva en rättning som klarar projektets tester.
- GPQA Diamond: naturvetenskapliga frågor på forskarnivå. Testet är i princip mättat, och de bästa modellerna ligger kring 94 procent.
- Humanity's Last Exam: ungefär 2 500 mycket svåra frågor från experter, framtagna så att tidiga modeller skulle misslyckas.

??? begrepp "Begrepp: Benchmark"
    --8<-- "benchmark.md"

    [Se alla begrepp i ordlistan](ordlista.md#benchmark)

Det finns flera skäl att ta siffrorna med ro. När toppmodellerna närmar sig taket på ett test blir skillnaderna små och kan vara brus. Den som tränar en modell kan dessutom ha optimerat för just provet, och bland populära frågetester har granskningar hittat att en del frågor läckt in i träningsdata. Leverantörerna väljer också själva vilka siffror de visar, och det är rimligt att anta att de lyfter fram de där de står sig bäst. Det sista är mitt eget resonemang och inget jag funnit belagt, men det följer av incitamenten.

Rangordningen beror dessutom på hur man mäter. En sammanställning från Artificial Analysis i oktober 2026 hade de fyra främsta modellerna inom två poäng från varandra, där Opus låg på 58 och tre andra modeller på 56. I en annan sammanställning låg en av OpenAIs modeller på 58,9. Den som läser en enda tabell kan alltså få bilden att en modell vinner, och en annan tabell säger något annat. Glappet som verkligen var stort i den första sammanställningen låg mellan de slutna och de öppna modellerna, inte mellan de stora bolagens toppmodeller.

## Min tes: jämför produkterna

Det leder till det jag själv tror, och jag vill vara tydlig med att det är en bedömning och inte ett faktum. För de flesta uppgifter utanför avancerad kodning är toppmodellerna hos de stora bolagen ungefär lika bra. Förklara ett begrepp, sammanfatta en text, skriv ett utkast, hjälp mig tänka igenom ett problem: det klarar de alla, och skillnaden jag märker mellan dem är mindre än skillnaden mellan en bra och en dålig prompt. Det är också vad den som sammanställde siffrorna ovan landar i, men det är en tolkning och inget bevisat.

Det som skiljer sig mer är runt omkring: vilka verktyg som finns, hur väl de kopplas till dina andra tjänster och hur apparna fungerar.

??? begrepp "Begrepp: MCP"
    --8<-- "mcp.md"

    [Se alla begrepp i ordlistan](ordlista.md#mcp)

Jag valde Claude av just det skälet. Den ligger enligt min bedömning långt fram på verktyg och integrationer: projekt med eget material, Claude Code med subagenter, och kopplingar till tjänster som mejl, kalender och dokument. Anthropic har också fokuserat på företag, vilket syns i vad de bygger. Det finns en siffra som pekar åt samma håll. Menlo Ventures angav i sin rapport från november 2026 att Anthropics andel av företagens utgifter för LLM-API:er steg från 40 till 55 procent, medan OpenAI gick från 27 till 31 och Google föll från 21 till 9. Läs den med försiktighet. Menlo Ventures är en riskkapitalfirma som själva är investerare i Anthropic, och siffran mäter företagens API-utgifter, inte vad en student har nytta av i vardagen.

ChatGPT har sina egna starka sidor, och de är inte små. Enligt Sensor Towers mätning från maj 2026 hade ChatGPT 46,4 procent av konsumentmarknaden, Gemini 27,7 och Claude 10,3. Antalet månadsanvändare låg på över 1,1 miljarder för ChatGPT mot 245 miljoner för Claude. OpenAI uppger själva över 1,2 miljarder veckoanvändare, men siffrorna mäter olika saker och går inte att jämföra rakt av. Många fler människor använder alltså ChatGPT, och bredden i erbjudandet är större på konsumentsidan: interaktiva element som diagram och formulär i svaren, och Codex i en egen app på datorn, i terminalen och i kodredigerare. Är det ChatGPT dina vänner, kurskamrater eller kollegor använder kan det i sig vara ett skäl att välja den, eftersom du då delar exempel och arbetssätt.

Det jag landar i är att frågan "vilken modell är bäst?" är mindre användbar än "vad ska jag göra, och vilka verktyg använder jag?". Använder du mest en chatt för frågor och förklaringar duger vilken som helst av de stora. Vill du bygga upp projekt med eget material, koppla in dina tjänster och låta en agent arbeta i dina mappar, är det vad respektive produkt faktiskt kan göra som avgör. Ett sätt att ta reda på det är att prova båda under en vecka med en riktig uppgift. Guiden är skriven med Claude eftersom det är vad jag använder, men upplägget går att flytta över.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [setup-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/08-modellerna.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Fråga vad jag mest använder AI till och vilken plan och vilka verktyg jag har i dag.
    Hjälp mig sedan att välja modellnivå för tre av mina vanligaste uppgifter och att ta ett konkret första steg.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 09: Tröskeln, inte förmågan](09-troskeln.md)
