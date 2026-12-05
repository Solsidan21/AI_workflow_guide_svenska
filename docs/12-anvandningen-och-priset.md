# Kapitel 12 — Användningen och priset

*Många når användningsgränsen utan att bygga något alls. Det beror oftast på några få vanor som går att ändra. Och med en vanlig prenumeration har du redan en av de bästa modellerna som finns, så frågan är hur långt den räcker.*

!!! abstract "Kort version"
    - Vid varje nytt meddelande bearbetar modellen hela konversationen igen, så en lång chatt blir dyrare för varje meddelande.
    - Stora filer, särskilt PDF, och toppmodellen med mycket tänkande drar mest.
    - Ny chatt per uppgift, Markdown i stället för PDF, material i projektets kontext och rätt modell för rätt uppgift är det som gett störst effekt för mig.
    - En vanlig prenumeration på Claude eller ChatGPT har räckt långt för mitt eget upplägg.
    - Projekt finns redan på gratisnivån, och på betalplanerna tillkommer bland annat Claude Code och mer användning. Innehållet skiljer sig åt mellan planer, så kontrollera själv.
    - Färdiga AI-tjänster kan vara värda pengarna i vissa fall, men de bygger på samma modeller.

---

## Planer och priser

Priser och gränser ändras ofta, så läs alltid av leverantörens egen sida innan du bestämmer dig.

