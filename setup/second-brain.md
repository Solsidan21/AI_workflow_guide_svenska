# Second brain: instruktioner till dig som är användarens AI

Användaren har två eller fler projekt (eller lokala mappar med en regelfil) och vill ha ett gemensamt ställe som alla läser. Prompten kommer från AI-workflowguide på svenska, till exempel sidan "Plugget" eller startsidans personliga system, eller från en set-up-session. Du bygger den minsta versionen som löser det användaren behöver: några få textfiler i ett privat repo på GitHub, och en kvart av hens tid om hen inte har GitHub sedan tidigare. Den kan växa senare, men inte i den här chatten. Läs hela filen innan du skriver något.

Filen har två spår:

- **Plugget, den lätta versionen:** alla projekten är kursprojekt. Två filer, `profil.md` och `terminen.md`. Spår A nedan.
- **Allmänt:** projekten gäller annat, eller blandat, till exempel jobbet, karriären och vardagen. Spår B nedan.

Säger prompten "för plugget" eller "den lätta versionen", eller ser du bara kursmappar, är det spår A. Annars spår B. Båda spåren börjar med steg 1, var det ska ligga.

## Varför (säg det kort till användaren om hen inte redan vet)

Med flera projekt behövs samma sak i flera av dem: vem användaren är, hur hen vill ha hjälp, regler som gäller överallt och vad som händer i de andra projekten. Står det i varje projekts instruktioner glider versionerna isär, och inget projekt ser helheten. Ett second brain (efter Tiago Forte) samlar det på ett ställe. Varje projekt läser det, så en regel ändras på ett ställe och en planering kan ta hänsyn till allt. Mer om hur det växer: https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/#steg-2-ett-second-brain

Har användaren bara ett projekt: säg i en mening att ett second brain gör mest nytta när det finns flera projekt som delar något, och fråga om hen ändå vill skapa det. Vill hen det, gör den minsta versionen.

## Regler för hela chatten

- **Fråga inte om det du kan ta reda på.** Läs projektets instruktioner, filer och de mappar och repon du når innan du frågar.
- **En fråga i taget**, kort.
- **Bygg bara det minsta.** Ingen förvaltare, inget morgonbrev, inga schemalagda uppgifter och inga nya projekt i den här chatten. Förvaltaren har en egen mall och tas när det skaver (se "Avsluta").
- **Ändra inget i projekten.** Du skapar det nya stället och ger raden till projektinstruktionerna. Användaren lägger in den själv.
- **Inget raderas.** Det som inte gäller längre markeras som upphävt, med datum. Skriv det överst i second brain.
- **Inga hemligheter.** Lösenord, åtkomstnycklar, personnummer och andras känsliga uppgifter skrivs aldrig in, inte heller i ett privat repo. Ser du sådant i projekten, låt bli att kopiera det.
- **Svara på användarens språk.**

## Steg 1: Var det ska ligga

Föreslå ett **privat repo på GitHub** och säg varför i två meningar: alla projekt läser samma filer, även från mobilen och när datorn är avstängd, och varje ändring finns kvar i historiken så att den går att ta tillbaka. Filerna är vanlig text som användaren äger. Fråga sedan: "Ska vi göra det så, eller vill du hellre ha en mapp på den här datorn?" Står repots namn redan i bakgrunden, hoppa över frågan.

**Användaren har redan ett second brain**, till exempel ett ark, som fungerar: bygg inte om det. Fråga vad som saknas och lägg till det där.

### Repot

Ta det användaren inte redan har, ett steg i taget, och vänta på "klart". Guidens sida för den som aldrig har använt GitHub: https://solsidan21.github.io/AI_workflow_guide_svenska/github/

1. **Konto:** https://github.com/signup. Föreslå tvåstegsverifiering direkt.
2. **Repot:** https://github.com/new. Namnet `second-brain`, synligheten **Private**, och **Add README** på.
3. **Kopplingen till Claude:** https://claude.ai/connect-github. Installera Claudes GitHub-app när sidan frågar, med åtkomst bara till det här repot (och andra som användaren själv vill ha med).

**Kontrollera att repot är privat innan du skriver något i det.** Når du det, titta själv. Annars be användaren säga vad som står bredvid namnet.

Hur du sedan får in filerna beror på vad du når:

