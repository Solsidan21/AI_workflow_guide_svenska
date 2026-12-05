# Kapitel 11 — Modellerna och tröskeln

*Claude, ChatGPT och Gemini erbjuder var sin trappa av modeller, och de blir bättre i snabb takt. Det här kapitlet går igenom trappan, vad som har hänt de senaste åren och min tes om varför det ser ut som att modellerna plötsligt kan mer: tröskeln har sänkts.*

!!! abstract "Kort version"
    - Anthropic har en trappa av modeller, från Haiku via Sonnet och Opus till Mythos-nivån. Högre nivå betyder bättre förmåga, men också högre pris och snabbare förbrukning av användningsgränsen.
    - Jag väljer den billigaste nivån som klarar uppgiften och går upp först när resultatet inte räcker. Det sparar på gränsen, och toppmodellen behövs sällan i mitt vardagsarbete.
    - Benchmarks är användbara för att se grov skillnad, men små skillnader i toppen märks sällan i vardagsbruk.
    - Min tes är att toppmodellerna hos de stora bolagen är ungefär lika bra utanför avancerad kodning. Därför jämför jag hellre produkterna: verktyg, integrationer och appar.
    - Modellerna och kodningsverktygen används i utvecklingen av sig själva och nästa modell. Hos Anthropic syns det från 2025, och OpenAI beskriver detsamma för en modell som släpptes i februari 2026. Anthropic uppger att Claude skrev över 80 procent av den kod som slogs ihop i maj 2026.
    - Anthropics släpp av modeller och funktioner har blivit tätare sedan Claude Code kom. Orsaken är omstridd.
    - Modellerna har också blivit klart bättre, särskilt på långa, självständiga uppgifter.

---

I de här kapitlen har jag mest skrivit "Claude" som om det vore en sak. I själva verket är det en familj av modeller, och valet mellan dem påverkar både kvalitet, hastighet och hur snabbt du når användningsgränsen som [kapitel 12](12-anvandningen-och-priset.md) handlar om. Det här kapitlet går igenom trappan och ger mig anledning att säga något om hur mycket modellvalet egentligen spelar roll.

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

## Vad som har kommit

Claude började som en chattbot, och chatten är kvar. Listan handlar om det som har byggts ut runt den. Datumen kommer från Anthropics nyhetsinlägg och supportsidor.

