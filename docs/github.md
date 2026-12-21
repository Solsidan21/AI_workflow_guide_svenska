---
granskad: 2026-12-21
---

# GitHub från noll

*För dig som aldrig har använt GitHub och vill ha ett second brain som du når överallt. Du behöver inte kunna programmera.*

!!! abstract "Kort version"
    - Ett **repo** är en mapp på nätet som minns varje ändring. GitHub är tjänsten där den ligger.
    - Ditt second brain blir några textfiler i ett privat repo. Claude skriver dem, du bestämmer.
    - Du gör fyra saker en gång: skaffar ett konto, skapar ett privat repo, kopplar GitHub till Claude och låter Claude skriva första versionen.
    - Räkna med en kvart. Konto och privata repon är gratis.

---

## Behöver jag GitHub?

**Har du ett projekt: nej.** En mapp på datorn eller filerna i projektet räcker, till exempel för en kurs.

**Delar flera projekt samma sak: ja, det är det jag rekommenderar.** Då behöver du ett [second brain](04-hur-systemet-vaxer.md#steg-2-ett-second-brain), och ett privat repo gör tre saker som en mapp på datorn inte gör:

- **Varje projekt läser samma fil**, även från mobilen och i schemalagda uppgifter när datorn är avstängd.
- **Varje ändring finns kvar.** Du ser vad som ändrades och när, och kan gå tillbaka om Claude skrev fel.
- **Det är vanliga textfiler som du äger.** Du kan ladda ned dem, eller låta en annan AI läsa dem.

Vill du inte ha ett konto till fungerar [en mapp på datorn](#om-du-inte-vill-ha-github) med samma filer.

**På jobbet** håller du dig till de verktyg arbetsplatsen tillåter. Ditt eget repo är för det som handlar om dig, inte för bolagets uppgifter.

## Orden du stöter på

| Ordet | Vad det betyder |
|---|---|
| **Repo** (repository) | En mapp med historik. Den kan vara privat eller publik. |
| **Commit** | En sparad ändring, med en rad om vad som ändrades. |
| **Gren** (branch) | En kopia att arbeta i, så att huvudversionen är orörd tills ändringen är klar. Huvudversionen heter `main`. |
| **Pull request** | Ett förslag: "här är ändringen, ska den in i huvudversionen?" Du läser och trycker på Merge, eller säger åt Claude att göra det. |
| **Ärende** (issue) | En uppgift i repots egen lista. Kan bli din att göra-lista senare. |

Du behöver inte kunna dem utantill. Det räcker att veta att en pull request är ett förslag och att gamla versioner finns kvar.

## Så gör du, en gång

### 1. Skaffa ett konto

Gå till [github.com/signup](https://github.com/signup). Slå på [tvåstegsverifiering](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication) direkt, eftersom ditt second brain ska ligga där.

### 2. Skapa ett privat repo

Gå till [github.com/new](https://github.com/new). Döp det till `second-brain`, välj **Private** och slå på **Add README**. Skapa det. Kontrollera att det står Private bredvid namnet.

### 3. Koppla GitHub till Claude

Gå till [claude.ai/connect-github](https://claude.ai/connect-github) och logga in på GitHub. När du får frågan om Claudes GitHub-app: installera den, och välj bara repot `second-brain`. Du kan lägga till fler repon senare.

### 4. Låt Claude skriva första versionen

Klistra in prompten längst ned på sidan i det projekt du använder mest. Claude frågar vad projekten delar, skriver filerna och ger dig raden som varje projekt ska ha i sina instruktioner.

## Vem kan läsa och vem kan skriva?

| Var du arbetar | Läser repot | Skriver i repot |
|---|---|---|
| **Ett klassiskt projekt** | Ja, när du har lagt till repot i projektets kontext. Tryck på Sync när filerna har ändrats. | Nej. Claude föreslår texten, och du lägger in den. |
| **Ett projekt med koordinator** | Ja, när repot är tillagt i projektet. Varje ny tråd hämtar det senaste. | Ja, som en gren och en pull request |
| **Claude Code**, på webben eller datorn | Ja | Ja, som en gren och en pull request |

Du kan också ändra en fil själv: öppna den på github.com, tryck på pennan, skriv och välj **Commit changes**.

## Om något blir fel

Ändringar försvinner inte. Varje fil har en historik, och Claude kan ta tillbaka en gammal version: "Ta tillbaka profil.md som den var i förrgår." Det du ska se upp med är vad du lägger in. Lösenord och nycklar hör inte hemma i ett repo, inte ens ett privat: [Dina uppgifter och säkerhet](sakerhet.md#vad-lagger-jag-aldrig-in).

## Om du inte vill ha GitHub

Gör samma filer i en mapp på datorn, till exempel `Projects/second-brain/`, och koppla mappen i Claude-appen på datorn. Det fungerar så länge du sitter vid den datorn. Filerna är desamma, så vill du nå dem från mobilen senare laddar du upp dem i ett privat repo som de är.

---

!!! info "Läget december 2026"
    - GitHubs gratiskonto har obegränsat antal privata repon.
    - Claude Code på webben och projekt med koordinator kräver Pro, Max, Ultra eller Team, eller Enterprise med en plats som har Claude Code. På Team och Enterprise slår en ägare på GitHub-kopplingen.

    Källor, lästa 21 december 2026: [GitHubs planer](https://docs.github.com/en/get-started/learning-about-github/githubs-plans), [skapa ett repo](https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories), [GitHub i Claude](https://support.claude.com/en/articles/10167454-use-the-github-integration), [Claude Code i molnet](https://code.claude.com/docs/en/web-quickstart) och [projekt i Claude](https://code.claude.com/docs/en/claude-projects). Det ändras, kontrollera själv.

!!! tip "Gör det med din Claude"
    Klistra in det här i en ny chatt i det projekt du använder mest.

    ```text
    Hjälp mig sätta upp ett second brain som mina projekt delar. Läs och följ instruktionerna här:
    https://raw.githubusercontent.com/Solsidan21/AI_workflow_guide_svenska/main/setup/second-brain.md

    Bakgrund:
    - Mina projekt:
    - Det som behövs i flera av dem:
    - Mitt repo på GitHub, om jag har skapat det:
    ```
