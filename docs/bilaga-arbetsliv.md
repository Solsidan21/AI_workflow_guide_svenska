# Bilaga — Samma upplägg i arbetslivet

*Guidens exempel är en kurs, men upplägget är inte bundet till plugg. Här visas det i en fiktiv investeringsfirma, och sedan pekar jag på färdiga mallar för tre branscher.*

!!! abstract "Kort version"
    - Samma upplägg som i kapitlen går att flytta från en kurs till ett jobb.
    - Exemplet är en påhittad investeringsfirma, och strukturen kan anpassas till andra branscher.
    - Mapparna följer verksamheten, regelfiler finns på tre nivåer och skills tar hand om det som återkommer.
    - Mellan delarna delas resultat, inte innehåll: bolagsmappen läser en kort rapport från fonden i stället för hela fondens material.
    - Det stabila delas i teamet, medan det personliga hålls privat.
    - Färdiga mallar finns i repot och är utgångspunkter, inte facit.

Allt i guiden går att flytta från en kurs till ett jobb. Mapparna, regelfilerna, skillsen och delningen mellan det stabila och det föränderliga ser likadana ut. Det som byts ut är innehållet. Som exempel använder jag Norvik Capital, en påhittad private equity-firma med sex anställda. Firman finns inte på riktigt, men strukturen är byggd för att vara realistisk och går att anpassa.

## Norvik Capital i korthet

Norvik är en nordisk investerare i mellansegmentet, grundad 2018, med en fond och fyra portföljbolag inom SaaS, industri, bemanning och medtech. Teamet är litet och varje person bär flera roller, vilket är just den miljö där en gemensam struktur gör störst nytta.

## Mappstrukturen följer verksamheten

Firmans mappar följer hur arbetet är organiserat, med tre nivåer som ändras i olika takt.

```
firma-exempel/
├── CLAUDE.md          regler som gäller överallt
├── firma/             compliance, kapitalanskaffning, investerarkontakt, team
├── fonder/fond-I/     fondvillkor, rapportering, prestanda
├── portfoljbolag/     en mapp per bolag, med eget CLAUDE.md
├── pipeline/          screening, pågående due diligence, avslutade
└── gemensamt/         mallar, skills, ramverk, lärdomar, branschdata
```

Firmanivån ändras sällan, fondnivån kvartalsvis och bolagsnivån löpande. Uppdelningen gör att Claude får rätt kontext utan brus. När någon arbetar i ett bolags mapp behöver Claude kunna allt om bolagets nyckeltal men ingenting om fondens investerarvillkor i detalj. Mappen `gemensamt/` är firmans bibliotek, byggt efter principen en källa, många användare. Det är samma tanke som att kursmaterialet i mina repon är stabilt och delat.

