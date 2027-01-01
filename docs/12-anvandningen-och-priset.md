---
granskad: 2027-01-01
---

# Kapitel 10: Användningen och priset

*Varför du slår i taket, hur du slipper och vad en vanlig prenumeration räcker till.*

!!! abstract "Kort version"
    - Vid varje meddelande läses hela chatten om. En lång chatt blir dyrare för varje fråga.
    - Ny chatt per uppgift, Markdown i stället för PDF och rätt modell ger mest effekt.
    - En vanlig prenumeration har räckt långt för hela mitt system.
    - Färdiga AI-tjänster bygger oftast på samma modeller som du redan har. Betala för det du inte kan eller vill bygga själv.

---

## Vad du redan betalar för

!!! info "Läget januari 2027"
    - **Free:** 0 dollar, upp till fem projekt, Sonnet och Haiku.
    - **Pro:** 20 dollar i månaden (17 vid årsbetalning). Opus och Claude Code.
    - **Max:** 100 dollar, fem gånger Pros användning. Upp till hälften av veckogränsen får gå till Fable.
    - **Ultra:** 200 dollar, tio gånger Pro per vecka, och ingen femtimmarsgräns för verifierade konton.
    - **Gränserna:** en sessionsgräns över fem timmar och en veckogräns, gemensamma för appen och Claude Code.
    - **ChatGPT** har motsvarande nivåer på [chatgpt.com/pricing](https://chatgpt.com/pricing).

    Priser utan moms. Källor: [claude.com/pricing](https://claude.com/pricing), [supportsidan om gränser](https://support.claude.com/en/articles/11647753-understanding-usage-and-length-limits). Det ändras, kontrollera själv. Fråga om ditt lärosäte har ett avtal.

Pro räcker långt för det guiden beskriver. Börja gärna gratis och uppgradera när du vill ha lokala mappar, schemalagda uppgifter eller Claude Code.

## Varför långa chattar blir dyra

Modellen minns inget själv. Vid meddelande femtioett läses alla femtio tidigare om, plus filerna. Tjugo frågor i en lång chatt kostar mycket mer än tjugo frågor i varsin ny. En cache mildrar det, men den går ut efter en stunds paus.

En PDF kostar några tusen tokens per sida. En kursbok på trehundra sidor kan bli en miljon tokens, som läses om vid varje meddelande.

??? begrepp "Begrepp: Token"
    --8<-- "token.md"

    [Se alla begrepp i ordlistan](ordlista.md#token)

## Vad du kan göra åt det

- **Ny chatt per uppgift.** I ett projekt finns instruktioner och material kvar.
- **Be om en sammanfattning** av läget innan du byter, och klistra in den i den nya chatten.
- **Markdown i stället för PDF** ([kapitel 07](07-satta-upp-ett-projekt.md#fran-pdf-till-markdown)).
- **Material i projektet**, inte uppladdat i chatten. Det cachas, och på betalplanerna hämtar Claude bara det relevanta när materialet är stort.
- **Rätt modell.** Spara toppmodellen till det som kräver den.
- **Samla frågor** i ett meddelande.

## Orkestrering: låt en agent delegera

Vid stora uppgifter kan huvudchatten dela ut delar till subagenter. Varje subagent börjar med ren kontext, gör jobbet och lämnar en kort rapport. Huvudchatten hålls kort och billig, och läsning kan köras på en billig modell. Det kostar mer för små uppgifter, så använd det bara när det annars blir tiotals sidor att läsa.

??? begrepp "Begrepp: Subagent"
    --8<-- "subagent.md"

    [Se alla begrepp i ordlistan](ordlista.md#subagent)

??? example "En projektinstruktion för orkestrering"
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

## Låt AI skriva prompterna

Claude har hela sammanhanget framför sig och skriver därför ofta bättre prompter till en subagent än du gör för hand. Beskriv målet och låt Claude formulera resten.

## Vad mitt eget system täcker

| Behov | Så löser jag det |
|---|---|
| Svar som utgår från mitt material | Kursmaterial, anteckningar och gamla tentor i ett projekt eller en lokal mapp. Det är samma byggstenar, och du behöver inte alla (kapitel 02 och 07) |
| Svar på mitt sätt | En regelfil med mina egna regler, alltså projektinstruktioner eller en `CLAUDE.md` (kapitel 02 och 05) |
| Övning och test | Gamla tentor, uppgifter med ankare och en logg över misstag (kapitel 08) |
| Planering och påminnelser | Ett projekt per område och schemalagda uppgifter, och hos mig även ett second brain med en förvaltare (kapitel 04 och [Mitt system](09-mitt-system.md)) |
| Återkommande arbetsflöden | Skills och skript, till exempel ett uppgiftsindex som genereras automatiskt (kapitel 02 och 08) |

## Bygga själv eller betala

Många AI-tjänster för studier och yrken bygger på samma modeller som du redan har, med ordnade källor och instruktioner i ett eget gränssnitt. Mycket av det går att sätta upp i ett vanligt abonnemang, och det är det den här guiden visar. Betala för det du inte kan eller vill bygga själv.

| | Bygg själv | Betala för |
|---|---|---|
| **Privatperson** | Det mesta: projekt, material, regler, minne | En funktion som chatten saknar, eller tid du inte vill lägga |
| **Bolag** | På plattformen ni redan har, i stället för ett lager ovanpå | Avtal, säkerhet och regelefterlevnad, kopplingar ni inte kan underhålla själva, hjälp att bygga det när ni saknar tid eller kunskap |

Många tjänster når du dessutom som kopplingar direkt i Claude. Då använder du tjänsten där du redan arbetar.

Skillnaden är vem som håller i det. I ett eget system bestämmer du själv att Claude ska visa stegen och att misstagen loggas. Det är mer frihet och mer ansvar.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller utanför projekten.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/12-anvandningen-och-priset.md
    Guiden beskriver en persons AI-system och är inget facit. Ta det som passar mig.
    Fråga vilken plan jag har, hur jag använder den och om jag brukar slå i taket.
    Hjälp mig sedan att se vilka vanor som drar mest och om min plan räcker.
    Ställ en fråga i taget.
    ```

Det var sista kapitlet. Se hur jag själv har gjort i [Mitt system](09-mitt-system.md), eller slå upp ett ord i [ordlistan](ordlista.md).
