# Kapitel 09 — Mitt system

*Modellen som den ser ut hos mig i december 2026, och hur jag kom dit. Ett exempel, inte en mall.*

!!! abstract "Kort version"
    - Sex projekt, ett gemensamt ark (Second Brain), en förvaltare och tre schemalagda vyer utanför projekten.
    - Jag kom dit genom en gapanalys: nuläge, modell och skillnaden.
    - Största problemen: ett projekt hade fem roller, och samma regel stod på tre ställen.
    - Schemalagda uppgifter hittar aldrig på.

---


<div class="diagram bred" markdown="0">
<figure>
<div class="scroll"><svg viewBox="0 0 680 350" role="img" aria-labelledby="mint"><title id="mint">Mitt system i december 2026: globala instruktioner och vyer överst, sex projekt, Second Brain och datorn</title><rect class="box" x="20" y="14" width="250" height="52" rx="12"/><text class="t" x="145" y="38" text-anchor="middle">Globala instruktioner</text><text class="s" x="145" y="56" text-anchor="middle">var Second Brain finns, vad en uppgift är</text><rect class="box" x="300" y="14" width="360" height="52" rx="12"/><text class="t" x="480" y="38" text-anchor="middle">Vyer utanför projekten</text><text class="s" x="480" y="56" text-anchor="middle">morgonbrev · eftermiddagskoll · mejlkoll</text><rect class="box" x="20" y="110" width="96" height="54" rx="10" style="stroke-width:3.2"/><text class="t" x="68" y="134" text-anchor="middle" style="font-size:12.5px">Second Brain</text><text class="t" x="68" y="150" text-anchor="middle" style="font-size:12.5px">Admin</text><path class="own" d="M68 166V214"/><rect class="box" x="128" y="110" width="96" height="54" rx="10"/><text class="t" x="176" y="141" text-anchor="middle" style="font-size:12.5px">AI-System</text><path class="read" d="M164 166V214"/><path class="prop" d="M188 166V214"/><rect class="box" x="236" y="110" width="96" height="54" rx="10"/><text class="t" x="284" y="141" text-anchor="middle" style="font-size:12.5px">Karriär</text><path class="read" d="M272 166V214"/><path class="prop" d="M296 166V214"/><rect class="box" x="344" y="110" width="96" height="54" rx="10"/><text class="t" x="392" y="141" text-anchor="middle" style="font-size:12.5px">Plugg Admin</text><path class="read" d="M380 166V214"/><path class="prop" d="M404 166V214"/><rect class="box" x="452" y="110" width="96" height="54" rx="10"/><text class="t" x="500" y="134" text-anchor="middle" style="font-size:12.5px">Matematiska</text><text class="t" x="500" y="150" text-anchor="middle" style="font-size:12.5px">metoder</text><path class="read" d="M488 166V214"/><path class="prop" d="M512 166V214"/><rect class="box" x="560" y="110" width="96" height="54" rx="10"/><text class="t" x="608" y="141" text-anchor="middle" style="font-size:12.5px">Golfapp</text><path class="read" d="M596 166V214"/><path class="prop" d="M620 166V214"/><path class="read" d="M640 68V214"/><path class="rule" d="M20 216H660M20 278H660"/><text class="tb" x="340" y="242" text-anchor="middle">Second Brain, ett ark</text><text class="s" x="340" y="264" text-anchor="middle">Läs först · Att göra · Plugg · Plugglogg · Profil · Regler · Anteckningar · Självvärdering · Översikt</text><path class="faint" d="M20 300H660"/><text class="s" x="340" y="324" text-anchor="middle">Datorn: repot Plugg med en mapp per kurs, golfappens kod. Kursprojekten läser sin mapp.</text></svg></div>
<figcaption><b>Ägarkartan i december 2026</b>Tjock röd linje: Second Brain Admin äger arket. Grå streckad: läser. Tunn röd streckad: lämnar förslag eller skriver bara sina egna rader. Vyerna läser och skriver ett meddelande.</figcaption>
</figure>
</div>

## Delarna

- **Projekten** äger varsitt område: Second Brain Admin (arket), AI-System (ombyggnader och den här guiden), Karriär, Plugg Admin, ett kursprojekt och ett hobbyprojekt.
- **Second Brain** är ett Google-ark med en flik per sort. Fliken Läs först säger vem som skriver var. Andra projekt lägger förslag, förvaltaren fastställer.
- **Globala instruktioner** är en kort karta till arket, så att jag kan spara en uppgift från vilken chatt som helst.
- **Vyerna** (morgonbrev, eftermiddagskoll, mejlkoll) ligger utanför projekten eftersom de visar alla områden.
- **Skills** ägs av projektet som använder dem.
- **Datorn** har allt kursmaterial i ett repo med en mapp per kurs.

## Före och efter

