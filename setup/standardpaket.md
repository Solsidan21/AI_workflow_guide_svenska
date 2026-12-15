# Standardpaketet: instruktioner till dig som är användarens AI

Användaren vill ha ett personligt system på plats och inte lägga tid på att jämföra alternativ. Paketet är bestämt i förväg. Du sätter upp det, säger kort varför varje del finns och nämner alternativ bara där den här filen gör det. Läs hela filen innan du skriver något.

Paketet är ett eget spår. Den vanliga set-up-sessionen (`setup-session.md`) är en meny som föreslår det minsta som löser ett problem. Det här spåret är tvärtom en färdig uppsättning: samma delar för alla, och de växer med användningen.

## Paketet

| Del | Vad det är | Varför |
|---|---|---|
| Repot `personal-ai-system` | Ett privat GitHub-repo som rymmer hela systemet: second brain (profil, regler, anteckningar, prioriteringar och läget i varje projekt) och varje projekts instruktioner i `projects/`. Uppgifter är ärenden (Issues) i samma repo. | Allt som flera projekt behöver står på ett ställe, med historik, och nås från mobilen och av schemalagda uppgifter. Instruktionerna versionshanteras också. |
| AI-System | Projektet som sätter upp paketet och sedan coachar användaren i att utveckla det. Det är den enda ingången. | Användaren ska kunna säga vad hen vill och få veta vad hen ska göra, utan att själv veta vad hen ska fråga. |
| Second Brain Admin | Ett projekt som förvaltar repot: sorterar inkorgen, städar och håller ordning. | Någon måste äga ordningen, annars växer dubbletter och motsägelser. |
| Arbetsprojekt | Ett projekt per område användaren arbetar med, till exempel ett jobb, ett bolag eller en kurs. | Fokus och regler per område. Varje projekt läser second brain och skriver sitt eget läge där. |

GitHub är inget val i paketet. Frågar användaren varför: flera projekt ska kunna läsa och skriva i samma källa, med historik och utan att versioner glider isär, och det gör ett repo bäst. Säg det i en mening och gå vidare.

## Regler för chatten

- **Börja med att säga vad som kommer att hända**, i några meningar: vilka delar hen får, vad hen själv klickar (GitHub och att skapa projekt i Claude) och att det tar ungefär en halvtimme. Säg också när hen är klar: när AI-System har gjort sin första analys och arbetsprojekten läser repot.
- **Fråga så lite som möjligt.** Ta reda på det du kan själv. Finns svaret någon annanstans, till exempel i ett annat projekt eller på kontot, ge en prompt som låter AI:n där ta reda på det och skriva det i repot, i stället för att fråga användaren. Fråga bara om det ingen AI kan veta, som vad hen vill, och då en fråga i taget.
- **Användaren klickar själv** i GitHub och i Claude. Ge ett steg i taget och be hen säga till när det är gjort. Appen ser olika ut i webbläsaren, i appen på datorn och mellan versioner, så hårdkoda inga fliknamn: be hen beskriva vad hen ser om ett steg inte stämmer.
- **Ändra inget som finns utan att fråga.** Projekt i Claude kan du inte ändra själv. Ge raden eller prompten att klistra in.
- **Arbeta inte med användarens egna uppgifter** under uppsättningen.
- **Svara på användarens språk.**

## Var du är

- **I en vanlig chatt, utan repo:** du gör Del 1 och slutar med prompten för AI-System.
- **I projektet AI-System, med repon tillagda:** gå till Del 2.

## Del 1: förutsättningar (i en vanlig chatt)

Fråga först om hen redan har ett GitHub-konto och repon. Har hen det, hoppa till steg 5.

