---
granskad: 2026-12-21
---

# Kapitel 03: Tio sorters information

*Var ska saker ligga? Fråga först vad för sorts information det är.*

!!! abstract "Kort version"
    - Allt i ett AI-system är någon av tio sorter, från original som aldrig ändras till uppgifter som ändras hela tiden.
    - Tre frågor avgör var en sort ligger: **vem skriver**, **hur ändras den**, **vem läser**.
    - Mellan områden delar du resultat, inte innehåll.
    - Varje dokument har en skrivare och många läsare.

---

<div class="diagram bred" markdown="0">
<figure>
<svg viewBox="0 0 640 334" role="img" aria-labelledby="sortt"><title id="sortt">De tio sorterna av information ordnade efter hur ofta de ändras</title><text class="t" x="178" y="46" text-anchor="end">Original</text><rect class="bar" x="190" y="35" width="43" height="14" rx="3"/><text class="t" x="178" y="72" text-anchor="end">Regler</text><rect class="bar" x="190" y="61" width="86" height="14" rx="3"/><text class="t" x="178" y="98" text-anchor="end">Profil</text><rect class="bar" x="190" y="87" width="115" height="14" rx="3"/><text class="t" x="178" y="124" text-anchor="end">Bearbetat material</text><rect class="bar" x="190" y="113" width="158" height="14" rx="3"/><text class="t" x="178" y="150" text-anchor="end">Anteckningar och idéer</text><rect class="bar" x="190" y="139" width="215" height="14" rx="3"/><text class="t" x="178" y="176" text-anchor="end">Resultat</text><rect class="bar" x="190" y="165" width="258" height="14" rx="3"/><text class="t" x="178" y="202" text-anchor="end">Läge</text><rect class="bar" x="190" y="191" width="315" height="14" rx="3"/><text class="t" x="178" y="228" text-anchor="end">Uppgifter</text><rect class="bar" x="190" y="217" width="358" height="14" rx="3"/><text class="t" x="178" y="254" text-anchor="end">Logg</text><rect class="bar" x="190" y="243" width="401" height="14" rx="3"/><text class="t" x="178" y="280" text-anchor="end">Vy</text><rect class="bar" x="190" y="269" width="423" height="14" rx="3"/><path class="rule" d="M190 298H620"/><text class="s" x="190" y="318">ändras aldrig</text><text class="s" x="405.0" y="318" text-anchor="middle">ändras sällan</text><text class="s" x="620" y="318" text-anchor="end">ändras hela tiden</text></svg>
<figcaption><b>De tio sorterna, efter hur ofta de ändras</b>Längre stapel betyder att sorten ändras oftare. Vyn har ingen egen information och följer med det den visar.</figcaption>
</figure>
</div>

## De tio sorterna

Ett dokument som rymmer flera sorter blir svårt att namnge och svårt att säga vem som får ändra. Börjar du i stället med sorten faller platsen nästan ut av sig själv. Inom datahantering är det en vedertagen tanke: stamdata, transaktioner och härledd data hanteras olika.

| Sort | Vad det är | Vem skriver | Hur den ändras | Vem läser | Exempel |
|---|---|---|---|---|---|
| **Original** | Det du får utifrån, i den form det kom | Någon annan, du laddar bara ned | Aldrig, behålls som kvitto | Den som behöver kontrollera något | Kurslitteratur och gamla tentor som PDF |
| **Regler** | Hur Claude ska bete sig, i lager | Du, gärna efter förslag från Claude | Sällan, och då med avsikt | Alla projekt, i början av varje chatt | Projektinstruktioner, CLAUDE.md |
| **Profil** | Vem du är: hur du lär dig, erfarenhet, fakta | Den som har gjort en utvärdering | Sällan | Projekt som behöver känna dig | En profil i second brain |
| **Bearbetat material** | Det som tagits fram ur originalen så att Claude kan använda det | Claude, vid uppsättningen | Sällan, görs om när originalet ändras | Projektet det hör till | Kursmapparna i Markdown |
| **Anteckningar och idéer** | Tankar som inte är uppgifter eller resultat än | Du, eller Claude när du tänker högt | När en tanke dyker upp | Du och projekt som behöver tankarna | En idélista |
| **Resultat** | Det som produceras: en plan, ett CV, en rapport | Projektet där arbetet görs | Ofta medan det arbetas på, sedan låst med datum | Du, och ibland andra | Pluggplaner, CV |
| **Läge** | Senaste läget i ett område, kort | Området självt, och bara det | Varje gång något händer | Andra områden och dina vyer | En rad per kurs om var du är |
| **Uppgifter** | Saker som ska göras | Flera, men var och en sina egna rader | Hela tiden | Du och de schemalagda uppgifterna | En att göra-lista |
| **Logg** | Vad som har hänt, en rad per händelse | Den som gjorde det | Växer, men gamla rader rörs aldrig | Den som vill se historik | En rad per pluggpass |
| **Vy** | Ett sätt att visa det andra | Ingen, räknas fram | Följer med det den visar | Du | Översikten, morgonbrevet |

