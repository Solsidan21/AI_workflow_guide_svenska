# Bilaga — Samma upplägg i arbetslivet

*Upplägget är inte bundet till plugg. Här är det i en påhittad investeringsfirma, plus färdiga mallar.*

!!! abstract "Kort version"
    - Mapparna följer verksamheten, regelfiler finns på tre nivåer och skills tar det som återkommer.
    - Mellan delarna delas resultat, inte innehåll.
    - Det stabila delas i teamet, det personliga hålls privat.
    - På ett bolag räcker inte allas egna system. De behöver en gemensam nivå.

---

## Norvik Capital i korthet

En påhittad private equity-firma med sex anställda, en fond och fyra portföljbolag. Litet team, många roller, alltså där gemensam struktur gör mest nytta.

## Mappstrukturen följer verksamheten

```
firma-exempel/
├── CLAUDE.md          regler som gäller överallt
├── firma/             compliance, kapitalanskaffning, investerarkontakt, team
├── fonder/fond-I/     fondvillkor, rapportering, prestanda
├── portfoljbolag/     en mapp per bolag, med eget CLAUDE.md
├── pipeline/          screening, pågående due diligence, avslutade
└── gemensamt/         mallar, skills, ramverk, lärdomar, branschdata
```

Firmanivån ändras sällan, fonden kvartalsvis och bolagen löpande. Bolagsmappen läser inte fondens avtal, bara en kort daterad fondrapport. Det är [dela resultat, inte innehåll](03-tio-sorters-information.md#dela-resultat-inte-innehall).

## Regelfiler i tre nivåer

1. **Firman:** roll, språk, valuta och en analysstandard.
2. **Fond eller pipeline:** fondvillkor eller screeningkriterier.
3. **Bolaget:** egna definitioner och nyckeltal.

## Skills för det som återkommer

Screeningmemo, kvartalsrapport och investerarrapport blir skills. En nyanställd får samma utgångspunkt som den som varit med länge.

## Vem delar vad

| Delningsnivå | Innehåll | Var det bor |
|---|---|---|
| Gemensam infrastruktur | Mappstruktur, regelfiler, skills, mallar | Ett delat repo |
| Gemensamt underlag | Årsredovisningar, rapporter, styrelsematerial | Delade projekt i Claude |
| Individuellt arbete | Utkast, hypoteser, anteckningar | Privata konversationer |

Känsligt material hör hemma i projekt med begränsad åtkomst, aldrig i repot. Lärdomar samlas i en gemensam fil men förs in i regler först när en människa har granskat dem.

## När hjärnorna ska prata med varandra

Även om varje anställd har ett eget system behöver de prata med varandra. Beslut, kunder och status behöver en gemensam nivå som allas Claude läser från och skriver till enligt tydliga regler, med en skrivare per del. Annars blir varje system en egen ö. Hur ett sådant **company brain** kan se ut, med vem som skriver vad och var det kan ligga, visar [Jag driver eget företag](eget-bolag.md#hur-ett-bolag-med-company-brain-hanger-ihop). Vilket verktyg som passar beror mest på vad bolaget redan använder: SharePoint, Drive, Notion, en wiki eller GitHub.

På Team och Enterprise kan projekt i Claude delas. Alla får samma instruktioner och material, men var och en har sina egna chattar, så ett delat projekt är en gemensam utgångspunkt, inte ett gemensamt minne.

| Vad | Var |
|---|---|
| Gemensamma regler och stabilt underlag | Delade projekt i Claude |
| Det som ändras löpande: status, beslut, kunder | Ett gemensamt arbetsutrymme, till exempel Notion, SharePoint eller en delad enhet i Drive |
| Regelfiler och skills som ska granskas innan de ändras | Ett repo |
| Utkast, hypoteser och personlig planering | Var och ens egna projekt |

## Mallarna i repot

Ge filerna i [`templates/`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/) till Claude och beskriv vad du vill ändra. De är utgångspunkter, inte facit.

- **Private equity:** den kompletta firman Norvik, med mappar, regelfiler och exempel i [`firma-exempel`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/private-equity/firma-exempel/), samt en regelfil och tre skills i [`private-equity`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/private-equity/): due diligence, investeringsmemo och kassaflödesanalys.
- **Konsult:** en regelfil och två skills i [`consulting`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/consulting/), för marknadsanalys och strategisk rekommendation.
- **Marknadsföring:** en regelfil och två skills i [`marketing`](https://github.com/Solsidan21/AI_workflow_guide_svenska/tree/main/templates/marketing/), för innehållsplanering och kampanjanalys.

---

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
