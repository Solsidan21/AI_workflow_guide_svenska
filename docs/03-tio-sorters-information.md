# Kapitel 03 — Tio sorters information

*När ett upplägg växer blir den svåraste frågan var saker ska ligga. Den blir lättare om man först frågar vad för sorts information det är. Här är de tio sorterna jag delar in allt i, och de tre frågor som avgör var var och en passar.*

!!! abstract "Kort version"
    - Allt i ett AI-system är någon av tio sorter: original, regler, profil, bearbetat material, anteckningar och idéer, resultat, läge, uppgifter, logg och vy. Minnet är en restlåda vid sidan av.
    - Tre frågor avgör var en sort passar: **vem skriver**, **hur ändras den** och **vem läser**.
    - Det som är stabilt och delat ligger högt upp. Det som ändras varje dag och bara är ditt ligger längre ner.
    - Mellan områden delar du resultat, inte innehåll. Området du arbetar på skriver en kort lägesrapport, och områden som arbetar utifrån det läser bara den.
    - Varje dokument har en skrivare och många läsare.

---

<div class="diagram bred" markdown="0">
<figure>
<svg viewBox="0 0 640 334" role="img" aria-labelledby="sortt"><title id="sortt">De tio sorterna av information ordnade efter hur ofta de ändras</title><text class="t" x="178" y="46" text-anchor="end">Original</text><rect class="bar" x="190" y="35" width="43" height="14" rx="3"/><text class="t" x="178" y="72" text-anchor="end">Regler</text><rect class="bar" x="190" y="61" width="86" height="14" rx="3"/><text class="t" x="178" y="98" text-anchor="end">Profil</text><rect class="bar" x="190" y="87" width="115" height="14" rx="3"/><text class="t" x="178" y="124" text-anchor="end">Bearbetat material</text><rect class="bar" x="190" y="113" width="158" height="14" rx="3"/><text class="t" x="178" y="150" text-anchor="end">Anteckningar och idéer</text><rect class="bar" x="190" y="139" width="215" height="14" rx="3"/><text class="t" x="178" y="176" text-anchor="end">Resultat</text><rect class="bar" x="190" y="165" width="258" height="14" rx="3"/><text class="t" x="178" y="202" text-anchor="end">Läge</text><rect class="bar" x="190" y="191" width="315" height="14" rx="3"/><text class="t" x="178" y="228" text-anchor="end">Uppgifter</text><rect class="bar" x="190" y="217" width="358" height="14" rx="3"/><text class="t" x="178" y="254" text-anchor="end">Logg</text><rect class="bar" x="190" y="243" width="401" height="14" rx="3"/><text class="t" x="178" y="280" text-anchor="end">Vy</text><rect class="bar" x="190" y="269" width="423" height="14" rx="3"/><path class="rule" d="M190 298H620"/><text class="s" x="190" y="318">ändras aldrig</text><text class="s" x="405.0" y="318" text-anchor="middle">ändras sällan</text><text class="s" x="620" y="318" text-anchor="end">ändras hela tiden</text></svg>
<figcaption><b>De tio sorterna, efter hur ofta de ändras</b>Längre stapel betyder att sorten ändras oftare. Vyn har ingen egen information och följer med det den visar.</figcaption>
</figure>
</div>

## Varför sorter och inte platser

De flesta delar upp sitt material efter var det ligger: ett dokument här, ett ark där, några filer i ett projekt. Det fungerar tills samma dokument börjar rymma flera sorters information. Ett ark om dig kan innehålla både fakta om dig och regler för hur Claude ska arbeta. En att göra-lista kan också vara en logg och en översikt. Då blir namnen otydliga, eftersom ett namn inte kan beskriva fyra saker på en gång, och det blir svårt att säga vem som får ändra vad.

Om du i stället börjar med att fråga vad för sorts information något är, faller platsen nästan ut av sig själv. Inom datahantering är det här en vedertagen indelning. Stamdata, transaktionsdata och härledd data är olika sorter som hanteras på olika sätt, även om de ligger i samma system.

## De tio sorterna

| Sort | Vad det är | Vem skriver | Hur den ändras | Vem läser | Hos mig |
|---|---|---|---|---|---|
| **Original** | Det du får utifrån, i den form det kom | Någon annan, du laddar bara ned | Aldrig, behålls som kvitto | Den som behöver kontrollera något | Kurslitteratur och gamla tentor som PDF |
| **Regler** | Hur Claude ska bete sig, i lager | Du, gärna efter förslag från Claude | Sällan, och då med avsikt | Alla projekt, i början av varje chatt | Projektinstruktioner, CLAUDE.md, fliken Regler |
| **Profil** | Vem du är: hur du lär dig, erfarenhet, fakta | Den som har gjort en utvärdering | Sällan | Projekt som behöver känna dig | Fliken Profil |
| **Bearbetat material** | Det som tagits fram ur originalen så att Claude kan använda det | Claude, vid uppsättningen | Sällan, görs om om originalet ändras | Projektet det hör till | Kursmapparna i Markdown |
| **Anteckningar och idéer** | Tankar som inte är uppgifter eller resultat än | Du, eller Claude när du tänker högt | När en tanke dyker upp | Du och projekt som behöver tankarna | Fliken Anteckningar |
| **Resultat** | Det som produceras: en plan, ett CV, en rapport | Projektet där arbetet görs | Ofta medan det arbetas på, sedan låst med datum | Du, och ibland andra | Pluggplaner, CV |
| **Läge** | Senaste läget i ett område, kort | Området självt, och bara det | Varje gång något händer | Andra områden och dina vyer | Kursens rad i fliken Plugg |
| **Uppgifter** | Saker som ska göras | Flera, men var och en sina egna rader | Hela tiden | Du och de schemalagda uppgifterna | Fliken Att göra |
| **Logg** | Vad som har hänt, en rad per händelse | Den som gjorde det | Växer, men gamla rader rörs aldrig | Den som vill se historik | Fliken Plugglogg |
| **Vy** | Ett sätt att visa det andra | Ingen, räknas fram | Följer med det den visar | Du | Översikten, morgonbrevet |

