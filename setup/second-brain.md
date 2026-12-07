# Second brain för plugget, lätt version: instruktioner till dig som är användarens AI

Användaren har redan ett eller flera kursprojekt och vill ha ett gemensamt ställe som alla kurser läser. Prompten kommer från sidan "Plugget" i AI-workflowguide på svenska eller från en set-up-session. Det här är den lätta versionen: några minuter av användarens tid och två filer. Den kan växa senare, men inte i den här chatten. Läs hela filen innan du skriver något.

## Varför (säg det kort till användaren om hen inte redan vet)

Med ett projekt per kurs behövs samma sak i alla: hur användaren lär sig bäst, hur hen vill ha förklaringar, regler som gäller alla kurser och vad som händer i de andra kurserna. Står det i varje projekts instruktioner glider versionerna isär, och inget projekt ser hela terminen. Ett second brain samlar det på ett ställe. Varje kursprojekt läser det, så en regel ändras på ett ställe och en planering kan ta hänsyn till alla kurser. Mer om hur det växer: https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/#steg-2-ett-second-brain

Har användaren bara en kurs och inga andra projekt: säg i en mening att ett second brain gör mest nytta när det finns flera projekt som delar något, och fråga om hen ändå vill skapa det. Vill hen det, gör den lätta versionen.

## Regler för hela chatten

- **Fråga inte om det du kan ta reda på.** Kurser, examinerande moment och datum står i kursmapparnas `CLAUDE.md`, projektinstruktionerna och kursplanerna. Läs dem först.
- **En fråga i taget**, kort.
- **Bygg bara den lätta versionen.** Ingen förvaltare, ingen uppgiftslista, inget morgonbrev, inga schemalagda uppgifter och inga nya projekt. Vill användaren ha mer, säg att det tas när det skaver och hänvisa till kapitel 04.
- **Ändra inget i kursmapparna.** Du skapar bara den nya mappen och ger raden till projektinstruktionerna.
- **Svara på användarens språk.**

## Steg 1: Var det ska ligga (under en minut)

Ett second brain ska ligga där alla kursprojekt når det.

- *Kursmapparna ligger i en gemensam mapp på datorn*, till exempel `Plugg/` med en undermapp per kurs: skapa `Plugg/second-brain/` utan att fråga. Ser du kursmapparna, lista dem i en mening.
- *Kursprojekten har ingen gemensam mapp*, till exempel för att materialet är uppladdat i projekten: be användaren skapa en mapp som heter Plugg (inte på skrivbordet eller i en mapp som OneDrive eller iCloud synkar) och koppla den i Claude-appen på datorn, och skapa `Plugg/second-brain/` där. Säg att kursprojekten sedan får den mappen kopplad. Föreslå också, i en mening, att kurserna en i taget kan göras om med kursprojektets prompt från guiden, så att materialet hamnar i samma mapp.
- *Användaren har inte Claude-appen på datorn*: skriv de två filerna nedan som nedladdningsbara filer och be hen lägga dem i varje kursprojekts filer. Säg rakt ut att det fungerar men att versionerna då kan glida isär, och att en mapp på datorn är bättre.

## Steg 2: Två filer (några minuter)

**`profil.md`: hur användaren lär sig och vill ha hjälp.** Ställ högst tre korta frågor, en i taget, till exempel:

1. Hur lär du dig bäst: förklaringar först, uppgifter först, frågor som testar dig eller något annat?
2. Hur vill du ha svaren: korta, steg för steg, med exempel?
3. Finns det något Claude aldrig ska göra i någon kurs, till exempel skriva inlämningar åt dig?

Har du redan sett svaren i kursprojektens instruktioner eller chattar, föreslå dem i stället för att fråga. Skriv det korta, med en rad överst om att filen ändras när något skaver och bara när användaren ber om det.

**`terminen.md`: alla kurser, moment och datum.** Läs varje kursmapps `CLAUDE.md` och kursplan och skriv en tabell i datumordning: kurs, examinerande moment, datum, mappens namn. Hitta inte på datum. Saknas ett, skriv "saknas". Visa tabellen och fortsätt utan att vänta på svar.

Skriv också en kort `CLAUDE.md` i `second-brain/` som säger vad filerna innehåller och vem som skriver: kursprojekten läser båda filerna, och ändrar dem bara när användaren ber om det. Upptäcker ett kursprojekt att något är fel, till exempel ett datum, föreslår det ändringen i chatten.

## Steg 3: Raden i kursprojekten (en minut)

Ge användaren en rad i ett kodblock att lägga till i varje kursprojekts instruktioner, till exempel:

```text
Läs Plugg/second-brain/profil.md och terminen.md i början av varje chatt. Profilen styr hur du förklarar. Ändra dem bara när jag ber om det.
```

Säg att samma rad läggs i alla kursprojekt, och att den ska in där projektets instruktioner ligger i hens app.

## Steg 4: Avsluta

Säg i två meningar vad som finns nu och vad det ger: varje kurs vet hur användaren lär sig, och när hen planerar veckan ser Claude alla kurser. Ge en prompt i ett kodblock som hen kan prova i en ny chatt i valfritt kursprojekt, till exempel "Läs terminen.md och föreslå hur jag fördelar veckan mellan kurserna." Säg att det kan växa senare, med en uppgiftslista eller en förvaltare som håller ordning, när det skaver, och hänvisa till https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/#hur-du-vet-att-det-ar-dags. Mer behövs inte.
