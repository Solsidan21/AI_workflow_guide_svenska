---
granskad: 2026-12-21
---

# Kapitel 08: Individanpassad inlärning

*En kurs är byggd för en genomsnittlig student. Med AI kan vägen formas efter hur just du lär dig, medan målen ligger kvar.*

!!! abstract "Kort version"
    - Börja med en karta över kursen, inte med uppgifterna.
    - Läs i den ordning begreppen bygger på varandra, och be om konkreta bilder.
    - Regler i projektet tvingar fram förståelse i stället för memorering.
    - Gamla tentor är testet, och loggen beskriver vad som gick fel.

---

## Problemet med den genomsnittliga studenten

Jag lär mig nerifrån och upp och har svårt att acceptera en regel innan jag förstår varför den gäller. När en bit saknas memorerar jag, och det håller inte till nästa kurs. Kursen, tentan och boken är desamma för alla. Det jag kan ändra är vägen: ordningen, förklaringarna och vad som följs upp.

Förr tog jag en skärmbild av en uppgift och fick en korrekt lösning med en metod kursen inte använde. Efter femton minuter med en föreläsnings-PDF fungerade det, och nästa dag hade Claude glömt allt. Felet låg inte i modellen utan i att den saknade kursens material, regler och minne.

Exemplet nedan är [Flervariabelanalys](https://github.com/Solsidan21/Flervariabelanalys_ht26), som ligger öppet på GitHub.

## Steg 1: kartläggning före uppgifter

Innan jag räknar något går Claude och jag igenom hur kapitlen hänger ihop. [Kapitelguiden](https://github.com/Solsidan21/Flervariabelanalys_ht26/blob/main/01_kursmaterial/kapitelguide.md) och en [sammanfattning per kapitel](https://github.com/Solsidan21/Flervariabelanalys_ht26/blob/main/06_bokinnehall/kap_13_partiella_derivator.md) ger en kedja jag kan hålla i huvudet. Uppgifterna kommer sist, som test.

## Steg 2: ordning efter begreppens beroenden

Jag flyttade Taylors formel före kritiska punkter, eftersom testet för extremvärden bygger på den. Annars får jag en regel utan skäl. Be Claude lista vilka begrepp i din kurs som förutsätter vilka, och se var boken går emot den ordningen.

## Steg 3: konkreta bilder

Gradienten klickade när jag tänkte på ett berg: nivåkurvorna är höjdkurvor, och gradienten pekar brantast uppför. En bild som är nästan rätt kan ge ett fel som sitter kvar, så varje bild prövas mot en riktig uppgift.

## Steg 4: regler som tvingar fram förståelse

I kursens [CLAUDE.md](https://github.com/Solsidan21/Flervariabelanalys_ht26/blob/main/CLAUDE.md) står tre regler som gör mest: visa hela lösningen och motivera varje steg, definiera varje symbol, och läs kursens egen text innan en uppgift löses. Då gissar Claude inte metoden, den slår upp den. Skriv en regel varje gång något går fel.

??? begrepp "Begrepp: CLAUDE.md"
    --8<-- "claude-md.md"

    [Se alla begrepp i ordlistan](ordlista.md#claude-md)

## Steg 5: teorin precis där den behövs

Varje avsnitt i boken är en egen fil med en rubrik per sats och uppgift. "Uppgift 11 i 13.5" leder Claude rakt till rätt ställe, med teorin ovanför. Ett skript bygger [uppgiftsindexet](https://github.com/Solsidan21/Flervariabelanalys_ht26/blob/main/00_index/uppgiftsindex.md) så att det aldrig hamnar ur synk.

## Steg 6: veckoplan med mål som förmågor

Varje veckas mål är en förmåga som går att pröva, som "klassificera kritiska punkter med Hessianen", inte ett kapitelnummer. Kursprojektet skriver en lägesrapport i mitt second brain efter varje pass, och morgonbrevet föreslår hur mycket plugg dagen kräver.

## Steg 7: gamla tentor som test, misstag på felnivå

Gamla tentor visar vad som brukar komma och om en bild håller. Loggen säger inte "repetera kedjeregeln" utan vad som gick fel: "teckenfel när ekvationerna adderades". Tre likadana rader är en vana, inte ett slumpfel.

## Vad Claude gör, och vad jag gör

Claude förklarar, ger bilder och rättar. Jag räknar och tänker. Använder du upplägget för att skriva av färdiga lösningar fungerar det sämre än inget upplägg alls. Kursrepot innehåller bara kursmaterial. Det personliga ligger privat.

## Hur du kan forma ditt eget upplägg

Börja med att låta Claude intervjua dig i kursens projekt:

```text
Jag ska läsa [kurs] och vill att du hjälper mig bygga ett upplägg som
passar hur jag lär mig. Intervjua mig först, en fråga i taget. Fråga
bland annat:
1. Behöver jag förstå varför en regel gäller innan jag kan använda den,
   eller räcker det att jag ser ett exempel?
2. Lär jag mig bäst uppifrån (helheten först) eller nerifrån
   (detaljerna först)?
3. Vilken sorts förklaring har fungerat bäst för mig tidigare? Be mig
   ge ett exempel.
4. Vad är det som får mig att tappa intresset?
5. Vad brukar gå fel när jag räknar: slarvfel, saknad förståelse, tid?
6. Hur ska jag veta att jag har förstått något?
Sammanfatta svaren i ett utkast till regler som jag kan lägga i en
CLAUDE.md för kursen.
```

Välj sedan det som passar:

| Om du känner igen dig i det här | Prova det här |
|---|---|
| Du kastas runt av ordningen i boken | Be om en kartläggning av kursen först och en ordning efter begreppens beroenden |
| Du accepterar inte en regel utan skäl | Lägg in "motivera varje steg" och "definiera varje symbol" i CLAUDE.md |
| Du lär dig av bilder | Skriv ned de bilder som fungerat, och be om en bild när ett begrepp inte klickar |
| Du tappar tid på att leta | Dela upp boken i en fil per avsnitt med ankare per uppgift |
| Du repeterar fel saker | Logga misstag på felnivå och låt nästa pass bygga på dem |
| Du vet inte om du har förstått | Skriv veckomål som förmågor och testa mot gamla tentor |

Börja med det som stör dig mest. En enda regel räcker som start.

## Samma tänk när du lär dig ett jobb

Kartläggningen blir en genomgång av rollen, fulltexten blir de interna dokumenten, veckomålen blir vad du ska kunna efter första månaden och tentorna blir tidigare projekt. Se [Jobbet](jobbprojekt.md).

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som kapitlet gäller, eller i ett projekt som håller koll på helheten om du har ett. Har du inget projekt än, börja med [set-up-sessionen](kom-igang.md).

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/10-individanpassad-inlarning.md
    Guiden beskriver en persons upplägg och är inget facit. Ta det som passar mig.
    Utgå från det du redan vet om mig i det här projektet och fråga bara om det som saknas.
    Fråga hur jag lär mig bäst, vad jag har svårt för och vilken kurs eller vilket ämne jag vill börja med.
    Hjälp mig sedan att skriva ett första utkast till en personlig beskrivning och några regler för mitt eget upplägg.
    Ställ en fråga i taget innan du föreslår något.
    ```

Nästa: [Kapitel 09: Modellerna och tröskeln](11-modellerna-och-troskeln.md)
