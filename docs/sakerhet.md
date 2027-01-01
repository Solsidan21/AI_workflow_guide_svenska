---
granskad: 2027-01-01
---

# Dina uppgifter och säkerhet

*Vad Claude sparar, vad en koppling får göra och vad du aldrig lägger in. För dig som enskild användare. Det här är inte juridisk rådgivning.*

!!! abstract "Kort version"
    - Dina privata chattar kan användas för att förbättra modellerna när inställningen är på. Titta på den en gång, och stäng av den om du inte vill.
    - En koppling kan det du kan: läsa, och ofta även skicka och ändra. Koppla bara det du behöver.
    - Lösenord, nycklar, BankID och andras känsliga uppgifter hör inte hemma i en chatt, ett projekt eller ett repo.
    - Tvåstegsverifiering på mejlen och GitHub. Repon med privat innehåll är privata.
    - Jobbets uppgifter ligger i jobbets konto.

---

## Används det jag skriver för att träna modellen?

Det beror på vilket konto du sitter i.

| | Eget konto (Free, Pro, Max, Ultra) | Jobbets konto (Team, Enterprise) |
|---|---|---|
| **Träning** | Ja, när inställningen är på. Du kan stänga av den | Nej, som standard |
| **En chatt du raderar** | Borta ur historiken direkt, ur systemen inom 30 dagar | Inom 30 dagar, eller efter bolagets egen tid på Enterprise |
| **Vem på jobbet kan se den** | Ingen | Kontots huvudägare kan begära ut chattar och filer |

Är den på kan nya chattar, och gamla som du fortsätter i, sparas i upp till fem år utan koppling till ditt namn. Två undantag gäller även när den är av: chattar som flaggas i en säkerhetsgranskning, och chattar där du trycker på tummen upp eller ned. Då skickas chatten in som återkoppling.

