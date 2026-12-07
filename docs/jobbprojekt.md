# Skapa ett jobbprojekt

*Ett projekt för ett uppdrag eller en roll, med underlaget i en form som Claude läser bra. Samma upplägg som en kurs, med jobbets regler.*

!!! abstract "Kort version"
    - Kolla först vad din arbetsgivare tillåter, och använd jobbets konto om det finns ett.
    - Skapa ett projekt för uppdraget, kunden eller rollen och klistra in prompten nedan.
    - Underlaget görs om till Markdown en gång. Originalen ligger kvar där de ligger.
    - Ditt eget system hålls skilt från jobbets.

---

## Känner du igen dig?

- Du klistrar in **samma bakgrund om kunden eller uppdraget** i början av varje chatt.
- Du laddar upp **PDF:er**, som riktlinjerna, mallen eller förra rapporten, om och om igen.
- Claude skriver bra, men **inte i ert format eller med era begrepp**.
- Underlaget ligger i **mejl, OneDrive och tre olika mappar**, och du klistrar in det bit för bit.
- Du är den enda i teamet som använder AI på riktigt, och **ingen annan kan ta över** det du byggt.

Det är samma problem som för en student med PDF:er: Claude får underlaget på nytt varje gång, i en form som inte är gjord för den.

## Först: vad får du göra?

| Fråga | Varför |
|---|---|
| Har arbetsplatsen regler för AI? | De gäller före allt i den här guiden. Fråga din chef om du inte vet. |
| Har jobbet ett eget konto, till exempel Claude Team eller Enterprise? | Använd det för jobbet. Lägg inte kunders eller kollegors uppgifter i ditt privata konto. |
| Vilket underlag får du kopiera till en mapp på datorn? | Det som inte får flyttas läser Claude där det ligger, om det går, eller inte alls. |

## Så gör du

1. **Skapa ett projekt** och döp det efter uppdraget, kunden eller rollen. Lägg inte in några filer eller instruktioner än.
2. **Klistra in prompten** i en ny chatt i projektet. Stryk det som inte stämmer och fyll i resten.

<div class="startprompt" markdown>

```text
Jag vill bygga vidare på mitt upplägg. Läs AI-workflowguide på svenska:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/llms-full.txt
Guiden beskriver en persons upplägg och är inget facit.
Utgå från hur jag arbetar i dag, fråga var det skaver och föreslå ett nästa steg.
Ställ en fråga i taget.

Det här vill jag göra:
Sätta upp ett projekt för mitt jobb. Läs och följ instruktionerna här:
https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/fokusprojekt.md

Bakgrund:
- Mall: jobbprojekt
- Projektet är: nytt och tomt / redan i bruk, med filer uppladdade
- Uppdraget, kunden eller rollen:
- Arbetsplatsens regler för AI, om jag vet dem:
```

</div>

Claude frågar vad som är tillåtet innan den rör något, säger vad du ska samla och skriver projektets instruktioner sist.

## Det här får du

- **Underlaget som Markdown**: riktlinjer, mallar och det uppdraget bygger på. Det är uppdragets [project brain](ordlista.md#project-brain).
- **Instruktioner** med era begrepp, ert format och vad Claude inte får göra.
- **En prompt** för din första riktiga arbetschatt.

## Ditt eget och jobbets

Det som gäller dig som person, till exempel hur du vill ha svar och vad du håller på med privat, hör till ditt eget system. Det som gäller jobbet stannar på jobbet. Inget kopieras mellan dem.

När fler på jobbet vill arbeta så här behöver ni en gemensam nivå, ett company brain. Hur det kan se ut visar [exemplet med ett bolag](exempel-ett-bolag.md). Fler mallar för arbetslivet finns i [bilagan](bilaga-arbetsliv.md).

??? begrepp "Begrepp: Project brain"
    --8<-- "project-brain.md"

    [Se alla begrepp i ordlistan](ordlista.md#project-brain)
