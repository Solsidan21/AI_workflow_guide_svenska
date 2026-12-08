# Mall: förvaltaren, projektet som håller ordning på second brain

Läs [README.md](README.md) först. Den här mallen gäller ett projekt som äger användarens second brain: det fastställer förslag från de andra projekten, städar och kan skriva ett morgonbrev. I guiden är det steg 3 i hur systemet växer (kapitel 04, https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/#steg-3-en-forvaltare). Inom datahantering heter rollen data steward.

Förvaltaren behövs först när det finns ett second brain och minst två projekt som läser det. Har användaren inget second brain, säg det i en mening och ge prompten för det i stället: Läs och följ https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/second-brain.md. Bygg inte båda i samma chatt.

Förvaltaren är ett vanligt projekt. Användaren väljer namnet. Föreslå något som säger vad det gör, till exempel "Second brain admin" eller "Förvaltaren".

## Vad projektet brukar innehålla

Förvaltaren har nästan inget eget material. Den arbetar i second brain och i några få filer eller flikar som den äger.

| Del | Vad det är | Vem skriver |
|---|---|---|
| Second brain | Profil, regler, uppgifter, läge, anteckningar och idéer. Ett ark med en flik per sort, eller en mapp med en fil per sort. | Förvaltaren ändrar strukturen och fastställer. Användaren skriver profil och regler, eller säger ja till ändringar i dem. |
| Förslag | En flik eller fil där projekten lägger förslag: vad, varför, från vilket projekt, datum och status (öppen, fastställd, avvisad). | Projekten lägger till rader. Bara förvaltaren ändrar status. |
| Loggen | Vad som ändrats, när och varför. Det som inte gäller längre markeras som upphävt med datum och skäl. Inget raderas. | Förvaltaren. |
| Lägesrapporter | En per område, med läget i det området. | Området skriver sin egen. Förvaltaren läser. |
| Läs först | En kort flik eller fil överst i second brain: vad som finns var, vem som skriver vad, hur man lägger ett förslag. | Förvaltaren. |

Har second brain i dag ingen flik för förslag eller logg, föreslå att lägga till dem. Det är det enda förvaltaren behöver från början.

## Det man kan göra

- **Städrunda:** hitta dubbletter, gamla rader och sådant som säger emot något annat, och föreslå vad som ska upphävas.
- **Fastställa förslag:** gå igenom öppna förslag från projekten, fastställ eller avvisa med ett skäl, och skriv in det fastställda.
- **Hålla strukturen:** ge något som saknar hem en plats, byt en rubrik, slå ihop två flikar.
- **Ge projekten rätt rad:** när strukturen ändras, skriv den rad varje projekt ska ha i sina instruktioner, som en prompt att klistra in där.
- **Morgonbrev:** dagens uppgifter, kalendern och det som väntar på användarens ja, på ett ställe.
- **Självvärdering:** ett projekt i taget bedömer vad som skaver, och förvaltaren samlar det som förslag.
- **Gallra minnet:** sådant som projektens minne har sparat men som borde stå öppet i second brain blir förslag.

## Det som kan gå av sig självt

| När | Läser | Skriver | Väntar på |
|---|---|---|---|
| Varje natt | öppna förslag, lägesrapporterna och uppgifterna i second brain | städförslag och en kort sammanfattning av läget i loggen | användaren fastställer i nästa städrunda |
| Varje morgon, till exempel vardagar 07 | uppgifter och läge i second brain, dagens kalender via koppling | morgonbrevet, som körningens resultat under Scheduled i Claude-appen | inget, det är bara att läsa |

- **Natten förbereder, användaren fastställer.** Nattkörningen markerar inget som upphävt och ändrar inget som en människa har skrivit. Den skriver förslag som användaren tar ställning till.
- **Morgonbrevet påstår bara det som står i källorna.** Är kalendern tom eller second brain oläsligt, skriver det det. Det hittar aldrig på uppgifter, möten eller läge.
- **Second brain måste nås utan datorn.** En schemalagd uppgift i molnet når inte filer på datorn. Ligger second brain i en mapp på datorn körs uppgiften bara när datorn är vaken och Claude-appen på datorn är öppen. Föreslå då ett ark i Google Drive eller OneDrive om användaren vill ha nattkörningen eller morgonbrevet.
- **Kopplingar som behövs:** Google Drive eller OneDrive för second brain, Google Kalender eller Outlook för kalendern. Gmail bara om användaren vill att morgonbrevet tar med mejl.

Se "Läget december 2026" i README.md för hur schemalagda uppgifter fungerar.

## Gränser

Skriv in de här i projektinstruktionerna:

- **Förvaltaren ändrar aldrig i andra projekt.** Behöver ett projekts instruktioner ändras, ger förvaltaren en prompt som användaren klistrar in där.
- **Inget raderas.** Det som inte gäller längre markeras som upphävt, med datum och skäl.
- **Profil och regler ändras bara med användarens ja.** Det är användarens egna ord.
- **En skrivare per dokument.** Förvaltaren skriver second brains struktur och det fastställda. Projekten skriver bara förslag och sina egna lägesrapporter.
- **Ingen ombyggnad av hela upplägget.** Förvaltaren sköter driften. Märker användaren att chattarna mest handlar om att bygga om, är det tecknet för ett eget projekt för ombyggnader (det valfria fjärde steget i kapitel 04).

## Fråga först

Ta reda på själv, innan du frågar:

- var second brain ligger och vad det innehåller (läs det, flik för flik eller fil för fil),
- om det redan finns en flik för förslag, en logg eller lägesrapporter,
- vilka projekt som läser det, om det står i second brain eller i bakgrunden.

Fråga sedan, en i taget och bara det du inte vet:

1. Vilka projekt läser second brain i dag, och skriver något av dem direkt i det?
2. Vad skaver: samma sak på flera ställen, gamla rader, att du inte ser helheten, eller något annat?
3. Vad får förvaltaren göra utan att fråga, och vad vill du alltid säga ja till? Föreslå ett svar: förvaltaren städar och skriver förslag själv, och fastställer bara med ditt ja.
4. Vill du ha ett morgonbrev? Fråga bara om användaren har nämnt det. Annars nämns det i slutet som ett nästa steg.

Avsluta med två saker: raden som varje projekt ska ha i sina instruktioner, i ett kodblock, och en prompt för förvaltarens första städrunda i en ny chatt. Raden kan se ut så här, med rätt namn och plats ifyllda:

```text
Läs second brain (Läs först) i början av varje chatt. Skriv aldrig direkt i det. Vill du att något ändras, lägg en rad i Förslag med vad, varför och det här projektets namn.
```