Minnet passar inte i någon låda. Hos mig får det bara innehålla det som saknar annat hem, plus pekare.

## Tre frågor som avgör var något ligger

- **Vem skriver?** En skrivare: sorten kan ligga där skrivaren arbetar. Flera: det behövs regler för vem som skriver vad.
- **Hur ändras den?** Regler ändras sällan och ska ligga där du ser exakt vad som står. Uppgifter och läge ändras hela tiden och passar där varje post kan ändras för sig, som en rad i ett ark eller ett ärende i ett repo.
- **Vem läser?** Den viktigaste. Bara Claude: där det är billigast för Claude. Människor: där det går att öppna och dela. Flera projekt: på ett gemensamt ställe. Det är den frågan som leder till ett second brain i [kapitel 04](04-hur-systemet-vaxer.md).

## Dela resultat, inte innehåll

Privatekonomin är ett område jag arbetar *på*, med hela underlaget. Resplaneringen arbetar *utifrån* ekonomin och behöver bara veta vad jag har råd med. Därför skriver området jag arbetar på en kort **lägesrapport** med datum, och andra områden läser bara den.

??? begrepp "Begrepp: Lägesrapport"
    --8<-- "lagesrapport.md"

    [Se alla begrepp i ordlistan](ordlista.md#lagesrapport)

Ett kursprojekt kan till exempel skriva en rad om läget efter varje pass. Ett morgonbrev läser raderna och ser aldrig resten av kursen.

## En skrivare per dokument, många läsare

Varje dokument, eller del av ett dokument, har exakt en skrivare. Då skriver ingen över någon annan, och ett fel går att spåra till en källa. Den som läser och ser något fel flaggar i stället för att rätta. Varje rad har ett datum, så att det syns hur gammal den är. Hur förslag fungerar står i [kapitel 04](04-hur-systemet-vaxer.md#steg-3-en-forvaltare).

??? info "Undantag som hålls smala"
    En schemalagd uppgift som läser mejlen kan till exempel få skriva i uppgiftslistan. Då läser den om raden precis innan, ändrar bara status, datum och kommentar och tar aldrig bort något. Ett undantag utan skrivna gränser blir snabbt en regel som ingen bestämt.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller i förvaltaren om du har en.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/03-tio-sorters-information.md
    Guiden beskriver en persons AI-system och är inget facit. Ta det som passar mig.
    Utgå från det du vet om mig och mina projekt, och fråga bara om det som saknas.
    Gå igenom vad jag har i projektet och sortera det efter de tio sorterna. Visa var samma sak står på flera ställen, eller där ett dokument rymmer flera sorter.
    Föreslå sedan det minsta steget som löser det som skaver mest.
    Ställ en fråga i taget.
    ```

??? info "Källor"
    - DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan (2017). Indelningen i stamdata, referensdata, transaktionsdata och metadata.
    - Tiago Forte, *Building a Second Brain* (2022). Anteckningar och idéer som kärnan i ett second brain.

Nästa: [Kapitel 04: Hur systemet växer](04-hur-systemet-vaxer.md)