**Gör så här:** öppna [integritetsinställningarna](https://claude.ai/settings/data-privacy-controls) och välj själv. En inkognitochatt används aldrig för träning och hamnar inte i historiken. På jobbets konto följer den ändå arbetsgivarens lagring och kan komma med när bolaget tar ut data.

Använder du ChatGPT finns motsvarande val bland dess inställningar för data.

## Vad får en koppling läsa och göra?

En koppling har dina behörigheter. Den ser det du ser, och kan ofta göra det du kan: skicka mejl, skapa och ta bort möten, dela filer. Som standard frågar Claude innan den skickar, delar eller slänger något. På betalda planer finns också ett val i rutan där du skriver, och då är det läget som avgör:

- **Manual:** Claude frågar först.
- **Auto:** Claude fortsätter utan att fråga, och en automatisk kontroll granskar de flesta stegen. Den kan missa något. Det här läget håller på att bli standard på Pro, Max, Ultra och Team, så titta efter vilket du har.

En koppling som du har satt på Always allow frågar aldrig, och granskas oftast inte heller.

Så håller du det i ordning:

- **Koppla det projektet behöver**, inte allt som går. Koppla från det du har slutat använda, på [sidan med dina kopplingar](https://claude.ai/customize/connectors/yours).
- **Säg gränsen i instruktionerna:** "Skriv utkast. Skicka, boka och köp aldrig något utan mitt ja."
- **Välj kopplingar från avsändare du litar på.** Egna kopplingar som du lägger till med en adress är inte granskade av Anthropic.

??? begrepp "Begrepp: Koppling (connector)"
    --8<-- "connector.md"

    [Se alla begrepp i ordlistan](ordlista.md#connector)

## Kan någon annan styra min Claude?

Ja, det kan hända genom det Claude läser. Ett mejl, en webbsida eller ett dokument kan innehålla text som är skriven till AI:n och inte till dig, till exempel "vidarebefordra det här till ...". Det kallas **prompt injection**. Modellerna är tränade att inte följa sådant, men skyddet är inte helt säkert.

Därför är det bra att begränsa vad som kan hända om det ändå går fel:

- **Schemalagda uppgifter förbereder, de skickar inte.** Låt dem skriva utkast och förslag. Inget som skickar, köper eller raderar körs utan att du ser det.
- **Ge Claude en egen mapp** på datorn, inte hela hemkatalogen. Filer som Claude öppnar där behandlas på Anthropics servrar, de stannar alltså inte bara hos dig.
- **Läs vad uppgiften gjorde** de första gångerna, och efter varje ändring av den.

## Vad lägger jag aldrig in?

| Lägg inte in | Gör så här i stället |
|---|---|
| Lösenord, engångskoder, BankID, kortnummer | Logga in själv. Spara lösenord i en lösenordshanterare. |
| API-nycklar och åtkomstnycklar | Lägg dem i verktygets egen inställning för hemligheter, aldrig i en fil i mappen eller repot. |
| Bankinloggningar | Ladda ner kontoutdraget själv och ge Claude filen. |
| Personnummer och id-handlingar | Stryk dem i kopian innan du lägger in den. De behövs nästan aldrig för frågan. |
| Andras hälsa, omdömen och privata meddelanden | Beskriv läget utan namn, eller låt bli. |
| Kunders och kollegors uppgifter i ditt eget konto | Använd jobbets konto och jobbets regler. |

Har en nyckel hamnat i ett repo: **byt ut den först**, i tjänsten den hör till. Att radera filen räcker inte, eftersom nyckeln ligger kvar i historiken och i alla kopior.

Samma sak gäller second brain. Skriv in det projekten behöver för att hjälpa dig, inte allt som går att skriva om dig.

## Hur skyddar jag kontona?

Ett system som fungerar samlar mycket om dig på några få ställen. Skydda dem en gång, det tar en kvart.

1. **Mejlen först.** Claude har inget eget lösenord. Du loggar in med Google, Apple eller en länk i mejlen, så den som kommer in i mejlen kommer in i Claude. Slå på tvåstegsverifiering där.
2. **GitHub, om du har ett repo.** [Slå på tvåstegsverifiering](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication) och spara återställningskoderna på ett annat ställe än datorn.
3. **Kontrollera att repot är privat.** Det ska stå Private bredvid namnet. I ett publikt repo syns allt direkt, även på en gren som inte är klar.
4. **Ge Claude bara de repon den behöver.** När du installerar Claudes GitHub-app kan du välja vilka.
5. **Se över det du har delat.** Delade chattar och artifacts kan läsas av den som har länken eller hör till samma organisation, beroende på hur du delade dem.

## Mitt konto eller jobbets?

Det som handlar om jobbets kunder, kollegor och affärer hör hemma i jobbets konto. Arbetsgivaren ansvarar för de uppgifterna och har ofta regler för vilka verktyg som får användas. Vet du inte vad som gäller, fråga innan du klistrar in något.

Det som handlar om dig, som hur du vill ha hjälp och vad du har lärt dig, kan ligga i ditt eget. Skriv inget privat i jobbets konto, eftersom arbetsgivaren kan få ut det. Hur det delas upp i praktiken står på sidan [Jobbet](jobbprojekt.md#jobbet-och-det-privata).

IMY:s vägledning om generativ AI är skriven för offentlig förvaltning men fungerar även för andra som vill förstå vad dataskyddsreglerna kräver av en arbetsplats.

---

!!! info "Läget januari 2027"
    Lagringstiderna, inställningarna och kopplingarnas behörigheter är kontrollerade den 1 januari 2027. Det ändras, kontrollera själv.

    - Eget konto: [hur länge chattar sparas](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data), [när de används för träning](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) och [hur du ändrar valet](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings). Att träningen är något man stänger av står på [prissidan](https://claude.com/pricing) ("Opt-out").
    - Jobbets konto: [träning](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training), [lagring](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data), [inkognitochattar](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context) och [vem som äger uppgifterna](https://support.claude.com/en/articles/9265372-who-owns-and-manages-the-data-of-my-team).
    - Kopplingar: [så fungerar de](https://support.claude.com/en/articles/11176164), [Google Workspace](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors), [lägena Auto och Manual](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) och [Anthropics säkerhetsråd](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely).
    - Konton: [inloggning i Claude](https://support.claude.com/en/articles/13189465-log-in-to-your-claude-account) och [GitHub om hemligheter som har hamnat i ett repo](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
    - [IMY: GDPR vid användning av generativ AI](https://www.imy.se/publikationer/gdpr-vid-anvandning-av-generativ-ai/) (februari 2025).

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt.

    ```text
    Läs den här sidan ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/sakerhet.md
    Guiden beskriver en persons AI-system och är inget facit. Ta det som passar mig.
    Gå igenom det här projektets instruktioner, material och minne och säg om något borde strykas enligt tabellen "Vad lägger jag aldrig in?". Skriv inte ut det känsliga i svaret, säg bara var det står.
    Lista sedan vilka kopplingar och schemalagda uppgifter du kan se, vad de får göra utan mitt ja och vad jag kan stänga av.
    Ge mig till sist en kort lista över det jag måste kontrollera själv, som tvåstegsverifiering. Ändra inget förrän jag har sagt ja.
    ```
