# Übergabe: Wohnung W21b.2 (Haus 21b) – Einrichtung und Küche

Stand: 31.12.2026. Dieses Dokument fasst den bisherigen Planungsstand zusammen, damit in einem Claude-Projekt weitergearbeitet werden kann. Alle Maße darin sind **vorläufig** (aus dem Grundriss des Bauträgers und aus Fotos abgeleitet, Toleranz ca. ±3 cm, Installationen ca. ±20 cm). Die Wohnung wurde inzwischen ausgemessen; die gemessenen Werte werden im neuen Chat eingegeben (Messliste, Abschnitt 5).

---

## 1. Projekt einrichten (Schritte)

1. In Claude ein neues Projekt anlegen, Name zum Beispiel **„Wohnung W21b.2 einrichten“**.
2. Den Text aus **Abschnitt 2** in die Projektanweisungen („Instructions“) kopieren.
3. Diese Dateien ins Projektwissen hochladen:
   - `UEBERGABE_Wohnung_W21b2.md` (dieses Dokument)
   - `skizze_bemasst.png` – bemaßte Skizze der Räume
   - `einrichtung_entwurf2.png` – Einrichtungsplan Entwurf 2 mit allen Möbeln
   - `plan.py` – das Zeichenprogramm der Skizzen (damit Claude sie mit den neuen Maßen neu zeichnen kann)
   - der Original-Grundriss des Bauträgers (Bild oder PDF) und gern die Fotos der Räume
4. Im Projekt einen neuen Chat starten und die Startnachricht aus **Abschnitt 3** einfügen, ergänzt um die gemessenen Werte.

---

## 2. Projektanweisung (zum Kopieren)

```
Wir planen die Einrichtung unserer neuen Wohnung W21b.2 (Haus 21b, Erdgeschoss mit Terrasse, ca. 51,6 m² Wohnfläche). Wir sind eine Familie mit einem Kind (ca. 1 Jahr).

Im Projektwissen liegen:
- UEBERGABE_Wohnung_W21b2.md: der komplette Planungsstand (Räume, Türen, Installationen, Möbel, Küche, Kosten, Messliste, offene Punkte).
- skizze_bemasst.png und einrichtung_entwurf2.png: die bisherigen Skizzen.
- plan.py: das Python-Programm, das beide Skizzen als SVG zeichnet. Alle Raummaße stehen oben im Block MASSE, die Möbelpositionen weiter unten. Wenn du Code ausführen kannst, ändere dort die Werte und erzeuge die Skizzen neu; sonst zeichne die Skizze auf andere Weise nach.

So arbeiten wir:
- Antworte auf Deutsch, klar und knapp, mit Tabellen, wo es um Maße und Möbel geht.
- Die Maße im Übergabedokument sind vorläufig. Gemessene Werte, die wir dir geben, haben immer Vorrang. Wenn ein gemessener Wert stark abweicht (mehr als ca. 5 cm), sag uns, welche Möbel oder Abstände davon betroffen sind.
- Prüfe bei jedem Möbelvorschlag Türaufschläge, Durchgänge (mind. ca. 60 cm, Küche ca. 90 cm), Steckdosen und den freien Zugang zum Sicherungskasten.
- Möbel bevorzugt von IKEA, mit aktuellen Maßen und Preisen von ikea.com/de, wenn du sie nachsehen kannst; sonst als Schätzung kennzeichnen.
- Die Küche ist eine Mini-Küche im Low-Budget-Bereich (Anfrage bei XXXLutz Kempten und IKEA). Kühlschrank steht frei, Waschmaschine ist vorhanden und kommt unter die Arbeitsplatte.
- Ändere nur, was wir ansprechen; der übrige Plan bleibt.
```

---

## 3. Startnachricht für den neuen Chat (zum Kopieren und Ausfüllen)

```
Hallo! Bitte lies zuerst das Übergabedokument im Projektwissen.

Wir haben die Wohnung ausgemessen. Hier sind die gemessenen Werte (Nummern wie in der Messliste, Abschnitt 5 des Übergabedokuments; alles in Metern):

M01 = 
M02 = 
...

Bitte:
1. Vergleiche die gemessenen Werte mit den vorläufigen und liste alle Abweichungen als Tabelle auf.
2. Zeichne die bemaßte Skizze und den Einrichtungsplan mit den gemessenen Werten neu.
3. Prüfe, ob alle Möbel aus Entwurf 2 und die Küche noch passen, und schlage nötige Änderungen vor.
4. Passe danach die Einkaufsliste für die Küche an.
```

