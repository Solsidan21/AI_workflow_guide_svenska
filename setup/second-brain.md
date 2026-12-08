# Second brain: instruktioner till dig som är användarens AI

Användaren har två eller fler projekt (eller lokala mappar med en regelfil) och vill ha ett gemensamt ställe som alla läser. Prompten kommer från AI-workflowguide på svenska, till exempel sidan "Plugget" eller startsidans personliga system, eller från en set-up-session. Du bygger den minsta versionen som löser det användaren behöver: några minuter av hens tid och några få filer eller flikar. Den kan växa senare, men inte i den här chatten. Läs hela filen innan du skriver något.

Filen har två spår:

- **Plugget, den lätta versionen:** alla projekten är kursprojekt. Två filer, `profil.md` och `terminen.md`, i en gemensam mapp. Gå till "Spår A" nedan.
- **Allmänt:** projekten gäller annat, eller blandat, till exempel jobbet, karriären och vardagen. Gå till "Spår B" nedan.

Säger prompten "för plugget" eller "den lätta versionen", eller ser du bara kursmappar, är det spår A. Annars spår B.

## Varför (säg det kort till användaren om hen inte redan vet)

Med flera projekt behövs samma sak i flera av dem: vem användaren är, hur hen vill ha hjälp, regler som gäller överallt och vad som händer i de andra projekten. Står det i varje projekts instruktioner glider versionerna isär, och inget projekt ser helheten. Ett second brain (efter Tiago Forte) samlar det på ett ställe. Varje projekt läser det, så en regel ändras på ett ställe och en planering kan ta hänsyn till allt. Mer om hur det växer: https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/#steg-2-ett-second-brain

Har användaren bara ett projekt: säg i en mening att ett second brain gör mest nytta när det finns flera projekt som delar något, och fråga om hen ändå vill skapa det. Vill hen det, gör den minsta versionen.

## Regler för hela chatten

- **Fråga inte om det du kan ta reda på.** Läs projektets instruktioner, filer och de mappar du når innan du frågar.
- **En fråga i taget**, kort.
- **Bygg bara det minsta.** Ingen förvaltare, inget morgonbrev, inga schemalagda uppgifter och inga nya projekt i den här chatten. Förvaltaren har en egen mall och tas när det skaver (se "Avsluta").
- **Ändra inget i projekten.** Du skapar det nya stället och ger raden till projektinstruktionerna. Användaren lägger in den själv.
- **Inget raderas.** Det som inte gäller längre markeras som upphävt, med datum. Skriv det överst i second brain.
- **Svara på användarens språk.**

## Spår A: plugget, den lätta versionen

### Steg A1: Var det ska ligga (under en minut)

Ett second brain ska ligga där alla kursprojekt når det.

- *Kursmapparna ligger i en gemensam mapp på datorn*, till exempel `Plugg/` med en undermapp per kurs: skapa `Plugg/second-brain/` utan att fråga. Ser du kursmapparna, lista dem i en mening.
- *Kursprojekten har ingen gemensam mapp*, till exempel för att materialet är uppladdat i projekten: be användaren skapa en mapp som heter Plugg (inte på skrivbordet eller i en mapp som OneDrive eller iCloud synkar) och koppla den i Claude-appen på datorn, och skapa `Plugg/second-brain/` där. Säg att kursprojekten sedan får den mappen kopplad. Föreslå också, i en mening, att kurserna en i taget kan göras om med kursprojektets prompt från guiden, så att materialet hamnar i samma mapp.
- *Användaren har inte Claude-appen på datorn*: skriv de två filerna nedan som nedladdningsbara filer och be hen lägga dem i varje kursprojekts filer. Säg rakt ut att det fungerar men att versionerna då kan glida isär, och att en mapp på datorn är bättre.

### Steg A2: Två filer (några minuter)

**`profil.md`: hur användaren lär sig och vill ha hjälp.** Ställ högst tre korta frågor, en i taget, till exempel:

1. Hur lär du dig bäst: förklaringar först, uppgifter först, frågor som testar dig eller något annat?
2. Hur vill du ha svaren: korta, steg för steg, med exempel?
3. Finns det något Claude aldrig ska göra i någon kurs, till exempel skriva inlämningar åt dig?

Har du redan sett svaren i kursprojektens instruktioner eller chattar, föreslå dem i stället för att fråga. Skriv det korta, med en rad överst om att filen ändras när något skaver och bara när användaren ber om det.

**`terminen.md`: alla kurser, moment och datum.** Läs varje kursmapps `CLAUDE.md` och kursplan och skriv en tabell i datumordning: kurs, examinerande moment, datum, mappens namn. Hitta inte på datum. Saknas ett, skriv "saknas". Visa tabellen och fortsätt utan att vänta på svar.

Skriv också en kort `CLAUDE.md` i `second-brain/` som säger vad filerna innehåller och vem som skriver: kursprojekten läser båda filerna, och ändrar dem bara när användaren ber om det. Upptäcker ett kursprojekt att något är fel, till exempel ett datum, föreslår det ändringen i chatten.