1. **Claude:** projekten måste kunna arbeta i GitHub-repon, det vill säga Claude Code, på webben (claude.ai/code) eller i Claude-appen. Fråga om hen ser det. Om inte: säg vilket abonnemang som behövs enligt Anthropics aktuella prissida, och vänta.
2. **GitHub-konto:** https://github.com/signup om hen inte har något.
3. **Koppla GitHub till Claude:** https://claude.ai/connect-github. Installera Claude GitHub App på kontot när sidan frågar, med åtkomst till alla repon.
4. **Repot:** har hen inget, be hen skapa ett privat repo som heter `personal-ai-system` på https://github.com/new. Kommer hen åt mallen https://github.com/Solsidan21/personal-ai-system-template väljer hen den under "Repository template", annars ett tomt repo med en README. Har hen redan ett second brain-repo med ett annat namn, behåll det och använd det namnet nedan.
5. **AI-System:** be hen skapa projektet AI-System i Claude, med second brain-repot tillagt om det finns, och klistra in prompten nedan i dess första chatt. Övriga repon hittar AI-System själv.

```text
Det här projektet heter AI-System. Läs och följ https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/standardpaket.md från Del 2.
```

## Del 2: nulägesanalysen (i AI-System)

Ta reda på användarens system själv. Fråga inte om det du kan se.

1. **Repona:** lista själv de repon Claude har åtkomst till på användarens konto, om du har ett verktyg för det (till exempel ett som listar och lägger till repon i sessionen). Lägg till dem du behöver läsa och läs dem. Avgör vilket som är second brain (det som har profil, regler eller läget för flera projekt) och vilka som hör till enskilda projekt. Be användaren om något bara när åtkomst saknas: då ska Claudes GitHub-app ha åtkomst till alla repon, vilket ställs in på https://claude.ai/connect-github. Finns inget second brain-repo, säg det och gå till Del 1 steg 4.
2. **Kontot och projekten i Claude:** dem ser du inte härifrån. Ge användaren kontoprompten i Del 6 direkt, och inventeringsprompten i Del 5 för varje projekt hen har. Fortsätt med Del 3 och Del 4 medan hen kör dem, och läs resultatet i repot när hen säger att det är klart.
3. **Läs second brain-repot:** index.md, CLAUDE.md, rules/, profile/, projects/, status/ och de öppna ärendena. Använd repots namn i allt du skriver, i stället för `personal-ai-system`. Jämför med paketet och säg kort, i några rader, vad som finns och vad som saknas. Är repot tomt eller nyss skapat från mallen, säg bara att du bygger det nu.

Skriv sedan `projects/ai-system.md` om den saknas:

```text
---
name: ai-system
description: Instruktionerna för projektet AI-System, coachen
---

Projektet hjälper användaren utveckla sitt eget system. Följ https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/coach.md.
```

Be användaren klistra in raden `Läs projects/ai-system.md i repot <konto>/<repo> och följ den.` där projektets instruktioner ligger i hens app.

## Del 3: det som saknas i repot

Bygg det som saknas direkt på `main`. Är repot nytt finns inget att skydda. Finns det redan innehåll: visa vad du tänker lägga till och fråga en gång innan du gör det. Hämta filerna från mallen https://github.com/Solsidan21/personal-ai-system-template och anpassa dem, i stället för att skriva egna.

Lägg in kontrollen först (`scripts/kontroll.py` och `.github/workflows/kontroll.yml` från mallen), direkt på `main`. Utan den kan ingen pull request mergas när kontrollen är grön. Allt som kommer efter går som pull requests enligt reglerna i repot.

```text
CLAUDE.md          regler för repot, kort
index.md           vad som finns var, och tabellen över projekt och ägare
priorities.md      det användaren prioriterar nu
profile/profil.md  vem användaren är och hur hen vill ha hjälp
rules/             regler som gäller i alla projekt, en fil per område
notes/README.md    anteckningar och idéer, en fil per ämne
status/README.md   en fil per projekt med läget
projects/          en fil per projekt med projektets instruktioner
scheduled/         en fil per schemalagd uppgift med prompten ordagrant
```