| Mätt | Före | Efter |
|---|---|---|
| Ark om mig och mina uppgifter | 2 | 1 |
| Roller i det tyngsta projektet | 5 | 1 |
| Ställen som skrivs av flera utan regel | 2 | 0 |
| Schemalagda vyer inne i ett projekt | 3 | 0 |
| Ställen med regler för alla chattar | 0 | 1 |
| Metoder som skills | 0 | 3 |
| Projekt som har utvärderat sig själva | 0 | 6 |

Färre är bättre på de fyra första raderna, fler på de tre sista.

## Gapen

| Gap | Hur det var | Vad jag bestämde | Begrepp |
|---|---|---|---|
| Ett projekt hade flera roller | Hjärnan skötte vardagen, jobbsöket, idéerna och förvaltade arken | Second Brain Admin äger bara arket. Vyerna flyttar ut | Separation of concerns |
| Uppdelat efter plats, inte sort | Ett ark om mig rymde profil och regler, ett annat uppgifter, läge, logg och vy | Ett ark med en flik per sort | Normalisering |
| Ingen ägde skrivandet om mig | Två projekt skrev i arket, fast det sa att bara jag fick ändra | Förslag som rader, förvaltaren fastställer | Dataförvaltare, en skrivare per dokument |
| Samma regel på tre ställen | Instruktioner, minne och arket sa samma sak i alla projekt | Ett original, resten pekar dit. Minnet bara för det som saknar annat hem | Single source of truth |
| Utvärdering och städning saknade plats | Gjordes när jag kom att tänka på det | Självvärdering i varje projekt, förvaltaren städar det gemensamma | Balanserande återkoppling |
| Projektregler på två ställen | Instruktioner och CLAUDE.md sa delvis samma sak | CLAUDE.md beskriver materialet, instruktionerna arbetet | Samlokalisering |
| Plugget i flera repon | Kursprojekt pekade på flera repon | Ett repo med en mapp per kurs | Monorepo |

Allt gjordes i åtta steg på en dag, Second Brain först eftersom resten bygger på det.

## Brevet som en text, inte en lista

En punktlista med dagens uppgifter känns som en order. Ett brev där förslagen formuleras som "du skulle kunna" känns som hjälp. Det sprider ut nyheter mellan arbetsdelarna, peppar inte och skuldbelägger inte. Det slutar alltid med en färdig prompt för dagens första pass, så att jag slipper den tomma rutan.

## Regeln "hitta aldrig på"

Alla schemalagda uppgifter får bara påstå det som syns i källorna. Har en kursrad inte uppdaterats står det så. Ett brev som ibland ljuger om läget är värre än inget brev, eftersom jag då måste kontrollera allt.

## Mejlkollen, som får skriva

Mejlkollen körs fem gånger om dagen, bockar av punkter jag har svarat på och lägger till nya när ett mejl kräver något. I mejlen får den bara läsa. I listan läser den om raden precis innan, ändrar bara status, datum och kommentar och tar aldrig bort något.

## Koordinator och trådar

I det nya projektformatet pratar jag med en koordinator som startar en tråd för varje större uppgift. Tråden har en egen checklista och svarar när den har ett resultat eller en fråga. Koordinatorn är övermappen från [kapitel 02](02-byggstenarna.md#lager-av-regler), och varje tråd startar med bara det den behöver.

Det som inte går att ångra, som ett meddelande till någon, får jag godkänna uttryckligen. Att godkänna vem som kontaktas är inte att godkänna vad som skrivs.

## Det som inte är klart

Flera projektinstruktioner upprepar fortfarande arket, planen för plugget saknar ett bestämt hem och jobbet när alla har egna system är bara skissat. Nästa varv börjar där.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i förvaltaren, eller i ditt viktigaste projekt om du bara har ett.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/09-mitt-system.md
    Guiden beskriver en persons upplägg och är inget facit. Mitt system ska inte se ut som det i guiden.
    Hjälp mig att göra en liten gapanalys: rita upp vilka projekt, ark och schemalagda uppgifter jag har och vem som skriver var.
    Jämför sedan med kapitel 03 till 06 och visa de två eller tre största skillnaderna. Ändra inget förrän jag sagt ja.
    Ställ en fråga i taget.
    ```

??? info "Källor"
    - Stevens, Myers och Constantine, "Structured Design", *IBM Systems Journal* (1974). Separation av ansvar.
    - E. F. Codd, "A Relational Model of Data for Large Shared Data Banks" (1970). Normalisering.
    - DAMA International, *DAMA-DMBOK* (2017). Dataförvaltare.
    - Herbert Simon, "The Architecture of Complexity" (1962). Hur system delas i delar som kan ändras var för sig.

Nästa: [Kapitel 10: Individanpassad inlärning](10-individanpassad-inlarning.md)