---

## 4. Planungsstand

### 4.1 Grundriss und Koordinaten

Die Wohnung ist ein Rechteck von ca. **6,27 m × 8,27 m** (innen). Links (Westseite, zum Treppenhaus) liegen von oben nach unten **Bad, Flur, Abstellnische (AS-Fläche) und Küchennische**. Rechts liegen oben das **Schlafzimmer** und unten das **Wohnzimmer**, beide mit Terrassentüren zur Ostseite. Davor liegt die Terrasse (2,00 × 5,00 m).

Im Programm `plan.py` gilt: Ursprung = Innenecke oben links (Bad), x nach rechts Richtung Terrasse, y nach unten Richtung Küche.

| Raum | Fläche lt. Grundriss | Maße (vorläufig) |
| --- | --- | --- |
| Bad | 4,85 m² | ca. 1,93–2,03 × 2,52 m (+ Vorwand 0,21 m oben) |
| Flur | 5,22 m² | 2,03 × 2,52 m |
| Abstellnische (AS-Fläche) | 1,05 m² | 2,03 × 0,66 m |
| Schlafen | 16,50 m² | 4,125 × 4,00 m |
| Wohnen/Kochen | 21,46 m² | Wohnen 4,125 × 4,14 m + Küchennische 2,145 × 2,15 m |
| Terrasse | 10,00 m² (anteilig 2,50) | 2,00 × 5,00 m |
| **Wohnfläche** | **51,58 m²** | |

Wände (vorläufig): Außenwand ca. 0,30 m; Wand Bad/Flur zu Schlafen/Wohnen 0,115 m; Wand Schlafen/Wohnen 0,13 m; Wand Bad/Flur 0,08 m; Wand Abstellnische/Küche 0,13 m. Raumhöhe angenommen 2,50 m.

### 4.2 Türen und Fenster (Anschläge geprüft an Grundriss und Fotos)

| Tür | Lage (vorläufig) | Öffnet |
| --- | --- | --- |
| Wohnungstür | Westwand, ab 3,45 m von der Nordwand, 1,00 m breit | in den Flur, Bänder oben (Seite Bad); offen liegt sie vor der Nische hinter der Tür |
| Badtür | Wand Bad/Flur, ab 1,10 m von der Westwand, 0,80 m | in den Flur, Bänder auf der Seite Waschbecken |
| Schlafzimmertür | Flurwand, ab 2,95 m, 0,85 m (0,20 m vor der Wohnzimmerwand) | ins Schlafzimmer, Bänder Seite Wohnzimmerwand; offen liegt sie vor der Wand zum Wohnzimmer |
| Wohnzimmertür | Flurwand, ab 4,30 m, 0,85 m (0,17 m nach der Schlafzimmerwand) | ins Wohnzimmer, Bänder Seite Schlafzimmerwand; offen liegt sie an der Sofawand |
| Terrassentür Schlafen | Ostwand, 1,95–3,05 m | nach innen, Bänder Seite Schrank (Süden) |
| Terrassentür 1 Wohnen | Ostwand, 5,20–6,27 m (1,07 m nach der Schlafzimmerwand) | nach innen, Bänder Seite Sofa |
| Terrassentür 2 Wohnen | Ostwand, 6,89–8,06 m (Wandstück 0,62 m dazwischen) | nach innen, Bänder Seite Essplatz |

### 4.3 Installationen (aus Fotos geschätzt, ±20 cm)

