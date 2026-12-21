---
granskad: 2026-12-21
---

# Kom igång

*Du behöver inget system för att börja och inte läsa guiden först. Vet du vad du vill ha, till exempel ett projekt för en kurs, går du direkt till ditt exempel. Annars klistrar du in en prompt, så hjälper din Claude dig.*

## Vet du vad du vill ha?

Då behöver du inte set-up-sessionen. Välj ditt exempel, skapa ett projekt och klistra in startprompten där: [Plugget](kursprojekt.md) (några minuter, Claude hittar kursen själv och du loggar bara in på lärplattformen), [Jobbet](jobbprojekt.md), [Eget företag](eget-bolag.md) eller [Privatlivet](privatliv.md). Varje exempel visar ett diagram över systemet som du kan titta på först.

## Vet du inte var du ska börja?

Öppna en **ny chatt** i Claude, utanför alla projekt, och klistra in det här:

```text
Det här är en set-up-session. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/setup-session.md

Använd den här chatten bara till att sätta upp mitt arbetssätt, inte till att jobba med mina uppgifter.
```

Kan din AI inte öppna länken? Fäll ut rutan längst ned och klistra in hela instruktionen.

## Vad som händer

1. **Claude tar reda på var du står**: hur du arbetar, vilka projekt eller mappar du har och vilken app du ser.
2. **Du får en prompt till ett projekt.** Vill du bara ha ett projekt för en sak får du direkt startprompten för det. Har du inget skapar du ett och döper det, inget mer. Har du projekt börjar ni med det viktigaste.
3. **Projektet sätts upp inifrån.** Materialet blir Markdown i en egen mapp, originalen rörs inte, och sist skrivs instruktionerna.
4. **Du börjar arbeta** i en ny chatt i projektet.

Räkna med några minuter för ett kursprojekt och en kvart för sessionen plus 10 till 20 minuter för ett nytt projekt i övrigt.

## Varför en egen chatt för set-up-sessionen?

Börjar du jobba i samma chatt hamnar allt i en lång chatt utan regler, alltså det som systemet ska ersätta. Det riktiga arbetet görs i projektet.

## Om du redan har ett AI-system

Sessionen utgår från dina projekt, eller dina mappar med CLAUDE.md, och ger dig en prompt till det viktigaste så att utvärderingen görs inne i projektet. Inget byggs om som redan fungerar.

## Om din app ser annorlunda ut

Projekten har fått en ny vy som rullas ut gradvis. Sessionen frågar därför vad du ser innan den säger var du ska klicka.

## Vad händer med det jag skriver?

Du väljer själv om dina chattar får användas för att förbättra modellerna, och det finns några saker du aldrig ska lägga in. Det tar fem minuter att läsa: [Dina uppgifter och säkerhet](sakerhet.md).

## När du redan har ett projekt

När något skaver, klistra in det här i en ny chatt i projektet det gäller:

```text
Jag vill bygga vidare på mitt AI-system. Läs AI-workflowguide på svenska:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/llms-full.txt
Guiden beskriver en persons AI-system och är inget facit.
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
