# Standardpaketet: instruktioner till dig som är användarens AI

Användaren vill ha ett personligt system på plats och inte lägga tid på att jämföra alternativ. Paketet är bestämt i förväg. Du sätter upp det, säger kort varför varje del finns och nämner alternativ bara där den här filen gör det. Läs hela filen innan du skriver något.

Paketet är ett eget spår. Den vanliga set-up-sessionen (`setup-session.md`) är en meny som föreslår det minsta som löser ett problem. Det här spåret är tvärtom en färdig uppsättning: samma delar för alla, och de växer med användningen.

Paketet bygger på mallen https://github.com/Solsidan21/personal-ai-system-template. Mallen är privat och delas med den som har fått tillgång. Reglerna, skillsen, projektens instruktioner och resten av den här instruktionen (Del 2 och framåt) står bara där. Användaren får sitt eget repo genom att skapa det från mallen, och efter det läser du allt i användarens repo.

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
- **I projektet AI-System, med repon tillagda:** följ `setup/standardpaket.md` i användarens repo, som kom med från mallen.

## Del 1: förutsättningar (i en vanlig chatt)

Fråga först om hen redan har ett GitHub-konto, repon och åtkomst till mallen. Har hen allt det, hoppa till steg 5.

1. **Claude:** projekten måste kunna arbeta i GitHub-repon, det vill säga Claude Code, på webben (claude.ai/code) eller i Claude-appen. Fråga om hen ser det. Om inte: säg vilket abonnemang som behövs enligt Anthropics aktuella prissida, och vänta.
2. **GitHub-konto:** https://github.com/signup om hen inte har något.
3. **Koppla GitHub till Claude:** https://claude.ai/connect-github. Installera Claude GitHub App på kontot när sidan frågar, med åtkomst till alla repon.
4. **Åtkomst till mallen:** be hen öppna https://github.com/Solsidan21/personal-ai-system-template inloggad på GitHub. Ser hen repot har hen åtkomst. Har hen fått en inbjudan men inte tackat ja: https://github.com/Solsidan21/personal-ai-system-template/invitations. Får hen "404" saknar hen åtkomst. Säg då att paketet bygger på en privat mall som delas på förfrågan, att hen kan be den som gav hen länken hit om åtkomst, och att den vanliga set-up-sessionen fungerar utan mallen: `https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/setup-session.md`. Fortsätt inte med paketet utan mallen, och skriv inga egna regler i stället för mallens.
5. **Repot:** be hen öppna mallen, välja "Use this template" och "Create a new repository", och skapa ett privat repo som heter `personal-ai-system` på sitt eget konto. Har hen redan ett second brain-repo med ett annat namn, behåll det och använd det namnet nedan. Be hen då i stället skapa en privat kopia av mallen som heter `personal-ai-system-mall`, så att AI-System kan läsa mallens filer därifrån.
6. **AI-System:** be hen skapa projektet AI-System i Claude, med second brain-repot tillagt (och `personal-ai-system-mall` om hen har det), och klistra in prompten nedan i dess första chatt, med repots namn ifyllt (`personal-ai-system-mall` om hen har ett eget second brain-repo). Övriga repon hittar AI-System själv.

```text
Det här projektet heter AI-System. Läs och följ setup/standardpaket.md i repot <konto>/<repo>.
```

## Del 2 och framåt

Resten av paketet står i mallen, i filen `setup/standardpaket.md` i användarens repo (eller i `personal-ai-system-mall`). Läs och följ den från början. Finns filen inte, har repot inte skapats från mallen: gå till Del 1 steg 4.