| Raum | Was | Wo |
| --- | --- | --- |
| Bad | bodengleiche Dusche 1,20 × 1,20 m ohne Abtrennung, Ablauf in der Mitte | an der Vorwand links |
| Bad | WC an der Vorwand | rechts, Ecke zur Schlafzimmerwand |
| Bad | Waschbecken 60 cm, daneben Schalter + 2 Steckdosen, Spiegel-Leuchtenauslass darüber | Wand zum Treppenhaus, 1,81–2,41 m; 0,40 m Abstand zur Dusche |
| Bad | Handtuchheizkörper ca. 60 cm breit | Wand zum Schlafzimmer, 20 cm nach der Türwand |
| Abstellnische | Elektro-/Medienverteiler (Sicherungskasten) oben, Revisionsklappe (Heizkreisverteiler) darunter | Westwand der Nische – **muss frei zugänglich bleiben** |
| Abstellnische | TV-/Datendose + Steckdose unten | Rückwand, nahe der Westwand |
| Flur | Gegensprechanlage + Steckdose | neben der Wohnzimmertür |
| Schlafen | Dimmer, Lichtschalter, Steckdose | neben der Zimmertür (Seite Bett) |
| Schlafen | TV-Dose + Steckdose (Foto unscharf) | Wand zum Wohnzimmer, ca. 1,7 m von der Flurwand – liegt jetzt hinter dem Schrank |
| Schlafen | Wandauslass ca. 1 m hoch | Terrassenwand, ca. 1,1 m von der Nordwand – hinter dem Babybett, mit Blinddeckel verschließen |
| Wohnen | Doppelsteckdose + Kabelauslass unten | Wand zum Schlafzimmer, ca. 1,65–1,80 m von der Flurwand |
| Wohnen | Doppelsteckdose unten, weißes Paneel oben | Terrassenwand, Wandstück neben Tür 1 (hinter der Sofa-Armlehne) |
| Wohnen | 4 Schalter / 1 Schalter | Wandstück zwischen den Terrassentüren / rechts neben Tür 2 |
| Wohnen | Deckenauslass | ca. Raummitte (nicht über dem Esstisch) |
| Küche | Wasseranschlüsse (2 Eckventile + Abfluss) | Rückwand der Nische, ca. 0,88 m von der Ecke zur Abstellnische |
| Küche | Doppelsteckdose Arbeitshöhe (Waschmaschinen-Ecke), Steckdose unten | Rückwand |
| Küche | mehrere Steckdosen auf Arbeitshöhe, Auslässe oben (Dunstabzug/Oberschrank) | Außenwand der Nische |
| Küche | Deckenauslass | über der Nische |

### 4.4 Möbel Entwurf 2 (IKEA, Preise vom Oktober 2026)

| Raum | Produkt | Maß B × T (cm) | Preis | Position |
| --- | --- | --- | --- | --- |
| Schlafen | IDANÄS Bettgestell gepolstert mit Aufbewahrung, Gunnared dunkelgrau | 170 × 224 | 549 € | Kopfteil an der Außenwand, 1,10 m von der Flurwand |
| Schlafen | VALEVÅG Matratze 160 × 200 | 160 × 200 | 279 € | im Bett |
| Schlafen | SUNDVIK Babybett + KRUMMELUR Matratze 70 × 140 | 76 × 145 | 149 € + 50 € | in der Ecke Außenwand/Terrassenwand; 0,57 m Gang zum Elternbett |
| Schlafen | HEMNES Ablagetisch graugrün | 46 × 35 | 80 € | links neben dem Bett |
| Schlafen | MALM Kommode 6 Schubladen + SKÖTSAM Wickelauflage | 160 × 48 | 159 € + 9 € | an der Flurwand, 0,45–2,05 m; 0,62 m bis zum Bett |
| Schlafen | PAX/HASVIK Kleiderschrank mit Schiebetüren | 200 × 66 | 380 € | an der Wohnzimmerwand, beginnt 0,90 m nach der Flurwand (hinter der offenen Tür) |
| Schlafen | MICKE Schreibtisch + ÖRFJÄLL Drehstuhl + FORSÅ Leuchte | 105 × 50 | 90 € + 80 € + 20 € | rechts neben dem Schrank an der Wohnzimmerwand; Notebook + Monitor |
| Wohnen | SÖDERHAMN 3er-Sofa, Gunnared beige | 198 × 99 | 499 € | an der Schlafzimmerwand, rechts bündig an der Terrassenwand; 8 cm bis Terrassentür 1 |
| Wohnen | BORGEBY Couchtisch Birke | Ø 70 | 129 € | vor dem Sofa |
| Wohnen | STOENSE Teppich | 170 × 240 | 90 € | unter Couchtisch |
| Wohnen | KALLAX 2 × 2 (Spielsachen) | 77 × 39 | 28 € | links vom Sofa an der Schlafzimmerwand |
| Wohnen | KINNAHULT Stehleuchte | Fuß Ø 30 | 60 € | zwischen KALLAX und Sofa |
| Essen | NORDVIKEN Klapptisch weiß | 74 × 74 (104) | 179 € | an der Außenwand, 0,87 m nach dem Ende der Küchenzeile |
| Essen | 2 × LISABO Stuhl Esche, ANTILOP Hochstuhl | 46 × 51 / 56 × 60 | 80 € + 19 € | links/rechts vom Tisch, Hochstuhl an der freien Seite |
| Essen | RANARP Pendelleuchte | Ø 38 | 30 € | an Haken über den Tisch |
| Flur | PAX/ÅHEIM Schrank mit Spiegeltür | 50 × 60 | 185 € | in der Nische hinter der Wohnungstür (zwischen Badwand und Türzarge) |
| Flur | TJUSIG Bank mit Schuhablage + TJUSIG Hutablage | 108 × 34 | 80 € + 30 € | Abstellnische rechts; links ca. 85 cm frei vor dem Sicherungskasten (Buggy-Parkplatz) |
| Bad | KALLAX 1 × 4 | 42 × 39 × 147 | 40 € | nach dem Handtuchheizkörper an der Schlafzimmerwand; 0,70 m frei vor dem WC |
| Terrasse | NÄMMARÖ Tisch + 2 Armlehnstühle | Tisch 63 × 75 | 170 € | Mitte der Terrasse |

