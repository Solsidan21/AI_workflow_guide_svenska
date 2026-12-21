# AI-workflowguide på svenska: från chatt till eget system

**Läs guiden på [solsidan21.github.io/AI_workflow_guide_svenska](https://solsidan21.github.io/AI_workflow_guide_svenska/).**

Samma AI-modeller finns tillgängliga för alla. Det som avgör nyttan är vad modellen får att arbeta med: källor, regler, verktyg och rutiner. Här beskriver jag hur jag har byggt mitt eget personliga AI-system med en vanlig prenumeration, och varför jag gjorde som jag gjorde. Det är en mall att jämföra med, inget facit. Claude är huvudspåret, och ChatGPT och Codex tas upp där det finns motsvarigheter.

Guiden går att använda på två sätt. Du kan klistra in startprompten nedan i din Claude och ha ett samtal om hur du arbetar i dag och vad du kan förbättra. Eller så slår du upp en viss del på sajten för att förstå hur den fungerar.

Jag använder mina egna universitetskurser som konkret exempel, framför allt Flervariabelanalys ([kursrepot finns här](https://github.com/Solsidan21/Flervariabelanalys_ht26)). Plugget är exemplet, inte ämnet. Samma tänk fungerar i ett jobb, en hobby eller i vardagen, och det spelar ingen roll om du arbetar i projekt i Claude-appen eller i lokala mappar med CLAUDE.md.

## Kom igång

Klistra in det här i en helt ny chatt i Claude (eller ChatGPT), utanför alla projekt:

```text
Det här är en set-up-session. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/setup-session.md

Använd den här chatten bara till att sätta upp mitt arbetssätt, inte till att jobba med mina uppgifter.
```

Din Claude frågar hur du arbetar i dag, vilka projekt du har och vad du främst vill få gjort. Har du inga projekt skapar du ett för ditt arbete. Har du redan projekt börjar ni med det viktigaste. Projektet sätts sedan upp inifrån i en egen kort set-up, där materialet görs om till Markdown innan instruktionerna skrivs. Instruktionerna den följer finns i [`setup/`](setup/). Läs mer på sidan [Kom igång](docs/kom-igang.md).

## Innehåll

**Exempel**

[Plugget](docs/kursprojekt.md), [Jobbet](docs/jobbprojekt.md), [Eget företag](docs/eget-bolag.md) och [Privatlivet](docs/privatliv.md) visar var sitt system i diagram som zoomar in nivå för nivå, och [Mitt system](docs/09-mitt-system.md) visar mitt eget.

**Del 1: Varför**

1. [Från chatt till system](docs/01-fran-chatt-till-system.md): samma modell, olika förutsättningar, och varför kontext slår långa prompter

**Del 2: Modellen**

2. [Byggstenarna](docs/02-byggstenarna.md): regler, material, minne och automatisering, lager av regler, CLAUDE.md och skills
3. [Tio sorters information](docs/03-tio-sorters-information.md): vem skriver, hur det ändras och vem läser
4. [Hur systemet växer](docs/04-hur-systemet-vaxer.md): ett projekt, second brain och förvaltare
5. [Varven](docs/05-varven.md): uppsättning, användning, utvärdering och städning
6. [Var saker ligger](docs/06-var-saker-ligger.md): bara datorn eller även mobilen, och att du äger ditt system

**Del 3: I praktiken**

7. [Sätta upp ett projekt](docs/07-satta-upp-ett-projekt.md): materialet först, instruktionerna sist
8. [Individanpassad inlärning](docs/10-individanpassad-inlarning.md): en kurs formad efter hur jag lär mig

[GitHub från noll](docs/github.md): konto, ett privat repo och kopplingen till Claude

[Dina uppgifter och säkerhet](docs/sakerhet.md): vad Claude sparar, vad en koppling får göra och vad du aldrig lägger in

**Del 4: Bakgrund**

9. [Modellerna och tröskeln](docs/11-modellerna-och-troskeln.md): modelltrappan och varför det ser ut som att AI plötsligt kan mer
10. [Användningen och priset](docs/12-anvandningen-och-priset.md): användningsgränsen och vad en prenumeration räcker till

[Nytt](docs/nytt.md): det som har ändrats i verktygen och i guiden, och en rutin för att hålla ditt system aktuellt

[Vem står bakom](docs/vem-star-bakom.md)

[Ordlista](docs/ordlista.md)

## Teknik

Sajten byggs med MkDocs Material och publiceras automatiskt när main uppdateras. Begreppsförklaringarna skrivs en gång i `begrepp/` och visas både som hopfällbara rutor i kapitlen och i ordlistan. Set-up-instruktionen skrivs en gång i `setup/` och visas även i en hopfälld ruta på sidan Kom igång. Filerna `llms.txt` och `llms-full.txt` samlar hela guiden i ett format som din egen AI kan läsa, och byggs om med `python3 scripts/build_llms.py` efter varje ändring i `docs/` eller `begrepp/`.

Ändringar görs i PR:er mot main. Kontrollen `check` (`.github/workflows/check.yml`, samma som `python3 scripts/kontroll.py`) bygger sajten, letar efter döda länkar och provar sidorna på dator och mobil. PR:en mergas av sig själv när kontrollen är grön.
