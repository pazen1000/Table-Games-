# Table Games — Christmas Table

## Aktueller Beschlussstand V0.6
- Browsergame, GitHub Pages, lokale rundenbasierte Mehrspielerpartie, 2–8 Menschen/CPU insgesamt, Standard 1+3. Einstellungen per Menü.
- Map: Esstisch 240 × 100 cm, vereinfachte 3D-Objekte; später Fotoimport und getrennte Map/Engine.
- 45 Sekunden, 2 Steinschleuderschüsse pro Zug, 10 LP. Sturz oder 0 LP scheidet aus. Rechts Joystick, links Toggle; Sprung, Ducken, Flach/Hoch-Regler, Flugbahn, Neutralzone bricht ab.
- Bewegungskamera V0.5 um 20 % höher; Augenperspektive sofort im Schussmodus, folgt Abschussrichtung. Nahe Hindernisse transparent, physisch unverändert; Flugbahn markiert Kollision. Steinflug Zeitlupe.
- Lebensbalken, Schadensanzeige; direkte Steine 2 LP, abgeprallt 1 LP; Umgebungsschaden energieabhängig, heiße Flüssigkeit schädigt, kalte soll rutschig sein.
- Minimap Draufsicht, vollständige Pause, eigener Spieler und Gefahren/Geschenke sichtbar; Gegner global umschaltbar.
- Pro vollständiger Runde ein angekündigter Meteorit ca. 20 × 20 cm, permanente Löcher, tödliche Einschlagzone, physikalische Kettenreaktionen.
- Pro Spielerzug ein identisches Geschenk: zufälliger ausgeglichener Pool Heilung +2 LP oder Doppeltschaden für nächste zwei Schüsse. Faire erreichbare Positionen; max. vier als vorläufiges Balancing.
- Bodenschimmer in Spielerfarbe: Radius Mensch 6 cm, CPU 12 cm.
- CPU-Züge und Meteoriten feste seitliche Übersicht; Standard normal, optional vorspulen bis Mensch dran. KI bewegt sich, sucht Deckung/Geschenke, meidet Meteoriten, bevorzugt Menschen (Gewicht 3).
- Ende beim letzten ausgeschiedenen Menschen oder einem verbleibenden Spieler, Rangliste nach Überleben, LP, Schaden bzw. Ausscheidungsreihenfolge.
- Steine hinterlassen begehbare Splitter.

## Implementierungsstand
V0.6: obige Mechaniken als vereinfachter Prototyp implementiert; JS-Syntax geprüft, Browser/iOS und Deployment nicht verifiziert. KI-Zielwahl und sichere Geschenkpositionen heuristisch, keine vollständige Wegplanung; CPU-Spulen beschleunigt 8× statt sofortiger Simulation; Splitter statisch nach Steinablauf, keine echte Bruchsimulation; Meteoritenanimation vereinfacht; Transparenz anhand Nähe, Flugbahn per Strahlprüfung. Ducken weiterhin visuell/Geschwindigkeit, kalte Rutschphysik und Fotoimport offen. 

## Offene Entscheidungen und nächste Version
- V0.7 – neue Anforderungen (beschlossen, noch nicht umgesetzt):
  - Kamera: Beim Start und im Bewegungsmodus erhöhte Avatarperspektive; Toggle Schießen muss unmittelbar in Augenperspektive wechseln, niemals in Übersicht. Nutzer meldet falschen Wechsel in V0.6; Ursache prüfen.
  - Steine dürfen intakte Tischplatte nicht durchtunneln; kontinuierliche Kollisionsprüfung bzw. geeignete Substeps. Durch echte Löcher und über Rand dürfen sie fallen. Nach fünf separaten Aufprallen zersplittern, Splitter bleiben begehbar am tatsächlichen letzten Aufprallort; Mehrfachkontakte desselben Aufpralls nicht mehrfach zählen.
  - Tischoberfläche farblich deutlich von Umgebung/Boden absetzen; Tischkante und Löcher klar erkennbar.
- Browser-/iOS-Test und Veröffentlichung weiterhin zu prüfen.
- Bekannte technische Restpunkte siehe Implementierungsstand. Nicht als erledigt behandeln.
- Jeden neuen Änderungswunsch und jede offene Entscheidung unmittelbar hier dokumentieren, auch während der Konzeptphase. Status: offen, beschlossen, umgesetzt oder verworfen; bei Verwerfen Begründung erhalten.
- Bei Versionsfreigabe alle seit der letzten Version gesammelten beschlossenen Änderungen abgleichen und umsetzen; offene oder nur teilweise umgesetzte Punkte bleiben erhalten. Erledigte Punkte mit Versionsreferenz in CHANGELOG übernehmen, erst dann aus der offenen Liste entfernen. Keine Anforderungen stillschweigend löschen.

- V0.7 weitere Punkte:
  - Beschlossen: eigener Lebensbalken während eigenem Zug nicht über Avatar, sondern störungsfrei seitlich im HUD; fremde Lebensbalken bleiben sichtbar.
  - Beschlossen: Schulterperspektive mit adaptiver Zielkamera statt Augenperspektive im Schussmodus. Sofort beim Toggle wechseln; horizontal der Abschussrichtung folgen, vertikale Kameraneigung vom Abschusswinkel entkoppeln, adaptiv herauszoomen, damit Ziel und Flugbahn möglichst sichtbar bleiben; ersten Kollisionspunkt markieren. Eigener Lebensbalken nur im HUD.

## Arbeitsweise
Zuerst diesen Beschlussstand und relevanten Code lesen. Änderungen zunächst im Chat diskutieren und laufend ausschließlich die README als Arbeitsstand aktualisieren (Dokumentationscommit ist erlaubt; kein Spielcode-Commit ohne ausdrückliche Versionsfreigabe). Bei Freigabe Code, README und CHANGELOG aktualisieren. Primär den aktuellen Beschlussstand und die offenen Punkte lesen; ältere Chats nur bei konkreten Lücken heranziehen. Beschlüsse, Implementierung und Tests trennen.

Spiel: https://pazen1000.github.io/Table-Games-/