Möbel ohne Küche: ca. 3.800 €. Auslaufmodelle laut IKEA („Letzte Chance“, Oktober 2026): MALM, NORDVIKEN, PAX/HASVIK-Set. Alternative für die Nische hinter der Wohnungstür: LASTARE 60 × 62 × 201 (100 €, Kleiderstange, Körbe).

### 4.5 Küche (Mini-Küche, L-Form)

| Zeile | Elemente (von der Ecke aus) |
| --- | --- |
| A, Rückwand der Nische (Wasser), Arbeitsplatte 1,515 m | Waschmaschine 60 (vorhanden) in der Ecke an der Abstellnische · Spülenschrank 60 · Auszug 20 · Blende ca. 11,5 |
| B, Außenwand, Arbeitsplatte 2,73 m (ragt ca. 0,59 m in den Wohnraum) | Eckschrank 128 (Blindecke) · Geschirrspüler 45 vollintegriert · Backofenschrank 60 mit Backofen + Kochfeld 60 (Ceran oder Induktion) · Schubladen 40 |
| Kühlschrank | freistehend, ca. 60 × 65 × 185, in der vorderen Ecke der Nische an der Wand zur Abstellnische, ragt etwas über die Wandecke hinaus; Gang zur Zeile B ca. 0,92 m; Türanschlag rechts; Steckdose fehlt dort (Elektriker) |

Unterschränke 60 cm tief, Arbeitsplatte 63,5 cm tief, Arbeitshöhe ca. 92 cm. Preisrahmen IKEA (Oktober 2026): ca. 2.150 € günstig (VEDDINGE) bzw. 3.070 € mittel (VOXTORP) inkl. neuer Geräte, ohne Lieferung (159 €) und Montage (ca. 1.190 €). Ceran-Kochfelder führt IKEA Deutschland derzeit nicht. Beratungstermin XXXLutz Kempten: 31.12.2026, 11:00 Uhr. Geräte neu nur bei gutem Paketangebot, sonst gebrauchte/geschenkte Geräte.

---

## 5. Messliste (Nummern für die gemessenen Werte)

Alle Werte in Metern, Lichtmaß von Wand zu Wand (fertige Wand, ohne Sockelleiste). „bisher“ = vorläufiger Wert aus Grundriss/Fotos.