- 25 november 2024: Anthropic [lanserar MCP](https://www.anthropic.com/news/model-context-protocol), en öppen standard för att koppla AI-assistenter till de system där data finns.
- 24 februari 2025: Claude Code visas som en [begränsad förhandsvisning](https://www.anthropic.com/news/claude-3-7-sonnet), ett verktyg för utvecklare att styra från terminalen.
- 22 maj 2025: Claude Code blir [allmänt tillgängligt](https://www.anthropic.com/news/claude-4).
- 14 juli 2025: [Katalogen över connectors](https://claude.com/blog/connectors-directory) öppnas i Claude, så att du kopplar en tjänst med ett klick.
- 25 augusti 2025: [Claude in Chrome](https://claude.com/blog/claude-for-chrome) börjar testas med ett begränsat antal användare.
- 16 oktober 2025: [Skills](https://claude.com/blog/skills) kommer, mappar med instruktioner och skript som Claude hämtar vid behov.
- 12 januari 2026: Cowork släpps som förhandsversion i Claude-appen på datorn, först för Max på Mac och några dagar senare för Pro. Källa: [Anthropics versionsanteckningar](https://support.claude.com/en/articles/12138966-release-notes).
- 25 februari 2026: Schemalagda uppgifter kommer till Cowork, enligt samma [versionsanteckningar](https://support.claude.com/en/articles/12138966-release-notes), och [hjälpsidan](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) beskriver hur de fungerar.
- 9 april 2026: Cowork blir allmänt tillgängligt på Mac och Windows, enligt versionsanteckningarna.
- 16 september 2026: Cowork och chatten slås ihop till en och samma Claude-app, och namnet Cowork försvinner som egen produkt. Enligt [inlägget](https://claude.com/blog/cowork-is-now-claude) var det frustrerande att behöva avgöra var en uppgift hörde hemma.

??? begrepp "Begrepp: Claude Code"
    --8<-- "claude-code.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-code)

??? begrepp "Begrepp: MCP"
    --8<-- "mcp.md"

    [Se alla begrepp i ordlistan](ordlista.md#mcp)

??? begrepp "Begrepp: Connector"
    --8<-- "connector.md"

    [Se alla begrepp i ordlistan](ordlista.md#connector)

## Används modellerna för att bygga sig själva?

Ja, det uppger både Anthropic och OpenAI.

**Anthropic.** Boris Cherny, som leder utvecklingen av Claude Code, sa i [podcasten Latent Space](https://officechai.com/ai/80-of-claude-codes-code-is-written-by-claude-code-anthropic-lead-engineer/) våren 2025 att ungefär 80 procent av Claude Code skrevs av Claude Code. Människor granskar koden. När Cowork kom i januari 2026 [rapporterade Axios](https://axios.com/2026/01/13/anthropic-claude-code-cowork-vibe-coding) att Cherny skrev att hela Cowork byggdes med Claude Code, och att Felix Rieseberg i Anthropics tekniska personal sa att bygget tog ungefär en och en halv vecka.

Mest heltäckande är Anthropic Institutes inlägg [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement). Där står att Claude i maj 2026 skrev över 80 procent av koden som slogs ihop i Anthropics kodbas, mot låga ensiffriga procent före Claude Code i februari 2025. Enligt en fotnot har Anthropics ledning offentligt uppskattat att 90 procent eller mer skrivs av Claude när man räknar in skript och experimentell kod. Mängden kod som en ingenjör slog ihop per dag låg ungefär still från 2021 till 2024 och var runt åtta gånger högre andra kvartalet 2026.

Anthropic är själva försiktiga. Kodrader är ett ofullkomligt mått och åttafaldigandet är nästan säkert en överdrift av den verkliga produktivitetsvinsten. Att Claude skriver koden är dessutom något annat än att Claude bygger nästa modell på egen hand.

**OpenAI.** När OpenAI [släppte GPT-5.3-Codex](https://openai.com/index/introducing-gpt-5-3-codex/) den 5 februari 2026 skrev de att det var deras första modell som varit avgörande i att skapa sig själv. Codex-teamet använde tidiga versioner för att felsöka modellens egen träning, hantera utrullningen och analysera test- och utvärderingsresultat. Det är OpenAI:s egen beskrivning av hur arbetet gick till, och det är ett smalare påstående än Anthropics siffror om hur stor del av koden som skrivs av modellen. Någon motsvarande procentsiffra från OpenAI själva har jag inte hittat.

## Har takten ökat?

Det finns belägg för att släppen blivit tätare. [Fast Company](https://fastcompany.com/91611158/why-ai-model-releases-feel-nonstop) räknar att tiden mellan Anthropics släpp av toppmodeller krympte från ungefär 46 dagar första halvåret 2026 till ungefär 26 dagar under andra halvåret fram till artikeln. Det är tidningens egen räkning, och andra halvåret var inte slut när den gjordes. Tidslinjen ovan pekar åt samma håll, med många nya produkter och funktioner på kort tid efter att Claude Code kom.

Artikeln är dock skeptisk till orsaken. Tiden mellan helt nya flaggskepp har ändrats lite för både Anthropic och OpenAI, och många släpp är omprissatta eller ompaketerade versioner av äldre modeller. En analytiker på IDC tvivlar på att självförbättrande system ligger bakom och pekar på konkurrens och bättre förståelse för vad marknaden efterfrågar. En analytiker på Gartner menar att bolagen tajmar släpp för att försvara marknadsandelar och binda kunder. Att takten ökat är alltså belagt, men varför är det inte.

## Hur Anthropic beskrev Cowork och skills

Det som i dag är en del av Claude-appen släpptes först under namnet Cowork. Inlägget hette [Cowork: Claude Code for the rest of your work](https://claude.com/blog/cowork-research-preview). Anthropic skrev där att Cowork var byggt för kunskapsarbete som inte är kodning, och att det använde samma agentiska arbetssätt som Claude Code. [TechCrunch](https://www.techcrunch.com/2026/01/12/anthropics-new-cowork-tool-offers-claude-code-without-the-code/) skrev att verktyget delvis byggde på att allt fler prenumeranter redan använde Claude Code till annat än kod, och att Cowork inte krävde kommandorad eller virtuella miljöer. Enligt tidningen gjorde det verktyget mindre avskräckande för icke-tekniska användare.

Skills är ett exempel på hur Anthropic själva arbetar. De skriver att de [använder skills i Claude Code i stor utsträckning internt](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills), med hundratals i aktiv användning, och att nyttiga skills sprids organiskt mellan kollegor innan de blir en del av ett gemensamt galleri. I [lanseringsinlägget](https://claude.com/blog/skills) står att Claude redan använde skills för att skapa filer som kalkylblad och presentationer i Claude-appen.

## Modellerna har också blivit bättre

Utvecklingen handlar inte bara om produkter. Det bästa måttet jag hittat kommer från forskningsorganisationen METR. De mäter hur långa uppgifter en modell klarar, mätt i hur lång tid de tar för en människa. Längden där modellen lyckas ungefär varannan gång kallas tidshorisont.

Enligt METR:s [uppdaterade mätning](https://metr.org/blog/2026-01-29-time-horizon-1-1/) har tidshorisonten fördubblats ungefär var sjunde månad sedan 2019. Sedan 2024 går det snabbare, med en fördubbling ungefär var tredje månad. Claude Opus 4 från våren 2025 hamnar kring 100 minuter och Claude Opus 4.5 hösten 2025 kring 320 minuter.

METR påpekar själva att osäkerhetsintervallen är breda och att uppgifterna mest rör programmering, maskininlärning och säkerhet. [Sidan om tidshorisonter](https://metr.org/time-horizons/) uppdateras dessutom inte längre aktivt. Ett test på väldefinierade uppgifter säger inte hur modellen klarar en rörig vardag.

??? begrepp "Begrepp: Benchmark"
    --8<-- "benchmark.md"

    [Se alla begrepp i ordlistan](ordlista.md#benchmark)

Särskilt för långa, självständiga uppgifter är modellerna alltså märkbart bättre än när Claude Code lanserades.

## Min tes om tröskeln

Det här avsnittet är min egen bedömning, inte fakta. Jag är student och har ingen insyn i hur Anthropic resonerar. Anthropic skriver inte själva att syftet med produkterna är att sänka en tröskel.

- AI-stödd utveckling gör att Anthropic hinner bygga mycket mer produkt.
- Förutsättningarna för de nya produkterna fanns redan i en vanlig prenumeration. Produkterna fanns inte, men allt som behövdes för att bygga motsvarande själv fanns. Tröskeln var terminalen, att ge Claude rätt mappar och att skapa egna MCP-kopplingar. Effekten av produkterna blir att tröskeln sänks och att fler kommer åt det som redan gick att göra.
- Det Anthropic släpper har troligen hög korrelation med hur användare och Anthropic själva använder Claude. De ser vad som fungerar och gör en färdig mall av det. Skills är ett exempel, se [hur de används internt](https://claude.com/blog/lessons-from-building-claude-code-how-we-use-skills) och [lanseringsinlägget](https://claude.com/blog/skills).
- Det är en medveten förenkling av något mer komplext. Modellerna har blivit bättre, och konkurrens och marknad spelar också roll.

## Förmågeöverhäng

Det finns ett begrepp för glappet mellan vad en modell kan och vad folk har kommit på att göra med den: förmågeöverhäng, på engelska capability overhang. Grundtanken är en latent förmåga som är betydligt större än den som används i praktiken. [AI Wiki](https://aiwiki.ai/wiki/capability_overhang) går igenom hur termen används. Den moderna betydelsen brukar kopplas till Jack Clark, som i nyhetsbrevet [Import AI 321](https://jack-clark.net/2023/03/21/import-ai-321-open-source-gpt3-giving-away-democracy-to-agi-companies-gpt-4-is-a-political-artifact/) i mars 2023 skrev att varken OpenAI eller deras partner visste hur stor GPT-4:s förmåga egentligen var, och att de användningar man såg då var de förhållandevis enkla.

Med det som bakgrund kan min tes sägas så här: en del av förmågeöverhänget har suttit i tröskeln. Förmågan fanns, men den som inte ville använda en terminal kom aldrig åt den. När tröskeln sänks syns överhänget som nya användningar, och det ser ut som att modellerna plötsligt blivit smartare. Ibland har de det. Ibland har bara fler fått tillgång till det som redan fanns.

## Vad det betyder för dig

Tröskeln är lägre än många tror. Du behöver inte kunna programmera. Mycket av det som för två år sedan krävde en terminal går i dag att göra i Claude-appen på datorn, med en lokal mapp du väljer och en uppgift du beskriver.

Det som öppnar upp det modellen redan kan är mer material och mer självständighet: instruktioner och filer i ett projekt eller en lokal mapp, connectors till dina tjänster och uppgifter som Claude får arbeta med på egen hand. Byggstenarna beskrivs i [kapitel 02](02-byggstenarna.md#byggstenarna). Ju mer du ger modellen att arbeta med, desto mer av förmågan syns. Ju mer självständigt Claude arbetar, desto viktigare är det att du säger vad den får ändra och läser resultatet som ett utkast.

En ironisk slutpoäng: med den här guiden arbetar jag på sätt och vis gratis som säljare åt Claude. Någon provision har jag inte sett röken av, men jag får åtminstone använda produkten för att skriva reklamen.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller utanför projekten.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/11-modellerna-och-troskeln.md
    Guiden beskriver en persons upplägg och är inget facit. Kapitlet skiljer fakta med källor från författarens egen tes, så behandla tesen som hans bedömning.
    Fråga vilka modeller och planer jag använder och till vad.
    Hjälp mig sedan att välja rätt modell för mina vanligaste uppgifter, och föreslå ett första steg som sänker tröskeln för mig.
    Ställ en fråga i taget.
    ```

Nästa: [Kapitel 12: Användningen och priset](12-anvandningen-och-priset.md)
