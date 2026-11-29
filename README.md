# AI-workflowguide på svenska: från chatt till eget system

**Läs guiden på [solsidan21.github.io/AI_workflow_guide_svenska](https://solsidan21.github.io/AI_workflow_guide_svenska/).**

Samma AI-modeller finns tillgängliga för alla. Det som avgör nyttan är vad modellen får att arbeta med: källor, regler, verktyg och rutiner. Här beskriver jag hur jag har byggt mitt eget upplägg med en vanlig prenumeration, och varför jag gjorde som jag gjorde. Det är en mall att jämföra med, inget facit. Claude är huvudspåret, och ChatGPT och Codex tas upp där det finns motsvarigheter.

Guiden går att använda på två sätt. Du kan klistra in startprompten nedan i din Claude och ha ett samtal om hur du arbetar i dag och vad du kan förbättra. Eller så slår du upp en viss del på sajten för att förstå hur den fungerar.

Jag använder mina egna universitetskurser som konkret exempel, framför allt Flervariabelanalys ([kursrepot finns här](https://github.com/Solsidan21/Flervariabelanalys_ht26)). Plugget är exemplet, inte ämnet. Samma tänk fungerar i ett jobb, en hobby eller i vardagen, och det spelar ingen roll om du arbetar i projekt i Claude-appen eller i lokala mappar med CLAUDE.md.

## Kom igång

Klistra in det här i en helt ny chatt i Claude (eller ChatGPT), utanför alla projekt:

```text
Det här är en setup-session. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/setup-session.md

Använd den här chatten bara till att sätta upp mitt arbetssätt, inte till att jobba med mina uppgifter.
```

Din Claude frågar hur du arbetar i dag, vilka projekt du har och vad du främst vill få gjort. Har du inga projekt skapar du ett för ditt arbete. Har du redan projekt börjar ni med det viktigaste. Projektet sätts sedan upp inifrån i en egen kort setup, där materialet görs om till Markdown innan instruktionerna skrivs. Instruktionerna den följer finns i [`setup/`](setup/). Läs mer på sidan [Kom igång](docs/kom-igang.md).

## Innehåll

**Del 1: Grunden**

1. [Från chatt till system](docs/01-fran-chatt-till-system.md): byggstenarna och verktygen som är olika ingångar till dem
2. [Kontext i stället för långa prompter](docs/02-kontext.md): därför räcker en kort fråga
3. [Struktur som kontext](docs/03-struktur.md): mappar, Markdown, CLAUDE.md och skills

**Del 2: Mitt system**

4. [Arkitekturen](docs/04-arkitekturen.md): lager av regler, dela resultat mellan områden och var saker ligger hos mig
5. [Individanpassad inlärning](docs/05-individanpassad-inlarning.md): en kurs formad efter hur jag lär mig
6. [Hjärnan](docs/06-hjarnan.md): mitt centrala översiktsprojekt, ett exempel och inget steg alla behöver
7. [Att bygga vidare på](docs/07-bygga-vidare.md): sätt att utveckla upplägget

**Del 3: Bakgrund**

8. [Modellerna](docs/08-modellerna.md): Haiku, Sonnet, Opus och Mythos-nivån, benchmarks och produkt mot modell
9. [Tröskeln, inte förmågan](docs/09-troskeln.md): varför det mesta har gått att göra länge och vad som faktiskt har ändrats
10. [Därför slår du i taket](docs/10-anvandningsgransen.md): användningsgränsen och hur du får mer för mindre
11. [Vad en prenumeration räcker till](docs/11-vad-en-prenumeration-racker-till.md): vad du redan betalar för och när en färdig tjänst är värd pengarna
- [Bilaga: Samma upplägg i arbetslivet](docs/bilaga-arbetsliv.md)
- [Ordlista](docs/ordlista.md)

## Mallar

I [`templates/`](templates/) finns färdiga mallar med CLAUDE.md och skills för private equity, konsultarbete och marknadsföring.

## Teknik

Sajten byggs med MkDocs Material och publiceras automatiskt när main uppdateras. Begreppsförklaringarna skrivs en gång i `begrepp/` och visas både som hopfällbara rutor i kapitlen och i ordlistan. Setup-instruktionen skrivs en gång i `setup/` och visas även i en hopfälld ruta på sidan Kom igång. Filerna `llms.txt` och `llms-full.txt` samlar hela guiden i ett format som din egen AI kan läsa, och byggs om med `python3 scripts/build_llms.py` efter varje ändring i `docs/` eller `begrepp/`.
