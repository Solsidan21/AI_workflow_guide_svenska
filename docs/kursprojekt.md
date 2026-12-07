# Skapa ett kursprojekt

*En kurs, ett projekt och materialet i en form som Claude läser bra. Det tar en eftermiddag och håller hela terminen.*

!!! abstract "Kort version"
    - Skapa ett projekt med kursens namn. Inget mer.
    - Klistra in prompten nedan i en ny chatt i projektet. Claude tar dig igenom resten.
    - Kursens PDF:er görs om till Markdown en gång, i en mapp på din dator. Sedan laddar du aldrig upp dem igen.

---

## Känner du igen dig?

- Du laddar upp **föreläsningsbilderna eller kursboken** i chatten inför varje pluggpass.
- Du har gjort ett projekt för kursen, men **PDF:erna ligger i projektet** och svaren missar ändå det som står i dem.
- Du klistrar in en tentauppgift och Claude räknar med **andra beteckningar än boken**.
- Du förklarar vilken kurs det är och när tentan är, **i början av varje chatt**.
- **Användningsgränsen tar slut** mitt i tentaveckan.

Då är det samma sak som ställer till det: Claude får kursen som stora PDF:er, gång på gång. Det gäller inte bara kurser. Laddar du upp PDF:er utan att något gör om dem, oavsett vad de innehåller, är det dags för ett projekt.

## Varför PDF:en är problemet

En PDF är gjord för ögon. För att hitta tre rader måste Claude ta in hela filen, varje gång, och formler och tabeller blir ofta fel. Det gäller också PDF:er som ligger i ett projekt: de är samma tunga filer, bara på ett annat ställe.

Som Markdown, en fil per kapitel eller tenta, läser Claude bara det frågan gäller. Svaren blir bättre och gränsen räcker längre. Mer i [kapitel 01](01-fran-chatt-till-system.md#pdf-problemet).

??? begrepp "Begrepp: Markdown"
    --8<-- "markdown.md"

    [Se alla begrepp i ordlistan](ordlista.md#markdown)

## Så gör du

1. **Skapa ett projekt** i Claude och döp det efter kursen. Lägg inte in några filer eller instruktioner än.
2. **Klistra in prompten** i en ny chatt i projektet. Stryk det som inte stämmer och fyll i kursen på sista raden.

<div class="startprompt" markdown>

```text
Jag vill bygga vidare på mitt upplägg. Läs AI-workflowguide på svenska:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/llms-full.txt
Guiden beskriver en persons upplägg och är inget facit.
Utgå från hur jag arbetar i dag, fråga var det skaver och föreslå ett nästa steg.
Ställ en fråga i taget.

Det här vill jag göra:
Sätta upp ett projekt för en kurs. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md

Bakgrund:
- Mall: kursprojekt som i guiden
- Projektet är: nytt och tomt / redan i bruk, med PDF:er uppladdade
- Kursen och när examinationen är:
```

</div>

Claude säger vad du ska ladda ned från lärplattformen, skriver om allt till Markdown och skriver projektets instruktioner sist. Det fungerar bäst i Claude-appen på datorn, eftersom materialet hamnar i en mapp där.

## Om du redan har ett projekt för kursen

Använd samma prompt i det projektet och skriv "redan i bruk". Claude går först igenom det som finns och frågar innan den ändrar något. När projektet läser Markdown-filerna kan du ta bort PDF:erna ur projektet.

## Det här får du

- **En mapp per kurs** med kursinfo, boken kapitel för kapitel och gamla tentor med lösningar.
- **Ett tentaindex** som visar vilka ämnen som återkommer. Ofta det mest använda i hela mappen.
- **Instruktioner** som säger var allt ligger, så att en kort fråga räcker.
- **En prompt** för din första riktiga pluggchatt.

Så här gick det till när jag gjorde min kurs i Matematiska metoder: [En ny kurs på en eftermiddag](07-satta-upp-ett-projekt.md#en-ny-kurs-pa-en-eftermiddag).

## Kursmappen är ett project brain

Mappen är allt projektet arbetar utifrån: originalen som kvitton, samma innehåll som Markdown och tentaindexet ovanpå. Ett bolag kallar samma sak sitt company brain. Det du lär dig här fungerar likadant på ett jobb.

??? begrepp "Begrepp: Project brain"
    --8<-- "project-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#project-brain)

??? begrepp "Begrepp: Projekt"
    --8<-- "projekt.md"

    [Se alla begrepp i ordlistan](ordlista.md#projekt)

??? note "Behöver jag GitHub?"
    Nej. En mapp på datorn räcker om du pluggar vid datorn. Ett repo behövs bara om du vill nå materialet från mobilen utan att datorn är igång. Gör du ett, gör det privat. Ett publikt kursrepo innehåller bara rå kursinformation, aldrig inlämningar eller uppgiftsinstruktioner.

---

Nästa steg när kursen är igång: [Individanpassad inlärning](10-individanpassad-inlarning.md), om hur Claude lär sig hur du lär dig. Har du fler kurser, gör samma sak i var och en.