Ibland behöver bolagsarbetet ändå något från fonden, till exempel vilken avkastning fonden siktar på eller hur länge den får äga ett bolag. Då läser bolagsmappen inte fondens avtal och rapporter. Fondmappen har i stället en kort, daterad fondrapport med det andra delar behöver veta, och bolagsmappen använder den som en ram. Den som arbetar med fonden arbetar på fondens material och skriver rapporten. Den som arbetar med ett bolag arbetar utifrån den och ser aldrig resten. Det är samma princip som [dela resultat, inte innehåll](03-tio-sorters-information.md#dela-resultat-inte-innehall) i kapitel 03.

??? begrepp "Begrepp: Lägesrapport"
    --8<-- "lagesrapport.md"

    [Se alla begrepp i ordlistan](ordlista.md#lagesrapport)

## Regelfiler i tre nivåer

??? begrepp "Begrepp: CLAUDE.md"
    --8<-- "claude-md.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-md)

Hos Norvik finns regelfiler på tre nivåer. Alla nivåer från roten ner till den mapp där arbetet sker gäller samtidigt, och den mer specifika kompletterar den generella.

1. **Firmanivå.** Roll, språk, valuta och datumformat, och en analysstandard: börja med en sammanfattning på högst fem punkter, avsluta med handlingsbara rekommendationer, ta med scenarier vid värdering.
2. **Fond eller pipeline.** Fondens villkor och rapporteringsregler, eller screeningkriterierna för nya affärer med hårda krav på storlek, geografi och lönsamhet.
3. **Bolag.** Bolagets egna definitioner och nyckeltal. Ett SaaS-bolag och en industrikoncern behöver olika mått, och definitionerna måste vara exakta, till exempel vad som får räknas in i återkommande intäkter.

Det motsvarar hierarkin i en kursmapp, där en regelfil på kursnivå kompletteras av regler för ett visst avsnitt. Mer om hur lagren fungerar står i [kapitel 02](02-byggstenarna.md#lager-av-regler).

## Skills för det som återkommer

??? begrepp "Begrepp: Skill"
    --8<-- "skill.md"

    [Se alla begrepp i ordlistan](ordlista.md#skill)

Uppgifter som upprepas blir skills: ett screeningmemo, en kvartalsrapport till styrelsen, en rapport till fondens investerare, en genomgång av ett förvärv. Varje skill beskriver stegen, formatet och vad som ska kontrolleras. På så sätt får en nyanställd samma utgångspunkt som den som varit med i åratal, och resultatet blir jämnare.

## Vem delar vad

Norvik skiljer på tre delningsnivåer.

| Delningsnivå | Innehåll | Var det bor |
|---|---|---|
| Gemensam infrastruktur | Mappstruktur, regelfiler, skills, mallar | Ett delat repo |
| Gemensamt underlag | Årsredovisningar, rapporter, styrelsematerial | Delade projekt i Claude |
| Individuellt arbete | Utkast, hypoteser, anteckningar | Privata konversationer |

??? begrepp "Begrepp: Git"
    --8<-- "git.md"

    [Se alla begrepp i ordlistan](ordlista.md#git)

Repot innehåller sådant som alla behöver och som inte är konfidentiellt. Känsligt material, som avtal och finansiella data om enskilda bolag, hör hemma i projekt med begränsad åtkomst och aldrig i repot. Det är samma gräns som jag drar mellan mina offentliga kursrepon och mina privata dokument, fast med högre insatser.

Var och en arbetar där det passar hen, i Claude-appen på datorn med en lokal mapp, i Claude Code eller i projekt från telefonen. Strukturen under är densamma.

## Lärdomar som samlas

Norvik bygger ett minne utanför modellen. Efter en slutförd uppgift frågar Claude sig vad som lärdes om data, struktur, format och arbetsgång, och skriver en kort lärdom i en gemensam fil. Varje lärdom har en status: ny, granskad, inarbetad eller arkiverad. Först när en människa har granskat den förs den in i en regelfil eller en skill.

Granskningen är ingen formalitet. En felaktig lärdom som inarbetas upprepas av Claude vid varje uppgift, och för många inarbetade lärdomar gör regelfilerna långa och trögläsliga. Poängen är densamma som i kapitel 07: det som ska bli bestående ska passera en människa.

## När hjärnorna ska prata med varandra

För mig som privatperson räcker ett eget upplägg: egna projekt, och en central översikt om man vill ha en. På ett bolag är det inte slutmålet. Även om varje anställd har ett välfungerande eget upplägg behöver det prata med kollegornas. Beslut, kunder, projektstatus och lärdomar behöver finnas på en gemensam nivå som allas Claude kan läsa från, och skriva till enligt tydliga regler. Annars blir varje persons upplägg en egen ö.

Det är samma tanke som att [dela resultat, inte innehåll](03-tio-sorters-information.md#dela-resultat-inte-innehall) i kapitel 04, fast mellan människor i stället för mellan projekt. Varje person eller team har en enda skrivare för sin del, och alla andra läser. Den som läser och ser något fel flaggar det till den som skriver i stället för att ändra själv.

Det är inte löst bara för att principen är enkel. Samma [öppna frågor](03-tio-sorters-information.md) som i ett privat upplägg blir större i ett team: en rapport blir inaktuell om ingen uppdaterar den, det behövs en väg tillbaka när läsaren hittar fel, varje uppdelning kostar arbete och lönar sig bara när flera faktiskt läser, och det är inte självklart om en rapport ska passa alla eller skrivas olika för olika mottagare.

Det finns några sorters verktyg för den gemensamma nivån.

| Verktyg | Vad det är bra på |
|---|---|
| Notion | Sidor och databaser med behörigheter, byggt för att vara ett gemensamt arbetsutrymme. Via sin connector kan Claude söka, läsa, skapa och ändra sidor och databaser. |
| Delade enheter i Google Drive, SharePoint och OneDrive | Dokument och ark där bolaget redan arbetar, med behörigheter som följer organisationen. |
| Confluence och liknande wikis | Dokumentation och beslut, ofta ihop med ärendehantering som Jira. |
| GitHub | Regelfiler, skills och mallar som ska versionshanteras och granskas innan de ändras. Det är så Norvik delar sin gemensamma infrastruktur. |
| Claude Team och Enterprise | Delade projekt i Claude, se nedan. |

Vilket som passar beror mest på vad bolaget redan använder. Ett bolag som lever i Microsofts verktyg väljer SharePoint, och ett som redan har sin wiki i Notion låter Claude läsa och skriva där. För en privatperson med Drive tillför Notion sällan något nytt, men i ett team är det just den här rollen Notion är byggt för.

### Delade projekt i Claude

På Team och Enterprise kan ett projekt delas med andra i organisationen: med enskilda personer, med flera på en gång eller med hela organisationen. Den som får läsrätt kan se innehållet och chatta i projektet. Den som får redigeringsrätt kan också ändra instruktioner och projektets kontext och bjuda in fler. Administratörer kan stänga av delningen eller begränsa den. Detaljerna står på [Anthropics hjälpsida om delade projekt](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing).

Ett delat projekt löser en del av problemet: alla får samma instruktioner och samma material. Men varje person har fortfarande sina egna chattar, så projektet är en gemensam utgångspunkt snarare än ett gemensamt minne. Det som flera ska ändra löpande, som status och beslut, passar därför bättre på den gemensamma nivån ovan, som projektet läser via en connector.

En rimlig fördelning blir ungefär så här:

| Vad | Var |
|---|---|
| Gemensamma regler och stabilt underlag | Delade projekt i Claude |
| Det som ändras löpande: status, beslut, kunder | Ett gemensamt arbetsutrymme, till exempel Notion, SharePoint eller en delad enhet i Drive |
| Regelfiler och skills som ska granskas innan de ändras | Ett repo |
| Utkast, hypoteser och personlig planering | Var och ens egna projekt |

## Mallarna i repot

Det finns färdiga filer att utgå från i mappen [`templates/`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/). Ge dem till Claude, i Claude-appen med en lokal mapp eller i Claude Code, beskriv vad du vill ändra, och låt Claude bygga resten.

- **Private equity:** den kompletta firman Norvik, med mappar, regelfiler och exempel i [`firma-exempel`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/private-equity/firma-exempel/), samt en regelfil och tre skills i [`private-equity`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/private-equity/): due diligence, investeringsmemo och kassaflödesanalys.
- **Konsult:** en regelfil och två skills i [`consulting`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/consulting/), för marknadsanalys och strategisk rekommendation.
- **Marknadsföring:** en regelfil och två skills i [`marketing`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/marketing/), för innehållsplanering och kampanjanalys.

Mallarna är utgångspunkter, inte färdiga sanningar. Byt ut siffrorna, ersätt de påhittade bolagen med dina egna uppgifter och ta bort det som inte passar. Ett första steg som fungerat för mig är att be Claude intervjua mig om hur arbetsveckan ser ut och sedan föreslå vilken struktur som passar.

Om du är på väg in i ett nytt jobb går samma tänk att använda för att lära sig det. Ett sätt är en begreppsmapp för branschens ord, en regelfil som beskriver hur din chef vill ha saker levererade, och en enkel logg över vad som gick fel. Det är kapitel 05 och 07 i ett annat sammanhang.

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [setup-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/bilaga-arbetsliv.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Fråga vad jag jobbar med, hur min arbetsvecka ser ut och vilka uppgifter som återkommer.
    Hjälp mig sedan att föreslå en mappstruktur och en första regelfil för mitt jobb.
    Ställ en fråga i taget innan du föreslår något.
    ```