Minnet passar inte i någon av lådorna. Claude sparar det som verkar viktigt, och då blandas regler, profil och läge. Min regel är att minnet bara får innehålla det som saknar ett annat hem, plus pekare dit resten finns. Det är en regel jag prövar, inte en etablerad standard.

## Tre frågor som avgör var något ligger

För varje sort ställer jag samma tre frågor.

**Vem skriver?** Har en sort bara en skrivare kan den ligga där skrivaren arbetar. Kursens läge skrivs av kursprojektet och kan därför ligga i ett gemensamt ark, men bara på kursens rad. Har en sort många skrivare, som uppgifter, behövs regler för vem som får skriva vad.

**Hur ändras den?** Original ändras aldrig och kan ligga var som helst där de är säkra. Regler ändras sällan och med avsikt, så de ska ligga där du ser exakt vad som står. Uppgifter och läge ändras hela tiden och behöver ett format där en rad i taget kan ändras utan att resten påverkas, som ett kalkylark.

**Vem läser?** Det är den viktigaste frågan. Det som bara Claude läser ska ligga där det är billigast och tydligast för Claude. Det som människor läser ska ligga där det går att öppna och dela. Det som flera projekt läser ska ligga på ett gemensamt ställe som alla når. Det är den frågan som leder till ett second brain i [kapitel 04](04-hur-systemet-vaxer.md).

## Dela resultat, inte innehåll

Områden behöver ibland något från varandra. Där är min tanke att ett område delar sitt resultat, inte sitt innehåll.

Ta privatekonomin. Det är ett område jag arbetar *på*: jag går igenom utgifter, letar efter mönster och försöker göra det bättre. Där behöver Claude hela underlaget. Säg sedan att jag planerar en resa. Resplaneringen behöver också veta något om ekonomin, men bara vad jag har råd med. Den arbetar *utifrån* ekonomin. Man ber inte resebyrån gå igenom hushållets utgiftsvanor.

Samma information har alltså olika roll beroende på vem som tittar. Därför låter jag området jag arbetar på ta fram en kort **lägesrapport**: det andra behöver veta, med ett datum. Områden som arbetar utifrån läser bara den och ser aldrig resten. I tabellen ovan är det sorten läge.

??? begrepp "Begrepp: Lägesrapport"
    --8<-- "lagesrapport.md"

    [Se alla begrepp i ordlistan](ordlista.md#lagesrapport)

Hos mig syns det tydligast i plugget. Varje kursprojekt arbetar på sin kurs, med hela studieplanen, alla gamla tentor och allt jag har varit osäker på. När ett pass är klart skriver kursprojektet sin rad i fliken Plugg: nästa examination, läget och nästa steg, plus en loggrad. Morgonbrevet arbetar utifrån plugget. Det läser raderna för att kunna föreslå vad som är rimligt att göra en viss dag, och ser aldrig resten av kursen.

## En skrivare per dokument, många läsare

Det som håller ihop det hela är en regel. Varje dokument, eller varje del av ett dokument, har exakt en skrivare. Alla andra får läsa.

Regeln löser ett problem som annars dyker upp snabbt. Om två projekt kan skriva i samma dokument skriver de över varandra, eller så uppstår två versioner av sanningen och ingen vet vilken som gäller. Med en skrivare finns alltid ett svar på frågan "var ska jag titta?", och ett fel går att spåra till en enda källa.

Det betyder också att den som läser flaggar men inte ändrar. Ser ett projekt att något verkar fel i ett annat projekts rad säger det till mig, eller lägger ett förslag, i stället för att rätta själv. Hur förslag fungerar när flera projekt delar ett second brain står i [kapitel 04](04-hur-systemet-vaxer.md#steg-3-en-forvaltare).

Varje rad har dessutom ett datum. Då kan den som läser se hur gammal uppgiften är, och morgonbrevet kan skriva att en kursrad inte har uppdaterats på länge i stället för att behandla den som aktuell.

??? info "Undantag som hålls smala"
    Alla regler har undantag. Hos mig skriver både projekten och en schemalagd mejlkoll i uppgiftslistan, eftersom mejlkollen ser inkorgen först. Undantaget hålls smalt: mejlkollen läser om en rad precis innan den ändrar den, ändrar bara status, datum och kommentar, och tar aldrig bort något. Ett undantag som inte har skrivna gränser blir snabbt en ny regel som ingen bestämt.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i ditt viktigaste projekt, eller i förvaltaren om du har en.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/03-tio-sorters-information.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du vet om mig och mina projekt, och fråga bara om det som saknas.
    Gå igenom vad jag har i projektet och sortera det efter de tio sorterna. Visa var samma sak står på flera ställen, eller där ett dokument rymmer flera sorter.
    Föreslå sedan det minsta steget som löser det som skaver mest.
    Ställ en fråga i taget.
    ```

??? info "Källor"
    - DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*, 2:a upplagan (2017). Indelningen i stamdata, referensdata, transaktionsdata och metadata.
    - Tiago Forte, *Building a Second Brain* (2022). Anteckningar och idéer som kärnan i ett second brain.

Nästa: [Kapitel 04: Hur systemet växer](04-hur-systemet-vaxer.md)
