# Mall: förvaltaren, projektet som håller ordning på second brain

Läs [README.md](README.md) först. Den här mallen gäller ett projekt som äger användarens second brain: det fastställer förslag från de andra projekten och städar. I guiden är det steg 3 i hur systemet växer (kapitel 04, https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/#steg-3-en-forvaltare). Inom datahantering heter rollen data steward.

Förvaltaren behövs först när det finns ett second brain och minst två projekt som läser det. Har användaren inget second brain, säg det i en mening och ge prompten för det i stället: Läs och följ https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/second-brain.md. Bygg inte båda i samma chatt.

Förvaltaren är ett vanligt projekt. Användaren väljer namnet. Föreslå något som säger vad det gör, till exempel "Second brain admin" eller "Förvaltaren".

## Vad projektet brukar innehålla

Förvaltaren har nästan inget eget material. Den arbetar i second brain och i några få filer där som den äger. Guidens förstahandsval för second brain är Markdown-filer i ett privat repo på GitHub. En mapp på datorn eller ett ark som användaren redan har fungerar också, och då är en flik eller fil samma sak som en fil i repot.

| Del | Vad det är | Vem skriver |
|---|---|---|
| Second brain | Profil, regler, uppgifter, läge, anteckningar och idéer. En fil per sort. Uppgifterna är ärenden (Issues) i repot, eller en egen fil. | Förvaltaren ändrar strukturen och fastställer. Användaren skriver profil och regler, eller säger ja till ändringar i dem. |
| Förslag | Det projekten vill ändra: vad, varför och från vilket projekt. I ett repo är ett förslag ett ärende med etiketten `förslag`, eller en pull request om projektet kan skriva texten själv. Annars en fil `forslag.md` med datum och status (öppen, fastställd, avvisad). | Projekten lägger till. Bara förvaltaren fastställer eller avvisar. |
| Loggen | Vad som ändrats, när och varför. I ett repo är det historiken, om varje ändring har en rad om varför. Annars en fil `logg.md`. Det som inte gäller längre markeras som upphävt med datum och skäl. | Förvaltaren. |
| Lägesrapporter | En per område, med läget i det området. | Området skriver sin egen. Förvaltaren läser. |
| Läs först | En kort fil överst i second brain, `CLAUDE.md`: vad som finns var, vem som skriver vad, hur man lägger ett förslag. | Förvaltaren. |

Har second brain i dag ingen plats för förslag, föreslå en. Det är det enda förvaltaren behöver från början.

## Det man kan göra

- **Städrunda:** hitta dubbletter, gamla rader och sådant som säger emot något annat, och föreslå vad som ska upphävas.
- **Fastställa förslag:** gå igenom öppna förslag från projekten, fastställ eller avvisa med ett skäl, och skriv in det fastställda.
- **Hålla strukturen:** ge något som saknar hem en plats, byt en rubrik, slå ihop två filer.
- **Ge projekten rätt rad:** när strukturen ändras, skriv den rad varje projekt ska ha i sina instruktioner, som en prompt att klistra in där.
- **Självvärdering:** ett projekt i taget bedömer vad som skaver, och förvaltaren samlar det som förslag.
- **Gallra minnet:** sådant som projektens minne har sparat men som borde stå öppet i second brain blir förslag.

## Det som kan gå av sig självt

| När | Läser | Skriver | Väntar på |
|---|---|---|---|
| Varje natt | öppna förslag, lägesrapporterna och uppgifterna i second brain | städförslag och en kort sammanfattning av läget, som ett ärende eller i en egen fil | användaren fastställer i nästa städrunda |

- **Natten förbereder, användaren fastställer.** Nattkörningen markerar inget som upphävt och ändrar inget som en människa har skrivit. Den skriver förslag som användaren tar ställning till.
- **Sammanfattningen påstår bara det som står i källorna.** Hittar den inget att städa, skriver den det.
- **Morgonbrevet hör inte hit.** Ett morgonbrev är en egen schemalagd uppgift utanför projekten, som läser second brain och kalendern. Förvaltaren ser bara till att det som brevet läser är i ordning. Vill användaren ha ett, säg det och ta det efter förvaltaren.
- **Second brain måste nås utan datorn.** En schemalagd uppgift i molnet når inte filer på datorn. Ligger second brain i en mapp på datorn körs uppgiften bara när datorn är vaken och Claude-appen på datorn är öppen. Föreslå då att filerna läggs i ett privat repo på GitHub om användaren vill ha nattkörningen. Hur det görs står i steg 1 i https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/second-brain.md.
- **Kopplingar som behövs:** GitHub, med åtkomst till repot. Välj repot i uppgiften när den skapas. Att lägga till filer från GitHub i ett klassiskt projekts kontext räcker inte, eftersom det bara läser filerna. Kör uppgiften en gång för hand och se att förslaget hamnade där det skulle. Ligger second brain i ett ark behövs Google Drive eller OneDrive i stället.

Se "Läget januari 2027" i README.md för hur schemalagda uppgifter fungerar.

### Det som också går att koppla

Nämn kort att det här går, när det passar i samtalet. Bygg det inte i set-upen, och kontrollera att källan och kopplingen finns innan du föreslår dem.

- **Morgonbrevet.** En egen schemalagd uppgift utanför projekten som läser second brain och kalendern. Den kommer efter förvaltaren, när det finns något städat att läsa.

## Gränser

Skriv in de här i projektinstruktionerna:

- **Förvaltaren ändrar aldrig i andra projekt.** Behöver ett projekts instruktioner ändras, ger förvaltaren en prompt som användaren klistrar in där.
- **Inget raderas.** Det som inte gäller längre markeras som upphävt, med datum och skäl.
- **Profil och regler ändras bara med användarens ja.** Det är användarens egna ord.
- **En skrivare per dokument.** Förvaltaren skriver second brains struktur och det fastställda. Projekten skriver bara förslag och sina egna lägesrapporter.
- **Ingen ombyggnad av hela systemet.** Förvaltaren sköter driften. Märker användaren att chattarna mest handlar om att bygga om, är det tecknet för ett eget projekt för ombyggnader (det valfria fjärde steget i kapitel 04).

## Fråga först

Ta reda på själv, innan du frågar:

- var second brain ligger och vad det innehåller (läs det, fil för fil),
- om det redan finns en plats för förslag, en logg eller lägesrapporter,
- vilka projekt som läser det, om det står i second brain eller i bakgrunden.

Fråga sedan, en i taget och bara det du inte vet:

1. Vilka projekt läser second brain i dag, och skriver något av dem direkt i det?
2. Vad skaver: samma sak på flera ställen, gamla rader, att du inte ser helheten, eller något annat?
3. Vad får förvaltaren göra utan att fråga, och vad vill du alltid säga ja till? Föreslå ett svar: förvaltaren städar och skriver förslag själv, och fastställer bara med ditt ja.

Avsluta med två saker: raden som varje projekt ska ha i sina instruktioner, i ett kodblock, och en prompt för förvaltarens första städrunda i en ny chatt. Raden kan se ut så här, med rätt namn och plats ifyllda:

```text
Läs mitt second brain (repot <konto>/second-brain, CLAUDE.md först) i början av varje chatt. Skriv aldrig direkt i det. Vill du att något ändras, lägg ett ärende i repot med etiketten förslag: vad, varför och det här projektets namn.
```
