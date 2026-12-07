# Börja med ditt bolag

*Börja med ett arbetsflöde, inte med hela bolaget. Det gemensamma växer fram när fler behöver samma sak.*

!!! abstract "Kort version"
    - Välj **ett arbetsflöde** som tar mycket tid, till exempel offerter, kundfrågor eller rapporter.
    - Skapa ett projekt för det och klistra in prompten nedan. Underlaget blir Markdown, med originalen kvar som kvitton.
    - När fler i bolaget behöver samma regler och underlag blir det bolagets **company brain**.
    - Varje person har kvar sitt eget system. Bolaget äger bara det gemensamma.

---

## Känner du igen dig?

- Du laddar upp **PDF:er** eller klistrar in samma offertmall, prislista eller kundinfo i chatten varje gång.
- Det viktigaste om hur ni gör sitter **i ditt huvud och i din mejl**.
- De anställda använder AI **var för sig**, med olika verktyg och olika resultat.
- Ni betalar för **flera AI-tjänster** som gör ungefär samma sak.
- Ett svar från Claude är bra, men **ingen vet vilket underlag det bygger på**.

## Så gör du

1. **Välj ett arbetsflöde.** Det som tar mest tid eller där misstag kostar mest. Bara ett.
2. **Skapa ett projekt** och döp det efter arbetsflödet. Lägg inte in några filer eller instruktioner än.
3. **Klistra in prompten** i en ny chatt i projektet. Stryk det som inte stämmer och fyll i resten.

<div class="startprompt" markdown>

```text
Jag vill bygga vidare på mitt upplägg. Läs AI-workflowguide på svenska:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/llms-full.txt
Guiden beskriver en persons upplägg och är inget facit.
Utgå från hur jag arbetar i dag, fråga var det skaver och föreslå ett nästa steg.
Ställ en fråga i taget.

Det här vill jag göra:
Sätta upp ett projekt för ett arbetsflöde i mitt bolag. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md

Bakgrund:
- Mall: bolagsprojekt
- Projektet är: nytt och tomt / redan i bruk, med filer uppladdade
- Bolaget, hur många vi är och vilket konto vi har:
- Arbetsflödet:
```

</div>

## Från ett projekt till ett company brain

| Steg | Vad som händer |
|---|---|
| **Ett arbetsflöde** | Ett projekt med underlaget som Markdown, originalen som kvitton och regler för hur Claude arbetar. Det är arbetsflödets [project brain](ordlista.md#project-brain). |
| **Fler arbetsflöden** | Samma regler behövs på flera ställen, till exempel tonen mot kunder och den grafiska profilen. De flyttar till en gemensam plats. |
| **Fler personer** | Den gemensamma platsen blir bolagets company brain, med en skrivare per del och någon som förvaltar den. Varje person har kvar sitt eget system. |

Samma steg som för en person i [hur systemet växer](04-hur-systemet-vaxer.md), fast med ett bolag. Hur det kan se ut fullt utbyggt, med vem som skriver vad och var det kan ligga, visar [exemplet med ett bolag](exempel-ett-bolag.md).

## Du är också en person

Det du som ägare vill ha för egen del, som din kalender, dina privata projekt och hur du vill ha svar, hör till ditt eget system och inte till bolagets. Börja gärna där med [setup-prompten](kom-igang.md).

??? begrepp "Begrepp: Project brain"
    --8<-- "project-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#project-brain)
