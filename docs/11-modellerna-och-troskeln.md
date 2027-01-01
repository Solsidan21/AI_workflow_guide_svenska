---
granskad: 2027-01-01
---

# Kapitel 09: Modellerna och tröskeln

*Vilken modell ska du välja, och varför känns det som att AI plötsligt kan mer?*

!!! abstract "Kort version"
    - Anthropic har en trappa av modeller: Haiku, Sonnet, Opus och Mythos-nivån. Högre nivå är bättre men drar användningsgränsen snabbare.
    - Toppmodellerna hos de stora bolagen är ungefär lika bra utanför avancerad kodning. Jämför hellre produkterna.
    - Modellerna används för att bygga sig själva, och släppen har blivit tätare.
    - Min tes: mycket av det som ser ut som nya förmågor är att tröskeln har sänkts.

---

## Vad en modell är

Claude-appen, ChatGPT och Claude Code är produkter. Under dem ligger modeller. Produkten är modellen plus allt runt den: projekt, minne, connectors och schemalagda uppgifter.

??? begrepp "Begrepp: Modell"
    --8<-- "modell.md"

    [Se alla begrepp i ordlistan](ordlista.md#modell)

## Anthropics trappa

| Nivå | Typisk användning | Jag använder den till |
|---|---|---|
| Haiku | Genomläsning, sortering, kontroller | Att granska mot regler |
| Sonnet | Skrivande, research, vardagsproblem | Det mesta |
| Opus | Långa uppgifter, kodning | Uppgifter med många delar som ska hänga ihop |
| Mythos-nivån | De svåraste avvägningarna | När jag har fastnat |

Toppnivån kostar fyra gånger så mycket per token som Sonnet, och det är beräkningen som äter av gränsen. Jag börjar lågt och går upp när resultatet inte räcker. Anthropic rekommenderar Opus som standard, så har du utrymme är det inget fel att ligga högre.

!!! info "Läget januari 2027"
    - **Modeller:** Claude Haiku 5.5, Sonnet 5.6 och Opus 5.6, de två sista från den 21 december. Mythos-nivån finns publikt som Claude Fable 5.2. Anthropic rekommenderar att börja med Opus för det mesta.
    - **API-pris per miljon tokens (indata / utdata):** Haiku 5.5 från 0,10 / 0,50 dollar (dyrare över 100 000 tokens), Sonnet 5.6 2 / 10, Opus 5.6 4 / 20 och Fable 5.2 8 / 40 dollar.
    - **Fable per plan:** finns inte på Free. På Pro körs den mot usage credits, alltså extra betalning. På Max och Ultra ingår den, och du kan lägga upp till hälften av veckogränsen på Fable utan extra kostnad. Den delen är ingen extra kvot utan en del av samma veckogräns.

    Källor: [Anthropic om Opus 5.6 och Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), [modellöversikten](https://platform.claude.com/docs/en/about-claude/models/overview), [claude.com/pricing](https://claude.com/pricing) och [Anthropics supportsida om Fable](https://support.claude.com/en/articles/15424964). Kontrollera själv, det ändras.

## Motsvarigheter hos OpenAI och Google

I ChatGPT följer modellen mest av planen. Google har också flera nivåer i Gemini. Trappan med en billig, en mellan och en dyr nivå är det som består.

!!! info "Läget januari 2027: ChatGPT"
    Plus, Pro, Business och Enterprise får GPT-6 Sol, medan Free och Go får den mindre Luna. OpenAIs egna sidor säger olika om det är [GPT-6 Luna](https://openai.com/index/gpt-6-for-everyone/) eller [GPT-5.6 Luna](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt). GPT-6 Pro finns på Pro, Business och Enterprise. Namnen byts ofta, så räkna med att det här är inaktuellt snart.

## Vad benchmarks säger och inte säger

Tester som SWE-bench och GPQA ger en grov bild. Nära taket blir skillnaderna brus, frågor kan ha läckt in i träningsdata och bolagen väljer själva vilka siffror de visar. När Artificial Analysis bytte version på sitt index i [oktober 2026](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5) låg de tre främsta inom tre poäng, 58, 57 och 55. Glappet till den bästa öppna modellen gick samtidigt från 3 till 12 poäng. Hur testet är byggt avgör alltså mycket av bilden.

??? begrepp "Begrepp: Benchmark"
    --8<-- "benchmark.md"

    [Se alla begrepp i ordlistan](ordlista.md#benchmark)

## Min tes: jämför produkterna

Det här är en bedömning. Att förklara, sammanfatta och skriva utkast klarar alla toppmodeller, och skillnaden mellan dem är mindre än mellan en bra och en dålig kontext. Det som skiljer är verktygen, integrationerna och apparna.

Jag valde Claude för verktygen: projekt, Claude Code och kopplingar till mejl, kalender och dokument. ChatGPT har fler användare och bredare konsumentfunktioner. Använder dina vänner eller kollegor ChatGPT kan det i sig vara ett skäl. Prova båda en vecka med en riktig uppgift.

??? info "Siffror om marknaden"
    Menlo Ventures (november 2026): Anthropics andel av företagens API-utgifter steg från 40 till 55 procent. Menlo är investerare i Anthropic. Sensor Tower (maj 2026): ChatGPT hade 46,4 procent av konsumentmarknaden, Gemini 27,7 och Claude 10,3.

## Vad som har kommit

Claude började som en chatt. Sedan november 2024 har det byggts mycket runt den.

??? info "Tidslinje"
    - 25 november 2024: Anthropic [lanserar MCP](https://www.anthropic.com/news/model-context-protocol), en öppen standard för att koppla AI-assistenter till de system där data finns.
    - 24 februari 2025: Claude Code visas som en [begränsad förhandsvisning](https://www.anthropic.com/news/claude-3-7-sonnet), ett verktyg för utvecklare att styra från terminalen.
    - 22 maj 2025: Claude Code blir [allmänt tillgängligt](https://www.anthropic.com/news/claude-4).
    - 14 juli 2025: [Katalogen över connectors](https://claude.com/blog/connectors-directory) öppnas i Claude, så att du kopplar en tjänst med ett klick.
    - 25 augusti 2025: [Claude in Chrome](https://claude.com/blog/claude-for-chrome) börjar testas med ett begränsat antal användare.
    - 16 oktober 2025: [Skills](https://claude.com/blog/skills) kommer, mappar med instruktioner och skript som Claude hämtar vid behov.
    - 12 januari 2026: Cowork släpps som förhandsversion i Claude-appen på datorn, först för Max på Mac och några dagar senare för Pro. Källa: Anthropics versionsanteckningar, lästa i december 2026. Länken dit går nu till [ändringsloggen](https://claude.com/changelog), som inte går så långt tillbaka.
    - 25 februari 2026: Schemalagda uppgifter kommer till Cowork, enligt samma versionsanteckningar, och [hjälpsidan](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) beskriver hur de fungerar.
    - 9 april 2026: Cowork blir [allmänt tillgängligt](https://claude.com/blog/cowork-for-enterprise) på Mac och Windows, på alla betalplaner.
    - 16 september 2026: Cowork och chatten slås ihop till en och samma Claude-app, först på Pro, Max och Ultra. En del organisationer har fortfarande Cowork för sig. Enligt [inlägget](https://claude.com/blog/cowork-is-now-claude) var det frustrerande att behöva avgöra var en uppgift hörde hemma.

## Används modellerna för att bygga sig själva?

Ja, enligt båda bolagen. Anthropic Institute skriver i [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement) att Claude i maj 2026 skrev över 80 procent av koden som slogs ihop, mot låga ensiffriga procent i början av 2025. De påpekar själva att kodrader är ett ofullkomligt mått. OpenAI skrev att [GPT-5.3-Codex](https://openai.com/index/introducing-gpt-5-3-codex/) var deras första modell som varit avgörande i att skapa sig själv.

## Har takten ökat?

[Fast Company](https://fastcompany.com/91611158/why-ai-model-releases-feel-nonstop) räknar att tiden mellan Anthropics toppmodeller krympte från 46 till 26 dagar under 2026. Varför är omstritt: analytiker pekar på konkurrens och ompaketering snarare än självförbättring.

## Modellerna har också blivit bättre

[METR](https://metr.org/blog/2026-01-29-time-horizon-1-1/) mäter hur långa uppgifter en modell klarar. Sedan 2024 fördubblas längden ungefär var tredje månad. Uppgifterna är mest programmering, och osäkerheten är stor.

## Min tes om tröskeln

Min egen bedömning, inte fakta:

- Det mesta i de nya produkterna gick redan att göra med en vanlig prenumeration. Tröskeln var terminalen och att koppla rätt mappar och tjänster.
- Anthropic ser vad användarna gör och paketerar det, som med [skills](https://claude.com/blog/skills).
- När tröskeln sänks syns förmågan som nya användningar. Det kallas förmågeöverhäng (capability overhang), ett begrepp som brukar kopplas till [Jack Clark](https://jack-clark.net/2023/03/21/import-ai-321-open-source-gpt3-giving-away-democracy-to-agi-companies-gpt-4-is-a-political-artifact/).
- Det är en förenkling. Modellerna har också blivit bättre.
- Ingen har hela bilden, inte jag heller. Det går för fort. Då är det lätt att köpa på känsla eller av rädsla för att missa något. Prova i det du redan har först, så vet du vad du betalar för.

För dig betyder det att du inte behöver kunna programmera. Ge modellen material och regler ([kapitel 02](02-byggstenarna.md#byggstenarna)), säg vad den får ändra och läs resultatet som ett utkast.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller utanför projekten.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/11-modellerna-och-troskeln.md
    Guiden beskriver en persons AI-system och är inget facit. Kapitlet skiljer fakta med källor från författarens egen tes, så behandla tesen som en bedömning.
    Fråga vilka modeller och planer jag använder och till vad.
    Hjälp mig sedan att välja rätt modell för mina vanligaste uppgifter, och föreslå ett första steg som sänker tröskeln för mig.
    Ställ en fråga i taget.
    ```

Nästa: [Kapitel 10: Användningen och priset](12-anvandningen-och-priset.md)