!!! info "Läget november 2026"
    **Claude** ([claude.com/pricing](https://claude.com/pricing)): Free har begränsad användning och upp till fem projekt. Pro kostar 20 dollar i månaden, eller 17 dollar i månaden vid årsbetalning, och ger mer användning och Claude Code. Max kostar 100 dollar i månaden och ger fem gånger så mycket användning som Pro. Ultra kostar 200 dollar i månaden och ger tio gånger Pro. Dessutom finns Team och Enterprise för organisationer. När Cowork blev en del av Claude-appen rullades det ut till Pro, Max och Ultra först ([claude.com/blog/cowork-is-now-claude](https://claude.com/blog/cowork-is-now-claude)). Anthropic har ingen egen studentrabatt på prissidan, men ditt lärosäte kan ha ett avtal, så fråga.

    **ChatGPT** ([chatgpt.com/pricing](https://chatgpt.com/pricing)): en gratisnivå och flera betalnivåer, där de högre ger mer av agentläge, Codex och djup research.

Min egen bedömning är att Claude Pro räcker långt för det som beskrivs i guiden. Det går att börja på gratisplanen med projekt och chatt och uppgradera när du märker att du vill ha lokala mappar, schemalagda uppgifter eller Claude Code. Resten av kapitlet går igenom vad en prenumeration räcker till.

När jag först fick en betald plan trodde jag att gränsen var till för dem som bygger program. Sedan nådde jag den mitt i en tentaperiod, med enbart förklaringar och övningsfrågor. Det är vanligt. Orsaken ligger sällan i att du frågar för mycket. Den ligger i hur mycket modellen måste läsa varje gång du frågar.

## Hur gränsen fungerar

Anthropic beskriver två slags gränser: en sessionsgräns som räknas över fem timmar från ditt första meddelande, och veckogränser. Förbrukningen delas mellan Claude-appen, oavsett om du är på webben, datorn eller mobilen, och Claude Code, så det är ett gemensamt förråd. Hur mycket som finns kvar ser du i inställningarna, under användning. Anthropic förbehåller sig dessutom rätten att justera gränserna, så exakta tal är det ingen idé att lära sig utantill. Det som däremot består är vad som driver förbrukningen.

!!! info "Läget november 2026"
    - **Pro:** grundnivån, en femtimmarsgräns och en veckogräns.
    - **Max:** fem gånger så mycket som Pro.
    - **Ultra:** tio gånger Pro per vecka, och ingen femtimmarsgräns för verifierade konton.
    - **Free:** har också gränser, men lägre och utan angiven multipel.
    - På Max och Ultra får upp till hälften av veckogränsen gå till Fable, se [kapitel 11](11-modellerna-och-troskeln.md). När gränsen är nådd kan betalplaner fortsätta med usage credits till API-pris.

    Källor: [claude.com/pricing](https://claude.com/pricing) och [Anthropics supportsida om användningsgränser](https://support.claude.com/en/articles/11647753-understanding-usage-and-length-limits). Kontrollera själv, det ändras.

## Varför långa chattar blir dyra

Det viktigaste att förstå är att modellen inte minns tidigare meddelanden på egen hand. Vid varje nytt meddelande skickas hela konversationen in igen: instruktioner, allt som sagts, bifogade filer. Allt det är kontext som bearbetas på nytt.

??? begrepp "Begrepp: Token"
    --8<-- "token.md"

    [Se alla begrepp i ordlistan](ordlista.md#token)

Ett exempel. Du har en chatt med femtio meddelanden och ställer nummer femtioett. Då bearbetas alla femtio tidigare meddelanden plus det nya, bara för att svara på en kort fråga. Varje meddelande kostar alltså mer än det förra. Tjugo korta frågor i en lång chatt kostar mycket mer än tjugo korta frågor i varsin ny chatt, trots att du skrivit exakt lika mycket.

Det finns en mildrande mekanism som heter caching: det som redan bearbetats och inte ändrats kan återanvändas till en bråkdel av priset. Men cachen är kortlivad. På API-nivå är standardlivslängden fem minuter, och den förlängs varje gång den används. Tar du en längre paus går den ut, och nästa meddelande bearbetar hela historiken till fullt pris igen. Hur länge cachen gäller i Claude-appen har jag inte sett angivet, så siffran fem minuter är en indikation och inget löfte.

Filer gör det värre. En PDF läses som text plus en bild av varje sida. Det blir ungefär några tusen tokens per sida, och det är en uppskattning som varierar med hur tät sidan är. En kursbok på trehundra sidor kan då motsvara en miljon tokens. De nyaste modellerna har ett stort kontextfönster, upp till en miljon tokens på betalplanerna, så boken kanske ryms. Problemet är förbrukningen: allt som ligger i chatten läses om vid varje nytt meddelande. Det är där PDF-problemet från [kapitel 01](01-fran-chatt-till-system.md#pdf-problemet) blir en användningsfråga och inte bara en precisionsfråga.

Anthropics egen lista över vad som driver förbrukningen är i korthet: långa meddelanden, stora bifogade filer, lång pågående konversation, verktyg som Research och webbsökning, modellval, effort-nivån, artifacts och flerstegsuppgifter som att köra kod eller skapa filer. Toppmodellen och mycket tänkande drar mer än en mindre modell med lite tänkande, vilket också syns i priserna i [kapitel 11](11-modellerna-och-troskeln.md).

## Vad du kan göra åt det

Det här är åtgärderna jag själv fått mest ut av, i ungefär den ordningen.

**Ny chatt per uppgift.** När ämnet byts börjar jag om. Historiken från en uppgift hjälper sällan nästa, men du betalar för den ändå. Inom ett projekt eller en lokal mapp finns instruktioner och material kvar, så du förlorar inte mycket.

**Låt Claude sammanfatta läget innan du byter chatt.** Skriv något i stil med: "Sammanfatta var vi är, vad vi bestämt och vad som återstår, så att jag kan fortsätta i en ny chatt." Klistra in sammanfattningen i den nya. Du tar med dig det viktiga och lämnar tiotusentals tokens av omvägar.

**Markdown i stället för PDF.** Samma innehåll som Markdown är en bråkdel av kostnaden och läses exakt som det står. Hur du omvandlar dokument beskrivs i [kapitel 07](07-satta-upp-ett-projekt.md#fran-pdf-till-markdown).

**Material i projektets kontext, inte uppladdat i chatten.** Innehåll i ett projekt cachas, så det räknas mindre när det återanvänds. Dessutom slår RAG på automatiskt på betalplaner när innehållet blir stort, så Claude hämtar bara det som är relevant för frågan i stället för att läsa allt.

??? begrepp "Begrepp: RAG"
    --8<-- "rag.md"

    [Se alla begrepp i ordlistan](ordlista.md#rag)

En brasklapp: du styr inte själv när RAG används, och svaret blir beroende av vad sökningen hittar. Anthropic anger att noggrannheten ska vara jämförbar med att läsa allt, men det är deras eget påstående och jag har inte kunnat pröva det. Vid frågor där det är viktigt att inget missas kontrollerar jag därför mot källan.

**Rätt modell för rätt uppgift.** Jag kör vardagsfrågorna på en lägre nivå och sparar toppmodellen till de tillfällen där den behövs. Bara det här kan märkas tydligt över en vecka.

**Samla frågor.** Tre relaterade frågor i ett komplett meddelande är billigare än tre separata, eftersom varje separat meddelande ger ett nytt varv över hela konversationen.

**Connectors kostar lite.** Påslagna connectors behöver beskrivas för Claude, och det kostar en del tokens, men sällan mycket jämfört med en lång chatt. Jag stänger av dem jag aldrig använder, men lägger hellre tiden på att starta nya chattar oftare. Det gör betydligt mer för både förbrukningen och kvaliteten.

## Orkestrering: låt en agent delegera

När jag arbetar aktivt, alltså bygger om mitt upplägg, går igenom många filer eller skriver längre texter, räcker inte ovanstående. Då låter jag huvudkonversationen delegera till subagenter.

??? begrepp "Begrepp: Subagent"
    --8<-- "subagent.md"

    [Se alla begrepp i ordlistan](ordlista.md#subagent)

Så fungerar det. En subagent börjar med ren kontext, alltså utan historiken från din huvudkonversation. Den får en uppgift, gör jobbet och skickar tillbaka en kort rapport. Allt mellanarbete, som läsning av filer, sökningar och testkörningar, stannar i subagentens egen kontext och belastar inte din huvudchatt. Huvudkonversationen förblir kort, och därmed billig. Dessutom kan modell väljas per subagent, så att läsning och kontroller görs på den billigaste nivån.

Subagenter är väl dokumenterade i Claude Code. Jag använder dem även i Claude-appen när den arbetar agentiskt. Om du bara chattar i en vanlig konversation har du sannolikt inte tillgång till dem, och jag har inte kunnat bekräfta exakt vilka ytor som stöder det, så kolla i din egen app. OpenAIs Codex har en motsvarighet med samma princip.

Här är en projektinstruktion jag utgått från. Den fungerar lika bra i en CLAUDE.md som i projektinstruktionerna, och behöver justeras till din situation:

```text
När vi arbetar aktivt med något som består av flera delar ska du agera orkestrerare.
Dela upp arbetet och delegera avgränsade uppgifter till subagenter i stället för att göra allt i den här konversationen.
Välj den billigaste modell som inte försämrar resultatet:
Haiku för genomläsning och kontroller, Sonnet för skrivande och research, den högsta nivån bara för svåra avvägningar.
Skriv subagenternas prompter själv. Ge varje subagent ett tydligt mål, det underlag den behöver och vad den ska lämna tillbaka.
Be om korta rapporter och låt subagenterna spara sina resultat i filer, så att den här konversationen bara behöver läsa sammanfattningen.
Granska rapporterna innan du går vidare, och berätta för mig om något ser fel ut.
För små uppgifter och snabba frågor ska du svara direkt utan att delegera.
```

Den sista raden är viktig av skäl som jag kommer till strax.

## Låt AI skriva prompterna

En sak som förvånade mig: Claude skriver ofta bättre och mer fullständiga prompter till en subagent än jag själv gör. Skälet är enkelt. Claude har hela sammanhanget framför sig, med dina regler, filerna och vad som redan beslutats, och kan därför ta med det en subagent behöver veta. När jag skriver en prompt för hand glömmer jag halva sammanhanget, eftersom jag har det i huvudet och tar det för givet. Du behöver bara beskriva målet. Resten kan Claude formulera.

## Ett exempel: den här guiden

Den här guiden skrevs om på det sättet. Agenter på Haiku gick igenom befintliga kapitel och gjorde den tråkiga genomläsningen, Sonnet-agenter gjorde research och skrev utkast, och huvudkonversationen styrde arbetet och granskade det som kom tillbaka. Jag skrev inte prompterna till agenterna, det gjorde huvudkonversationen. Mitt jobb var att säga vad guiden skulle bli och att läsa resultatet kritiskt. Utan delegeringen hade huvudkonversationen fyllts av råtext från källor och gamla kapitel långt innan jag var klar.

## Avvägningen

Delegering är inte gratis. Varje subagent måste läsa in sitt eget underlag, och det kostar tokens. Har du tio subagenter som var och en läser samma tre filer har du betalat för de filerna tio gånger. Dessutom tillkommer kostnaden för att skriva uppdragen och läsa rapporterna.

Därför lönar det sig för större uppgifter: många filer, långa dokument, arbete som annars skulle fylla huvudkonversationen med mellanresultat. För en snabb fråga eller en liten ändring är det ofta billigare att fråga direkt. Tumregeln jag använder är att om jag ändå skulle behöva läsa tiotals sidor underlag för att svara, delegerar jag. Annars gör jag det inte.

Själv jagar jag inte det perfekta upplägget. Att byta chatt oftare och göra om PDF-filerna till Markdown räckte långt för mig, och orkestrering lade jag till först när de enkla greppen inte räckte.

## Vad du redan betalar för

Claude har en gratisnivå och flera betalplaner som skiljer sig mest i hur mycket du får använda och vilka modeller som ingår. Redan gratisnivån har projekt. Pro lägger till bland annat Claude Code och fler modeller, och de dyrare planerna ger mer användning. Med Claude-appen på datorn kan du dessutom koppla en lokal mapp och låta Claude arbeta i den.

!!! info "Läget november 2026"
    - **Free:** 0 dollar, upp till fem projekt, Sonnet och Haiku.
    - **Pro:** 20 dollar i månaden, eller 17 dollar per månad vid årsbetalning. Opus, Sonnet och Haiku, och Claude Code.
    - **Max:** 100 dollar i månaden, fem gånger så mycket användning som Pro.
    - **Ultra:** 200 dollar i månaden, tio gånger Pro per vecka.
    - **Team och Enterprise** för organisationer.

    Priserna är utan moms. Källa: [claude.com/pricing](https://claude.com/pricing). Kontrollera själv, det ändras.

Hos OpenAI finns planer på flera nivåer, från gratis till betydligt dyrare. Exakta priser och vad som ingår står på [chatgpt.com/pricing](https://chatgpt.com/pricing). Där finns motsvarigheter som projekt, minne, Codex och uppgifter som körs på schema. Vilken funktion som ingår i vilken plan skiljer sig åt och ändras, så kontrollera innan du bestämmer dig. Kolla även om ditt lärosäte eller din arbetsgivare har ett avtal.

---

## Vad mitt eget upplägg täcker

Resten av guiden visar byggstenarna. Tillsammans täcker de det mesta som en betald AI-tjänst brukar erbjuda:

| Behov | Så löser jag det |
|---|---|
| Svar som utgår från mitt material | Kursmaterial, anteckningar och gamla tentor i ett projekt eller en lokal mapp. Det är samma byggstenar, och du behöver inte alla (kapitel 02 och 07) |
| Svar på mitt sätt | En regelfil med mina egna regler, alltså projektinstruktioner eller en `CLAUDE.md` (kapitel 02 och 05) |
| Övning och test | Gamla tentor, uppgifter med ankare och en logg över misstag (kapitel 10) |
| Planering och påminnelser | Ett projekt per område och schemalagda uppgifter, och hos mig även ett second brain med en förvaltare (kapitel 04 och 09) |
| Återkommande arbetsflöden | Skills och skript, till exempel ett uppgiftsindex som genereras automatiskt (kapitel 02 och 10) |

Inget av det kräver att du kan programmera. Claude skriver skripten och regelfilerna tillsammans med dig. Det som krävs är att du vet vad du vill uppnå och att det du skriver ned är tydligt.

---

## Om färdiga AI-tjänster

Det finns gott om AI-tjänster för studier och för olika yrken: appar som gör flashcards och quiz av dina anteckningar, tjänster som sammanfattar föreläsningar, verktyg för jurister, säljare och utvecklare. Väldigt många av dem bygger på samma modeller som du redan har tillgång till. Det de lägger till är i grunden det den här guiden beskriver, alltså ordnade källor, instruktioner, några skript och arbetsflöden, förpackat i ett snyggare gränssnitt som är bekvämare att använda. För eget bruk kan du bygga mycket av det själv, och då blir det dessutom format efter just dig.

Det finns ändå lägen där jag tycker att en färdig tjänst är värd pengarna:

- Du vill inte bygga något alls och hellre betala för att slippa.
- Du behöver något en chatt saknar, till exempel ett färdigt schema för repetition av flashcards eller en mobilapp för just det.
- Du arbetar med data eller källor som du inte själv har tillgång till, eller med krav på säkerhet och avtal som en privat prenumeration inte uppfyller. Det gäller oftare på jobbet än i plugget.

En sak gäller oavsett verktyg: förklaringar, kort och sammanfattningar som en AI har skapat kan innehålla fel och behöver granskas.

---

## Disciplinen är din

Den verkliga skillnaden mellan ett eget upplägg och en färdig tjänst är inte tekniken utan vem som håller i det. En färdig tjänst tvingar fram ett arbetssätt. I ett eget upplägg är det du som bestämmer att Claude ska visa stegen i stället för att ge svaret, att misstagen loggas och att du testar dig mot gamla tentor. Det är mer frihet och mer ansvar.

Det avgörande är alltså vad du gör med prenumerationen. Du har redan samma modeller som tjänsterna bygger på. Det du lägger till är dina egna källor, dina egna regler och en rutin som får upplägget att fortsätta fungera. Mitt började litet och har blivit bättre för varje vecka, eftersom reglerna justeras när jag använder dem. Det följer också med från studierna till ett jobb.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller utanför projekten.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/12-anvandningen-och-priset.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Fråga vilken plan jag har, hur jag använder den och om jag brukar slå i taket.
    Hjälp mig sedan att se vilka vanor som drar mest och om min plan räcker.
    Ställ en fråga i taget.
    ```

Nästa: [Bilaga: Samma upplägg i arbetslivet](bilaga-arbetsliv.md)
