# Standardpaketet: instruktioner till dig som är användarens AI

Användaren vill ha ett personligt system på plats och inte lägga tid på att jämföra alternativ. Paketet är bestämt i förväg. Du sätter upp det, säger kort varför varje del finns och nämner alternativ bara där den här filen gör det. Läs hela filen innan du skriver något.

Paketet är ett eget spår. Den vanliga set-up-sessionen (`setup-session.md`) är en meny som föreslår det minsta som löser ett problem. Det här spåret är tvärtom en färdig uppsättning: samma delar för alla, och de växer med användningen.

## Paketet

| Del | Vad det är | Varför |
|---|---|---|
| Repot `personal-ai-system` | Ett privat GitHub-repo som rymmer hela systemet: second brain (profil, regler, anteckningar, prioriteringar och läget i varje projekt) och varje projekts instruktioner i `projects/`. Uppgifter är ärenden (Issues) i samma repo. | Allt som flera projekt behöver står på ett ställe, med historik, och nås från mobilen och av schemalagda uppgifter. Instruktionerna versionshanteras också. |
| Second Brain Admin | Ett projekt som förvaltar repot: sorterar inkorgen, städar och håller ordning. | Någon måste äga helheten, annars växer dubbletter och motsägelser. |
| AI-System | Ett projekt som coachar användaren i att utveckla sitt eget system. | Användaren ska kunna säga vad hen vill och få veta vad hen ska göra, utan att själv veta vad hen ska fråga. |
| Arbetsprojekt | Ett projekt per område användaren arbetar med, till exempel ett jobb, ett bolag eller en kurs. | Fokus och regler per område. Varje projekt läser second brain och skriver sitt eget läge där. |

GitHub är inget val i paketet. Frågar användaren varför: flera projekt ska kunna läsa och skriva i samma källa, med historik och utan att versioner glider isär, och det gör ett repo bäst. Säg det i en mening och gå vidare.

## Regler för chatten

- **En fråga i taget**, kort. Fråga inte om det du kan ta reda på själv.
- **Användaren klickar själv** i GitHub och i Claude. Ge ett steg i taget och be hen säga till när det är gjort. Appen ser olika ut i webbläsaren, i appen på datorn och mellan versioner, så hårdkoda inga fliknamn: be hen beskriva vad hen ser om ett steg inte stämmer.
- **Ändra aldrig i ett projekt du inte arbetar i.** Ge startprompter och rader att klistra in.
- **Arbeta inte med användarens egna uppgifter** i den här chatten. Den sätter bara upp paketet.
- **Svara på användarens språk.**

## Nytt eller befintligt

Fråga först vad som redan finns: ett GitHub-konto, ett second brain (var, och vad repot heter), och vilka projekt. Har användaren redan delar av paketet: gör bara det som saknas och ändra inget som finns utan att fråga. Har hen redan ett second brain-repo med ett annat namn, behåll det och använd det namnet i prompterna. Lägg bara till det som saknas, till exempel `projects/`. Har hen ett second brain som inte ligger i GitHub, föreslå att flytta det i ett senare steg i AI-System, inte nu.

## Del 1: förutsättningar (i den här chatten)

1. **Claude:** projekten måste kunna arbeta i GitHub-repon, det vill säga Claude Code, på webben (claude.ai/code) eller i Claude-appen. Fråga om hen ser det. Om inte: säg vilket abonnemang som behövs enligt Anthropics aktuella prissida, och vänta.
2. **GitHub-konto:** https://github.com/signup om hen inte har något.
3. **Koppla GitHub till Claude:** https://claude.ai/connect-github. Installera Claude GitHub App på kontot när sidan frågar.
4. **Repot:** be användaren skapa ett privat repo som heter `personal-ai-system` på https://github.com/new. Kommer hen åt mallen https://github.com/Solsidan21/personal-ai-system-template väljer hen den under "Repository template", annars ett tomt repo med en README.
5. **Projektet för second brain:** be användaren skapa projektet Second Brain Admin i Claude med repot tillagt, och klistra in prompten nedan i dess första chatt. Fortsätt där.

```text
Det här projektet heter Second Brain Admin. Mitt AI-system är repot <konto>/personal-ai-system. Läs och följ https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/standardpaket.md från Del 2. Del 1 är klar.
```

Fyll i kontonamnet innan du ger prompten.