| Nr. | Maß | bisher |
| --- | --- | --- |
| **Gesamt** | | |
| M01 | Raumhöhe | 2,50 (angenommen) |
| **Bad** | | |
| M02 | Breite: Wand Treppenhaus (Waschbecken) bis Wand Schlafzimmer | 2,03 |
| M03 | Tiefe: Vorderkante Vorwand bis Türwand | 2,52 |
| M04 | Tiefe der Vorwand (WC/Dusche) | 0,21 |
| M05 | Badtür: Abstand von der Waschbeckenwand / lichte Breite | 1,10 / 0,80 |
| M06 | Waschbecken: Abstand von der Vorwand bis Beckenkante / Beckenbreite | 1,60 / 0,60 |
| M07 | Handtuchheizkörper: Abstand zur Türwand / Breite | 0,20 / 0,60 |
| **Flur und Abstellnische** | | |
| M08 | Flurbreite: Wand Treppenhaus bis Wand Schlafen/Wohnen | 2,03 |
| M09 | Flurlänge: Badwand bis Beginn Abstellnische | 2,52 |
| M10 | Abstellnische: Tiefe / Breite | 0,66 / 2,03 |
| M11 | Nische hinter der Wohnungstür: Badwand bis Türzarge | 0,64 |
| M12 | Wohnungstür: lichte Breite | 1,00 |
| M13 | Sicherungskasten + Revisionsklappe: Abstand von der Ecke / Breite | – |
| M14 | Schlafzimmertür: Abstand von der Wohnzimmerwand / lichte Breite | 0,20 / 0,85 |
| M15 | Wohnzimmertür: Abstand von der Schlafzimmerwand / lichte Breite | 0,17 / 0,85 |
| **Schlafen** | | |
| M16 | Breite: Flurwand bis Terrassenwand | 4,125 |
| M17 | Tiefe: Außenwand bis Wohnzimmerwand | 4,00 |
| M18 | Terrassentür: Abstand von der Außenwand (Kopfteil-Wand) / lichte Öffnung | 1,95 / 1,10 |
| M19 | TV-Dose/Steckdose an der Wohnzimmerwand: Abstand von der Flurwand | ca. 1,70 |
| **Wohnen** | | |
| M20 | Breite: Flurwand bis Terrassenwand | 4,125 |
| M21 | Tiefe: Schlafzimmerwand bis Außenwand (Essplatz) | 4,14 |
| M22 | Terrassenwand: Schlafzimmerwand bis Tür 1 / Tür 1 / Wandstück / Tür 2 / Rest bis Außenwand | 1,07 / 1,07 / 0,62 / 1,17 / 0,21 |
| M23 | Steckdosen an der Schlafzimmerwand: Abstand von der Flurwand | ca. 1,65 |
| **Küchennische** | | |
| M24 | Breite der Rückwand (Wasseranschluss-Wand) | 2,15 |
| M25 | Tiefe: Rückwand bis Kante des Wandvorsprungs zum Wohnzimmer | 2,145 |
| M26 | Wasseranschluss: Abstand von der Ecke zur Abstellnische | ca. 0,88 |
| M27 | Steckdosen auf Arbeitshöhe: Abstände von der Ecke und Höhe | – |
| M28 | Herdanschlussdose vorhanden? Lage | – |
| **Terrasse** | | |
| M29 | Tiefe / Länge | 2,00 / 5,00 |

---

## 6. Offene Punkte

- Gemessene Maße einarbeiten, Skizzen neu zeichnen, Möbel prüfen.
- Kühlschrank-Steckdose in der Küchennische (Elektriker); Herdanschluss prüfen.
- Lage von TV-Dose und Steckdose im Schlafzimmer (jetzt hinter dem Schrank): Öffnung in der Schrankrückwand oder Schrank verschieben.
- Paneel an der Terrassenwand im Wohnzimmer klären (Heizpaneel? Revisionsklappe?).
- Strom am Schreibtisch (keine Steckdose in der Nähe).
- Esstisch steht nicht unter einem Deckenauslass (Haken oder versetzter Baldachin).
- Spritzschutz Dusche (Glaswand oder Vorhang), weil KALLAX im Bad nah an der offenen Dusche steht.
- Küchenangebot XXXLutz (Termin 31.12.2026) mit IKEA vergleichen.

---

## 7. Links

- 3D-Modell (Entwurf 2): https://claude.ai/artifact/4FDet3oNMQpuSoUJ3wTzx9
- Einkaufsliste Küche (Dokument): https://claude.ai/artifact/E4urmdTsoVQGYwpLUGCKtw
- KI-Bilder (Canva): Wohnzimmer https://www.canva.com/M/MAHYqTmcF80 · Schlafzimmer https://www.canva.com/M/MAHYqfTAWZc · Küche https://www.canva.com/M/MAHYqbFvYxk