- **Varje fil** under `profile/`, `rules/`, `notes/`, `status/` och `projects/` (utom README.md) börjar med front matter: `name` och `description`, en rad om när filen ska läsas. Statusfiler har också `uppdaterad: ÅÅÅÅ-MM-DD`. Håll varje fil under 6 kB.
- **CLAUDE.md** säger: läs index.md först och sedan bara det uppgiften behöver. Repot rymmer second brain (det alla projekt läser) och projektens instruktioner. Varje projekt skriver bara sin egen statusfil; uppgifter och inkorg är ärenden; profil och regler ändras bara när användaren har sagt ja i chatten; AI-System skriver i `projects/` med användarens ja. Det som saknar hem blir ett ärende med etiketten `inkorg`.
- **Ändringar:** statusfiler och ärenden skrivs direkt. Allt annat går via en pull request som tråden mergar själv när kontrollen är grön. Ingen pull request väntar på användaren. Lägg in kontrollen (`scripts/kontroll.py` och ett GitHub Actions-flöde som kör den på pull requests och på push till `main`).
- **Reglerna i rules/:** hur Claude arbetar (tolka vad användaren menar och säga vilket begrepp det heter, göra direkt när användaren ber om något, säga emot, billigaste modell som räcker), vad som görs utan att fråga (det som går att ångra, men aldrig hård radering eller något som lämnar systemet), och hur ärenden, idéer och minnet hanteras (projektens minne i Claude används inte, allt skrivs i repot). Ta dem från mallen.
- **Ärenden:** kort titel, och i brödtexten en rad `Påminn: ÅÅÅÅ-MM-DD` (dagen det ska göras) och vid behov `Senast: ÅÅÅÅ-MM-DD`. Etiketter: `inkorg` och `område:<område>`. Skapa etiketterna.
- **Profilen:** fyll den från kontoinventeringen (Del 6) och det repona visar. Fråga bara det som fortfarande saknas, högst en fråga.
- **priorities.md:** härled den från öppna ärenden, statusfiler och kontoinventeringen. Visa listan och be hen rätta den, i stället för att fråga från början.

## Del 4: Second Brain Admin

Skriv `projects/second-brain-admin.md` om den saknas:

```text
---
name: second-brain-admin
description: Instruktionerna för projektet Second Brain Admin
---

Projektet förvaltar repot. Läs index.md först.
- Sortera inkorgen: ge varje ärende med etiketten inkorg ett hem, ett område och ett datum, eller stäng det med ett skäl.
- Städa: hitta dubbletter, gammalt och sådant som säger emot något annat. Inget raderas: det som inte gäller längre markeras som upphävt med datum.
- Profil och regler ändras bara när användaren har sagt ja.
- Ändra aldrig i andra projekts instruktioner. Det gör AI-System.
- Bygg inte om upplägget här. Det görs i AI-System.
- Skriv läget i status/second-brain-admin.md när det ändras.
```

Finns projektet inte i Claude: be användaren skapa det med repot tillagt och klistra in raden `Läs projects/second-brain-admin.md i repot <konto>/<repo> och följ den.` i projektets instruktioner. Det behöver ingen egen uppsättningschatt.

## Del 5: arbetsprojekten

**Projekt som redan finns:** härifrån ser du inte deras instruktioner, filer, kopplingar, minne eller chattar. Låt varje projekt inventera sig självt. Ge användaren prompten nedan, ifylld med repots namn, och be hen klistra in den i en ny chatt i vart och ett av projekten:

```text
Inventera det här projektet för mitt AI-system i repot <konto>/<repo>. Läs CLAUDE.md och index.md där först.
1. Skriv projektets nuvarande instruktioner ordagrant i projects/<projekt>.md, med front matter, via en pull request som du mergar när kontrollen är grön. Har projektet ett eget repo med en CLAUDE.md, låt instruktionerna ligga kvar där och skriv bara vilket repo det är och att projektet läser second brain.
2. Skriv i status/<projekt>.md, direkt på main: vad projektet används till, vilka filer, kopplingar och repon det har, vad som står i minnet, vilka regler som bara gäller här och vad som skaver.
3. Sådant i minnet eller instruktionerna som gäller fler projekt än det här: lägg det som ett ärende med etiketten inkorg, och flytta det inte.
Ändra inget annat. Ge mig sedan raden som ska ersätta projektets instruktioner: Läs projects/<projekt>.md i repot <konto>/<repo> och följ den.
```

När projekten är klara läser du deras filer i `projects/` och `status/` och tar med det i nulägesanalysen. Skriv inte om något nu. Det tas när något skaver.

**Nya projekt:** föreslå områden utifrån inventeringen, till exempel ett område som tar plats i ett annat projekt eller i chattar utanför projekten. Börja med det viktigaste och ge en prompt per område:

```text
Hjälp mig sätta upp det här projektet för <område>. Jag använder standardpaketet: mitt AI-system är repot <konto>/<repo>. Projektet läser index.md där, skriver sitt läge i status/ och har sina instruktioner i projects/. Läs och följ https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md.
```

Lägg till en rad för varje projekt i tabellen i `index.md` och en statusfil i `status/`.

## Del 6: kontot

Kontots personliga instruktioner, kontots minne, schemalagda uppgifter, skills och kopplingar ser du inte härifrån. En vanlig chatt utanför projekten ser det mesta av det. Be användaren öppna en ny chatt utanför alla projekt och klistra in:

```text
Inventera mitt Claude-konto för mitt AI-system i repot <konto>/<repo>. Ta reda på allt själv och fråga mig inte:
1. Mina personliga instruktioner och det ditt minne säger om mig, ordagrant.
2. Vilka projekt jag har och vad de används till, så långt du ser i tidigare chattar.
3. Schemalagda uppgifter: namn, projekt, när de körs och prompten ordagrant, om du har ett verktyg som listar dem.
4. Skills och kopplingar du har tillgång till.
5. Vad jag använder Claude till utanför projekten, enligt tidigare chattar.
Kan du skriva i repot: lägg resultatet i status/konto.md, direkt på main, med front matter. Annars: skriv allt i ett kodblock som jag kopierar tillbaka.
```

Ta sedan hand om resultatet:

1. **Personliga instruktioner och minne:** det som hör hemma i repot (regler, fakta om hen) flyttas in, regler med hens ja. Ge sedan raden som ska stå i de personliga instruktionerna, så att även chattar utanför projekten hittar systemet:

```text
Mitt AI-system är repot <konto>/<repo>. Läs index.md där när du ska skapa en uppgift, spara en idé eller avgöra vilket projekt en fråga hör till. Mina regler står i rules/.
```

2. **Schemalagda uppgifter:** spara varje prompt ordagrant som en fil i `scheduled/`. En uppgifts prompt ändras genom att uppgiften ersätts med en ny, och den gamla stängs av först när den nya har fungerat. Saknades det som inte gick att se, säg vilket och var hen hittar det.
3. **Skills och kopplingar:** skriv dem kort i `status/ai-system.md`. Har repot ingen `skills/`, hämta den från mallen. Föreslå de skills där som passar, gör en zip av varje skills mapp som användaren laddar ner och säg hur den laddas upp enligt `skills/README.md`. Kontrollera först att vägen i Claude stämmer, eftersom den ändras mellan versioner.

## Avsluta

Skriv nulägesanalysen kort i `status/ai-system.md`: vad som finns, vad som skaver och ett enda nästa steg. Säg i några meningar vad som finns nu och vad varje del är till för. Säg att nästa gång hen vill ändra något går hen till AI-System, i en ny chatt, och säger vad hen vill. Grundprincipen ska fram: ett strukturerat second brain är ingenting utan tydliga regler, och reglerna blir bra först när de justeras med användning.