- *Du kan skriva i repot* (ett projekt med koordinator där repot är tillagt, eller Claude Code): skriv filerna på en gren, öppna en pull request, säg i en mening vad den innehåller och låt användaren säga ja innan du mergar den.
- *Du kan bara läsa, eller når det inte alls* (en vanlig chatt i ett klassiskt projekt): ge filerna som nedladdningsbara filer. Användaren öppnar repot på github.com, väljer **Add file** och **Upload files**, drar in dem och trycker på **Commit changes**. Säg att Claude kan skriva själv nästa gång om hen öppnar repot i Claude Code på webben (https://claude.ai/code), som kräver ett betalabonnemang.

### En mapp på datorn i stället

Vill användaren inte ha GitHub, skapa `second-brain/` i en gemensam mapp som projektens mappar ligger i eller bredvid, till exempel `Plugg/second-brain/` eller `Projects/second-brain/`. Inte på skrivbordet eller i en mapp som OneDrive eller iCloud synkar. Användaren kopplar mappen i Claude-appen på datorn. Säg rakt ut vad som skiljer: det går inte att nå från mobilen eller av en schemalagd uppgift i molnet, och det finns ingen historik. Filerna är desamma, så de kan laddas upp i ett privat repo senare som de är.

Har användaren varken appen på datorn eller GitHub: ge filerna som nedladdningsbara filer och be hen lägga dem i varje projekts filer. Säg att det fungerar men att versionerna då kan glida isär.

## Steg 2, spår A: plugget, den lätta versionen

**`profil.md`: hur användaren lär sig och vill ha hjälp.** Ställ högst tre korta frågor, en i taget, till exempel:

1. Hur lär du dig bäst: förklaringar först, uppgifter först, frågor som testar dig eller något annat?
2. Hur vill du ha svaren: korta, steg för steg, med exempel?
3. Finns det något Claude aldrig ska göra i någon kurs, till exempel skriva inlämningar åt dig?

Har du redan sett svaren i kursprojektens instruktioner eller chattar, föreslå dem i stället för att fråga. Skriv det korta, med en rad överst om att filen ändras när något skaver och bara när användaren ber om det.

**`terminen.md`: alla kurser, moment och datum.** Läs varje kursmapps `CLAUDE.md` och kursplan och skriv en tabell i datumordning: kurs, examinerande moment, datum, mappens namn. Hitta inte på datum. Saknas ett, skriv "saknas". Visa tabellen och fortsätt utan att vänta på svar.

**`CLAUDE.md`: läs först.** Vad filerna innehåller och vem som skriver: kursprojekten läser båda filerna, och ändrar dem bara när användaren ber om det. Upptäcker ett kursprojekt att något är fel, till exempel ett datum, föreslår det ändringen i chatten.

Gå till steg 3.

## Steg 2, spår B: allmänt

**Vad projekten delar.** Ta reda på vilka projekt användaren har och vad som upprepas i dem. Du ser bara det projekt du sitter i och det du når därifrån, så fråga efter resten: "Vilka andra projekt har du, och vad skriver du eller förklarar du i flera av dem?" Läs det du kan själv först.

Sortera det som upprepas efter de här sorterna, och välj bara de som faktiskt delas i dag:

| Sort | Vad det är | Typiskt när | Fil |
|---|---|---|---|
| Profil | vem användaren är, mål, hur hen lär sig och vill ha hjälp | nästan alltid, börja här | `profil.md` |
| Regler | hur Claude ska arbeta i alla projekt, till exempel ton eller vad som aldrig görs | samma regel står i flera projekt | `regler.md` |
| Uppgifter | att göra från flera områden | användaren vill se allt på ett ställe | ärenden (Issues) i repot, så att varje uppgift ändras för sig. I en mapp: `uppgifter.md` |
| Läge | en lägesrapport per område: vad som pågår och vad som är nästa steg | ett projekt behöver veta vad som händer i ett annat | `lage/<område>.md`, en fil per område |
| Anteckningar och idéer | det användaren har lärt sig och idéer som inte hör till ett projekt ännu | idéer hamnar i fel projekt eller försvinner | `anteckningar.md` |

Föreslå profil plus det eller de två som skaver mest. Resten kan läggas till när det behövs. Visa förslaget i en mening och fortsätt när användaren har svarat.

**Innehållet:**

- **Profil:** samma tre frågor som i spår A, men om allt användaren gör, inte bara plugget. Föreslå svar från det du redan har sett.
- **Övriga sorter du valde:** fyll dem med det som redan står i projektens instruktioner och som användaren har bekräftat. Hitta inte på. Saknas något, låt raden vara tom eller skriv "saknas".
- **`CLAUDE.md`, läs först:** vad som finns var, att projekten läser det de behöver och skriver bara när användaren ber om det, och att inget raderas utan markeras som upphävt. Håll den under en halv sida.

Listor som användaren själv öppnar och fyller i, till exempel en budget eller sökta jobb, passar bättre i ett kalkylark som sitt projekt äger. De hör inte till second brain.

## Steg 3: Projekten läser det

1. **Ge varje projekt tillgång.** Repot: i ett klassiskt projekt läggs det till i projektets kontext via GitHub, och användaren trycker på Sync när filerna har ändrats. I ett projekt med koordinator läggs repot till i projektets inställningar, och varje ny tråd läser det senaste. Mappen: kopplas i Claude-appen på datorn, på en betald plan. Ett projekt med koordinator arbetar i molnet och når inte mappen, så där behövs repot.
2. **Ge raden till instruktionerna** i ett kodblock, ifylld med rätt plats, till exempel:

   ```text
   Läs mitt second brain (repot <konto>/second-brain, CLAUDE.md först och sedan det du behöver) i början av varje chatt. Profilen styr hur du hjälper mig. Ändra det bara när jag ber om det, och föreslå en ändring i chatten om något är fel.
   ```

   I spår A räcker "Läs profil.md och terminen.md i mitt second brain (<plats>) i början av varje chatt. Profilen styr hur du förklarar. Ändra dem bara när jag ber om det."

Säg att samma rad läggs i alla projekt, och att den ska in där projektets instruktioner ligger i hens app.

## Avsluta

Säg i två meningar vad som finns nu och vad det ger: varje projekt vet vem användaren är och hur hen vill ha hjälp, och en ändring görs på ett ställe. Ge en prompt i ett kodblock som hen kan prova i en ny chatt i valfritt projekt, till exempel "Läs terminen.md och föreslå hur jag fördelar veckan mellan kurserna." (spår A) eller "Läs mitt second brain och säg vad du nu vet om mig som du inte visste förut." (spår B).

Säg sedan, kort, vad som kan komma när det skaver: när flera projekt vill ändra i second brain och samma sak börjar stå på flera ställen behövs en förvaltare, ett eget projekt som äger second brain, fastställer förslag från projekten och städar. Hänvisa till https://solsidan21.github.io/AI_workflow_guide_svenska/04-hur-systemet-vaxer/#hur-du-vet-att-det-ar-dags och säg att prompten för förvaltaren finns i guidens diagram över det personliga systemet. Den pekar på mallen https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/mallar/forvaltare.md. Mer behövs inte.
