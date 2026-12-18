# TheKingdomServer pack

De resource pack van TheKingdomServer: alle server-packs samengevoegd in één zip.
De zip zelf staat niet in de repo maar bij **Releases**, want GitHub accepteert geen bestanden van meer dan 100 MB in een repo.

## Huidige versie

| Versie | Bestand | SHA-1 |
|---|---|---|
| v2 | `TheKingdomServer-ALL-in-one-v2.zip` | `0c7fbc66e74b4811b2980e9c4bafd0cd539fec5d` |

Downloadlink voor de server:

```
https://github.com/CanopiiDev/TheKingdomServer-pack/releases/download/v2/TheKingdomServer-ALL-in-one-v2.zip
```

De link werkt alleen als deze repo **Public** is (Settings → General → Danger Zone → Change visibility).
Bij een private repo kunnen spelers de pack niet downloaden.

## In de server zetten

Stop de server en zet dit in `server.properties`:

```properties
resource-pack=https://github.com/CanopiiDev/TheKingdomServer-pack/releases/download/v2/TheKingdomServer-ALL-in-one-v2.zip
resource-pack-sha1=0c7fbc66e74b4811b2980e9c4bafd0cd539fec5d
require-resource-pack=true
resource-pack-prompt={"text":"De TheKingdomServer pack is nodig om mee te spelen!","color":"gold"}
```

Start daarna de server weer.

## Een nieuwe versie uitbrengen

1. Ga naar **Releases → Draft a new release**.
2. Maak een nieuwe tag, bijvoorbeeld `v3`.
3. Sleep de nieuwe zip in het upload-vak en klik **Publish release**.
4. Zet in `server.properties` de nieuwe link en de nieuwe SHA-1. De SHA-1 bereken je zo:
   - Windows (PowerShell): `Get-FileHash bestand.zip -Algorithm SHA1`
   - Mac/Linux: `sha1sum bestand.zip`
5. Werk de tabel hierboven bij en herstart de server.

Zonder nieuwe SHA-1 blijven spelers de oude pack gebruiken.

**Tip:** geef de zip in elke release dezelfde naam, bijvoorbeeld `TheKingdomServer-pack.zip`.
Dan blijft deze link altijd naar de nieuwste versie wijzen, en hoef je bij een update alleen de SHA-1 aan te passen:

```
https://github.com/CanopiiDev/TheKingdomServer-pack/releases/latest/download/TheKingdomServer-pack.zip
```

## Samenvoegen

De pack wordt gemaakt met `tools/pack-merger/merge_packs.py` uit de
[Kingdom_Disguises-Mod](https://github.com/CanopiiDev/Kingdom_Disguises-Mod) repo.
Zie de README daar voor hoe je packs samenvoegt.