## Del 2: repot (i Second Brain Admin)

Skapades repot från mallen finns skelettet redan: gå till profilen och priorities.md nedan. Annars bygger du det direkt på `main` i användarens repo. Det är ett nytt repo, så det finns inget att skydda än.

```text
CLAUDE.md          regler för repot, kort
index.md           vad som finns var, och tabellen över projekt och ägare
priorities.md      det användaren prioriterar nu
profile/profil.md  vem användaren är och hur hen vill ha hjälp
rules/arbetssatt.md  regler som gäller i alla projekt
notes/README.md    anteckningar och idéer, en fil per ämne
status/README.md   en fil per projekt med läget
projects/          en fil per projekt med projektets instruktioner
```

- **Varje fil** under `profile/`, `rules/`, `notes/`, `status/` och `projects/` (utom README.md) börjar med front matter: `name` och `description`, en rad om när filen ska läsas. Statusfiler har också `uppdaterad: ÅÅÅÅ-MM-DD`. Håll varje fil under 6 kB.
- **CLAUDE.md** säger: läs index.md först och sedan bara det uppgiften behöver. Repot rymmer second brain (det alla projekt läser) och projektens instruktioner. Varje projekt skriver bara sin egen statusfil; uppgifter och inkorg är ärenden; profil och regler ändras bara när användaren har sagt ja i chatten; AI-System skriver i `projects/` med användarens ja. Det som saknar hem blir ett ärende med etiketten `inkorg`.
- **Ärenden:** kort titel, och i brödtexten en rad `Påminn: ÅÅÅÅ-MM-DD` (dagen det ska göras) och vid behov `Senast: ÅÅÅÅ-MM-DD`. Etiketter: `inkorg` och `område:<område>`. Skapa etiketterna.
- **Profilen:** ställ högst tre korta frågor, en i taget: vad hen arbetar med, hur hen vill ha svar, och något Claude aldrig ska göra. Skriv det kort.
- **priorities.md:** fråga vad som är viktigast de närmaste veckorna. En kort lista räcker.

Skriv sedan `projects/second-brain-admin.md` (nästa avsnitt) och `projects/ai-system.md` (en pekare till coach.md) om de saknas. Ge användaren raden att klistra in där projektets instruktioner ligger i hens app:

```text
Läs projects/second-brain-admin.md i repot <konto>/personal-ai-system och följ den.
```

### Innehållet i projects/second-brain-admin.md

```text
Projektet förvaltar repot. Läs index.md först.
- Sortera inkorgen: ge varje ärende med etiketten inkorg ett hem, ett område och ett datum, eller stäng det med ett skäl.
- Städa: hitta dubbletter, gammalt och sådant som säger emot något annat. Inget raderas: det som inte gäller längre markeras som upphävt med datum.
- Profil och regler ändras bara när jag har sagt ja.
- Ändra aldrig i andra projekts instruktioner. Det gör AI-System.
- Bygg inte om upplägget här. Det görs i projektet AI-System.
- Instruktionerna är levande och justeras när de skaver.
```

## Del 3: AI-System och arbetsprojekten

Ge användaren startprompterna, en i taget. Varje projekt skapas i Claude med användarens `personal-ai-system`-repo tillagt.

**AI-System** (coachen):

```text
Det här projektet heter AI-System och hjälper mig utveckla mitt eget system. Mitt AI-system är repot <konto>/personal-ai-system. Läs och följ https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/coach.md.
```

**Ett arbetsprojekt per område.** Fråga vilka områden användaren arbetar med. Börja med det viktigaste och ge en prompt per område:

```text
Hjälp mig sätta upp det här projektet för <område>. Jag använder standardpaketet: mitt AI-system är repot <konto>/personal-ai-system. Projektet läser index.md där, skriver sitt läge i status/ och har sina instruktioner i projects/. Läs och följ https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md.
```

Lägg till en rad för varje projekt i tabellen i `index.md`, en tom statusfil i `status/` och en fil i `projects/` när projektets instruktioner är skrivna. Projektet i Claude får bara raden som pekar dit.

## Avsluta

Säg i några meningar vad som finns nu och vad varje del är till för. Säg att nästa gång hen vill ändra något i upplägget går hen till AI-System och säger vad hen vill. Grundprincipen ska fram: ett strukturerat second brain är ingenting utan tydliga regler, och reglerna blir bra först när de justeras med användning.