### Steg A3: Raden i kursprojekten (en minut)

Ge användaren en rad i ett kodblock att lägga till i varje kursprojekts instruktioner, till exempel:

```text
Läs Plugg/second-brain/profil.md och terminen.md i början av varje chatt. Profilen styr hur du förklarar. Ändra dem bara när jag ber om det.
```

Säg att samma rad läggs i alla kursprojekt, och att den ska in där projektets instruktioner ligger i hens app. Gå sedan till "Avsluta".

## Spår B: allmänt

### Steg B1: Vad projekten delar (några minuter)

Ta reda på vilka projekt användaren har och vad som upprepas i dem. Du ser bara det projekt du sitter i och de mappar du når, så fråga efter resten: "Vilka andra projekt har du, och vad skriver du eller förklarar du i flera av dem?" Läs det du kan själv först.

Sortera det som upprepas efter de här sorterna, och välj bara de som faktiskt delas i dag:

| Sort | Vad det är | Typiskt när |
|---|---|---|
| Profil | vem användaren är, mål, hur hen lär sig och vill ha hjälp | nästan alltid, börja här |
| Regler | hur Claude ska arbeta i alla projekt, till exempel ton eller vad som aldrig görs | samma regel står i flera projekt |
| Uppgifter | att göra från flera områden | användaren vill se allt på ett ställe |
| Läge | en lägesrapport per område: vad som pågår och vad som är nästa steg | ett projekt behöver veta vad som händer i ett annat |
| Anteckningar och idéer | det användaren har lärt sig och idéer som inte hör till ett projekt ännu | idéer hamnar i fel projekt eller försvinner |

Föreslå profil plus det eller de två som skaver mest. Resten kan läggas till när det behövs. Visa förslaget i en mening och fortsätt när användaren har svarat.

### Steg B2: Var det ska ligga (under en minut)

Ställ en fråga: ska det gå att nå från mobilen, eller av en schemalagd uppgift senare?

- *Nej, bara datorn:* en mapp `second-brain/` med en Markdown-fil per sort, i en gemensam mapp som alla projektens mappar ligger under, på samma sätt som i spår A. Projekten i appen får mappen kopplad.
- *Ja:* ett kalkylark i Google Drive eller OneDrive, med en flik per sort och en flik "Läs först" överst. Ett ark är bättre än ett dokument, eftersom Claude kan läsa och skriva rad för rad. Kontrollera att kopplingen till Drive eller OneDrive finns, och be användaren lägga till den om den saknas.

Säg varför i en mening: en schemalagd uppgift i molnet når inte filer på datorn. Mer i kapitel 06: https://solsidan21.github.io/AI_workflow_guide_svenska/06-var-saker-ligger/#platstabellen

### Steg B3: Innehållet (några minuter)

- **Profil:** samma tre frågor som i spår A, men om allt användaren gör, inte bara plugget. Föreslå svar från det du redan har sett.
- **Övriga sorter du valde:** fyll dem med det som redan står i projektens instruktioner och som användaren har bekräftat. Hitta inte på. Saknas något, låt raden vara tom eller skriv "saknas".
- **Läs först** (en fil `CLAUDE.md` eller en flik): vad som finns var, att projekten läser allt och skriver bara när användaren ber om det, och att inget raderas utan markeras som upphävt.

I ett ark: ge varje flik en kolumn för datum och en för status (gäller, upphävd), så att gammalt kan markeras i stället för att raderas.

### Steg B4: Raden i projekten (en minut)

Ge användaren en rad i ett kodblock att lägga till i varje projekts instruktioner, ifylld med rätt plats, till exempel:

```text
Läs mitt second brain (Läs först, sedan det du behöver) i början av varje chatt. Profilen styr hur du hjälper mig. Ändra det bara när jag ber om det, och föreslå en ändring i chatten om något är fel.
```

Säg att samma rad läggs i alla projekt, och att den ska in där projektets instruktioner ligger i hens app.

## Avsluta

Säg i två meningar vad som finns nu och vad det ger: varje projekt vet vem användaren är och hur hen vill ha hjälp, och en ändring görs på ett ställe. Ge en prompt i ett kodblock som hen kan prova i en ny chatt i valfritt projekt, till exempel "Läs terminen.md och föreslå hur jag fördelar veckan mellan kurserna." (spår A) eller "Läs mitt second brain och säg vad du nu vet om mig som du inte visste förut." (spår B).

Säg sedan, kort, vad som kan komma när det skaver: när flera projekt vill ändra i second brain och samma sak börjar stå på flera ställen behövs en förvaltare, ett eget projekt som äger second brain, fastställer förslag från projekten och kan skriva ett morgonbrev. Hänvisa till https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/#hur-du-vet-att-det-ar-dags och säg att prompten för förvaltaren finns i guidens diagram över det personliga systemet. Den pekar på mallen https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/mallar/forvaltare.md. Mer behövs inte.
