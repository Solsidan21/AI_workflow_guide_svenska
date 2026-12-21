---
granskad: 2026-12-21
hide:
  - navigation
  - toc
---

# Mitt system

*En överblick över mitt eget AI-system i december 2026, medan jag bygger den. Ingen mall: vill du välja vad du ska bygga, utgå från [exemplen](index.md#vad-vill-du-bygga).*

!!! abstract "Kort version"
    - I mitten ligger ett **second brain**, ett privat repo på GitHub som ett eget projekt, **förvaltaren**, håller ordning på.
    - Runt det arbetar några projekt och schemalagda uppgifter. De läser second brain, skriver sitt eget läge och lämnar förslag på resten.
    - Utanför ligger tjänsterna, som mejl, kalender och Drive. Varje tjänst nås genom en **koppling**.
    - Schemalagda uppgifter hittar aldrig på.
    - Det är under arbete. Ett projekt är planerat och står streckat.

## Så ser det ut

Second brain får bara det som projekten och uppgifterna skriver dit. Inga linjer går från tjänsterna rakt in i mitten. Det är skillnaden mot ett system där allt som kommer in landar på samma ställe.

--8<-- "min-setup/n1.html"

- **Projekten** äger varsitt område: plugget med ett projekt per kurs, karriären, vardagen, ombyggnader av själva systemet och förvaltaren som äger strukturen i second brain.
- **Second brain** är Markdown-filer, en fil per ämne, och en fil överst säger var allt finns. Uppgifterna är ärenden (issues) i samma repo, så att varje uppgift kan ändras och bockas av för sig. Varje ändring av filerna går genom en automatisk kontroll och syns i historiken.
- **De schemalagda uppgifterna**, som morgonbrevet, hör till vardagen men läser läget i alla områden.

Fram till december 2026 var second brain ett Google-ark med en flik per sort. Varför jag bytte, och varför jag rekommenderar ett repo från början, står i [kapitel 06](06-var-saker-ligger.md#varfor-ett-repo-for-second-brain).

Hur ett sådant system växer steg för steg står i [kapitel 04](04-hur-systemet-vaxer.md#sa-vaxte-mitt-fram). Hur ett projekt ser ut inifrån visar exemplen, till exempel [Plugget](kursprojekt.md).

## Regeln "hitta aldrig på"

Alla schemalagda uppgifter får bara påstå det som syns i källorna. Har en rad inte uppdaterats står det så. Ett morgonbrev som ibland ljuger om läget är värre än inget brev, eftersom jag då måste kontrollera allt.

---

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt som håller koll på helheten, eller i ditt viktigaste projekt om du bara har ett.

    ```text
    Läs det här kapitlet ur en guide om AI-arbetsflöden: https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/docs/09-mitt-system.md
    Guiden beskriver en persons AI-system och är inget facit. Mitt system ska inte se ut som det i guiden.
    Hjälp mig att rita upp vilka projekt, listor och schemalagda uppgifter jag har och vem som skriver var.
    Jämför sedan med kapitel 03 till 06 och visa de två eller tre största skillnaderna. Ändra inget förrän jag sagt ja.
    Ställ en fråga i taget.
    ```

## Exemplen i samma form

Exemplen är ritade på samma sätt, med zoom in i projekten: [Plugget](kursprojekt.md), [Jobbet](jobbprojekt.md), [Eget företag](eget-bolag.md) och [Privatlivet](privatliv.md).

Nästa: [Kapitel 08: Individanpassad inlärning](10-individanpassad-inlarning.md)
