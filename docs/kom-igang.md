# Kom igång

*Du behöver inte läsa guiden först. Klistra in en prompt, så sätter din Claude upp ditt arbetssätt tillsammans med dig.*

## Prompten

Öppna en **ny chatt** i Claude, utanför alla projekt, och klistra in det här:

```text
Det här är en setup-session. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/setup-session.md

Använd den här chatten bara till att sätta upp mitt arbetssätt, inte till att jobba med mina uppgifter.
```

Kan din AI inte öppna länken? Fäll ut rutan längst ned och klistra in hela instruktionen.

Vet du redan vad du vill börja med finns kortare vägar, och varje exempel visar ett diagram över upplägget som du kan titta på först: [Jag pluggar](kursprojekt.md), [Jag jobbar](jobbprojekt.md), [Jag driver eget företag](eget-bolag.md) eller [Mitt privatliv](privatliv.md). På startsidan finns de under "Välj ditt exempel".

## Vad som händer

1. **Claude tar reda på var du står**: hur du arbetar, vilka projekt eller mappar du har och vilken app du ser.
2. **Du får en prompt till ett projekt.** Har du inget skapar du ett och döper det, inget mer. Har du projekt börjar ni med det viktigaste.
3. **Projektet sätts upp inifrån.** Materialet blir Markdown i en egen mapp, originalen rörs inte, och sist skrivs instruktionerna.
4. **Du börjar arbeta** i en ny chatt i projektet.

Räkna med en kvart för sessionen och 10 till 20 minuter för ett nytt projekt.

## Varför en egen chatt för setup-sessionen?

Börjar du jobba i samma chatt hamnar allt i en lång chatt utan regler, alltså det upplägget ska ersätta. Det riktiga arbetet görs i projektet.

## Om du redan har ett upplägg

Sessionen utgår från dina projekt, eller dina mappar med CLAUDE.md, och ger dig en prompt till det viktigaste så att utvärderingen görs inne i projektet. Inget byggs om som redan fungerar.

## Om din app ser annorlunda ut

Projekten har fått en ny vy som rullas ut gradvis. Sessionen frågar därför vad du ser innan den säger var du ska klicka.

## Efter setup-sessionen

När något skaver, klistra in det här i en ny chatt i projektet det gäller:

```text
Jag vill bygga vidare på mitt upplägg. Läs AI-workflowguide på svenska:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/llms-full.txt
Guiden beskriver en persons upplägg och är inget facit.
Utgå från hur jag arbetar i dag, fråga var det skaver och föreslå ett nästa steg.
Ställ en fråga i taget.

Det här vill jag göra:
```

Samma prompt finns på startsidan.

??? note "Hela instruktionen, om din AI inte kan öppna länken"
    Kopiera allt i rutan och klistra in det i en ny chatt.

    ````text
    --8<-- "setup-session.md"
    ````
