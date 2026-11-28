<p align="center">
  <img src="../neo/res/mipmap-nodpi/app_icon.png" width="110" alt="NeoTube Icon">
</p>

<h1 align="center">NeoTube</h1>

<p align="center">
  <b>SmartTube mit modernem Design für Android TV</b><br>
  Werbefrei · SponsorBlock · aktualisiert sich selbst
</p>

<p align="center">
  <a href="https://github.com/powl999/SmartTube/releases/tag/neo-latest"><img src="https://img.shields.io/github/release-date/powl999/SmartTube?label=letztes%20Update&color=4F7DFF" alt="Letztes Update"></a>
  <a href="https://github.com/powl999/SmartTube/actions/workflows/neotube.yml"><img src="https://img.shields.io/github/actions/workflow/status/powl999/SmartTube/neotube.yml?label=Build" alt="Build"></a>
  <a href="https://github.com/yuliskov/SmartTube"><img src="https://img.shields.io/badge/basiert%20auf-SmartTube-8B5CF6" alt="basiert auf SmartTube"></a>
</p>

<p align="center">
  <img src="../neo/screenshots/home.jpg" width="49%" alt="Startseite">
  <img src="../neo/screenshots/player.jpg" width="49%" alt="Player">
</p>

---

## Was ist NeoTube?

NeoTube ist ein Fork von [SmartTube](https://github.com/yuliskov/SmartTube) (von yuliskov). Alle Funktionen
des Originals bleiben erhalten – nur das Aussehen ist neu:

- 🎨 **Modernes dunkles Design**: Navy statt Grau, abgerundete Karten, klare moderne Schrift
- 🌈 **8 Farbschemata**: Blau, Türkis, Koralle, Violett, Silber – plus OLED-Varianten mit echtem Schwarz
- ▶️ **Neuer Player**: weicher Verlauf, Fortschrittsbalken in Akzentfarbe, deutlicher Fokus auf den Buttons
- 🌀 **Neuer Lade-Spinner** beim Puffern (Kometenschweif in der Akzentfarbe)
- ✨ **Sanfte Animationen**: Übergänge zwischen Seiten, Einstellungs-Panel gleitet herein, Karten-Zoom
- 🔄 **Automatische Updates**: neue SmartTube-Versionen werden täglich übernommen

NeoTube installiert sich **neben** dem Original-SmartTube (eigener Paketname `org.smarttube.neo`).

<p align="center">
  <img src="../neo/screenshots/sidebar.jpg" width="49%" alt="Seitenleiste">
  <img src="../neo/screenshots/scheme-coral.jpg" width="49%" alt="Farbschema Koralle">
</p>

## Installation

1. Auf dem Fernseher die App **Downloader** (by AFTVnews) aus dem Play Store installieren.
2. In Downloader diese Adresse eingeben:
   ```
   https://github.com/powl999/SmartTube/releases/download/neo-latest/neotube_armeabi-v7a.apk
   ```
3. Installieren (beim ersten Mal „Unbekannte Apps installieren“ für Downloader erlauben).

<details>
<summary>Andere Geräte / Installation per ADB</summary>

| Datei | für |
|---|---|
| `neotube_armeabi-v7a.apk` | fast alle Android-TV-Geräte (empfohlen) |
| `neotube_arm64-v8a.apk` | 64-Bit-Geräte ohne 32-Bit-Unterstützung |
| `neotube_x86.apk` | Emulatoren / x86 |
| `neotube_universal.apk` | alles in einem (größer) |

```bash
adb connect <TV-IP>:5555
adb install neotube_armeabi-v7a.apk
```
Alle Dateien: [Release „neo-latest“](https://github.com/powl999/SmartTube/releases/tag/neo-latest)
</details>

## Updates

NeoTube prüft beim Start selbst auf Updates. Ist eins da, erscheint oben in der Seitenleiste der Eintrag
**„Update“** → *Update installieren*. Einstellungen und Login bleiben erhalten.

Ein GitHub-Workflow holt jeden Tag die neueste SmartTube-Version, kombiniert sie mit dem NeoTube-Design
und veröffentlicht den Build als Release [`neo-latest`](https://github.com/powl999/SmartTube/releases/tag/neo-latest).

## Design anpassen

**In der App:** *Einstellungen → Oberfläche → Farbschema* (danach App neu starten).
Unter *Oberfläche* lassen sich außerdem Kartengröße, UI-Skalierung und Kartenstil einstellen.

**Im Code:** Alle Farben stehen in [`neo/scripts/gen_schemes.py`](../neo/scripts/gen_schemes.py).
Details zum Aufbau stehen in [`neo/README.md`](../neo/README.md).

## Einstellungen vom Original übernehmen

Im Original-SmartTube: *Einstellungen → Sichern/Wiederherstellen → Sichern*.
Danach in NeoTube: *Einstellungen → Sichern/Wiederherstellen → Wiederherstellen*.

## Credits & Lizenz

- Basierend auf [SmartTube](https://github.com/yuliskov/SmartTube) von **yuliskov** und allen Mitwirkenden – vielen Dank!
  Fehler, die nicht mit dem Design zu tun haben, bitte beim Original melden.
- Lizenz: [MIT](../LICENSE), wie das Original.
- NeoTube steht in keiner Verbindung zu Google oder YouTube.
