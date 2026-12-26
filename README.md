# Table Games — Christmas Table

## Aktueller Beschlussstand V0.8
- Browsergame, GitHub Pages, lokale rundenbasierte Mehrspielerpartie, 2–8 Menschen/CPU insgesamt, Standard 1+3. Einstellungen per Menü.
- Map: Esstisch 240 × 100 cm, vereinfachte 3D-Objekte; später Fotoimport und getrennte Map/Engine.
- 45 Sekunden, 2 Steinschleuderschüsse pro Zug, 10 LP. Sturz oder 0 LP scheidet aus. Rechts Joystick, links Toggle; Sprung, Ducken, Flach/Hoch-Regler, Flugbahn, Neutralzone bricht ab.
- Bewegungskamera V0.5 um 20 % höher; adaptive Schulterperspektive sofort im Schussmodus, folgt horizontal der Abschussrichtung, Zoom und Höhe abhängig von Flugbahn, vertikale Blickrichtung entkoppelt. Nahe und sichtverdeckende Hindernisse transparent, physisch unverändert; Flugbahn markiert Kollision. Steinflug Zeitlupe.
- Eigene LP seitlich im HUD, fremde Lebensbalken, Schadensanzeige; direkte Steine 2 LP, abgeprallt 1 LP; Umgebungsschaden energieabhängig, heiße Flüssigkeit schädigt, kalte soll rutschig sein.
- Minimap Draufsicht, vollständige Pause, eigener Spieler und Gefahren/Geschenke sichtbar; Gegner global umschaltbar.
- Pro vollständiger Runde ein angekündigter Meteorit ca. 20 × 20 cm, permanente Löcher, tödliche Einschlagzone, physikalische Kettenreaktionen.
- Pro Spielerzug ein identisches Geschenk: zufälliger ausgeglichener Pool Heilung +2 LP oder Doppeltschaden für nächste zwei Schüsse. Faire erreichbare Positionen; max. vier als vorläufiges Balancing.
- Bodenschimmer in Spielerfarbe: Radius Mensch 6 cm, CPU 12 cm.
- CPU-Züge und Meteoriten feste seitliche Übersicht; Standard normal, optional vorspulen bis Mensch dran. KI bewegt sich, sucht Deckung/Geschenke, meidet Meteoriten, bevorzugt Menschen (Gewicht 3).
- Ende beim letzten ausgeschiedenen Menschen oder einem verbleibenden Spieler, Rangliste nach Überleben, LP, Schaden bzw. Ausscheidungsreihenfolge.
- Steine prallen bis zu fünfmal auf und hinterlassen begehbare Splitter; intakte Tischplatte darf nicht durchtunnelt werden. Helle Tischplatte und kontrastierende Kanten.

## Implementierungsstand
V0.8: Performance- und Sichtoptimierungen implementiert, Syntax geprüft, reale FPS nicht gemessen.
V0.7: JavaScript-Syntax geprüft; praktische Kamera-, Physik- und iOS-Tests offen.
V0.6: obige Mechaniken als vereinfachter Prototyp implementiert; JS-Syntax geprüft, Browser/iOS und Deployment nicht verifiziert. KI-Zielwahl und sichere Geschenkpositionen heuristisch, keine vollständige Wegplanung; CPU-Spulen beschleunigt 8× statt sofortiger Simulation; Splitter statisch nach Steinablauf, keine echte Bruchsimulation; Meteoritenanimation vereinfacht; Transparenz anhand Nähe, Flugbahn per Strahlprüfung. Ducken weiterhin visuell/Geschwindigkeit, kalte Rutschphysik und Fotoimport offen. 

## Offene Entscheidungen und nächste Version
- V0.7 umgesetzt im Code: adaptive Schulterkamera, eigener HUD-Lebensbalken, Tischkontrast, kleinere Physikschritte und zusätzliche Tisch-Kollisionsprüfung, Aufprallzählung und Splitter. Browserprüfung aller Punkte offen; insbesondere Tunneling bei anderen Objekten und exakte Aufprallzählung testen. Ruhende Steine können vor fünf Aufprallen zerfallen; Sicherheitsablauf nach 12 s.
- Browser-/iOS-Test und Veröffentlichung weiterhin zu prüfen.
- Bekannte technische Restpunkte siehe Implementierungsstand. Nicht als erledigt behandeln.
- Jeden neuen Änderungswunsch und jede offene Entscheidung unmittelbar hier dokumentieren, auch während der Konzeptphase. Status: offen, beschlossen, umgesetzt oder verworfen; bei Verwerfen Begründung erhalten.
- Bei Versionsfreigabe alle seit der letzten Version gesammelten beschlossenen Änderungen abgleichen und umsetzen; offene oder nur teilweise umgesetzte Punkte bleiben erhalten. Erledigte Punkte mit Versionsreferenz in CHANGELOG übernehmen, erst dann aus der offenen Liste entfernen. Keine Anforderungen stillschweigend löschen.

- V0.8 umgesetzt im Code: Tischflächen als Instanzen und zusammengefasste rechteckige Kollisionskörper, Neubau nach Einschlag; Splitter instanziert; 120-Hz-Schritte plus Stein-Strahlprüfung, Schlafzustände, gecachte Flugbahn und LP-Texturen, adaptive Pixelauflösung, FPS-Anzeige, Sichtstrahlen zur Flugbahn/Avatar/Ziel, Bewegung Mensch 46/20 cm/s, CPU 38 cm/s. Syntax geprüft. Laufzeitprofiling, iOS-FPS, Kollisionsgenauigkeit (Strahlprüfung ist keine vollständige Kugel-CCD), Sichtfreistellung und Deployment noch offen. Weitere LOD-/Effektoptimierung bei Bedarf.
- Dauerhaftes Ziel: flüssige 60 FPS; adaptive visuelle Vereinfachungen insbesondere außerhalb des Sichtfelds erlaubt, relevante Physik und Fairness erhalten. Bewegung mindestens doppelt so schnell wie V0.7.

## Release-Prozess (verbindlich)
- Jede Version erhält eine unveränderliche Kopie unter releases/vX.Y/index.html; index.html bleibt der aktuelle Stand.
- GitHub Pages über einen expliziten GitHub-Actions-Workflow veröffentlichen (Settings → Pages → Source: GitHub Actions). Connector-Commits lösen branchbasierte Pages-Builds möglicherweise nicht aus.
- Workflow manuell per Run workflow starten, falls Push keinen Lauf auslöst. Erst nach erfolgreichem Deployment und Prüfung der öffentlichen Versionskennung den Link als spielbereit melden. 404 oder alte Version sind offene Deploymentfehler, keine erledigte Veröffentlichung.

- V0.9 beschlossen, noch nicht umgesetzt: Bewegungsgeschwindigkeit gegenüber V0.8 erneut verdreifachen (Mensch normal 1,38 m/s, geduckt 0,60 m/s; CPU 1,14 m/s als vorläufige entsprechende Skalierung). Kollisionssicherheit und Steuerbarkeit testen.
- V0.9 offen: Nutzer beginnt Anforderung mit „Sobald ich meine zwei Würfe gemacht habe“; klären, ob automatisches Zugende oder weitere Bewegung gewünscht ist.

- V0.9 beschlossen, noch nicht umgesetzt: bei Eliminierung kleine rein visuelle Explosion in Spielerfarbe an letzter Avatarposition, kurze Meldung „Spieler X ausgeschieden“, Lebensbalken und Bodenschimmer entfernen. Vorgeschlagene Dauer Effekt 0,7 s, Meldung 2 s. Im Schussmodus bei aktivem Doppeltschaden dezenter roter Bildschirmrahmen und kleine störungsfreie HUD-Anzeige „2× DAMAGE“ mit verbleibenden verstärkten Schüssen; nach Verbrauch ausblenden.

- V0.9 beschlossen: Winkelregler entfernen; fester Abschusswinkel, nur Richtung und Zugkraft variabel, begrenzte maximale Reichweite zur Förderung von Bewegung und Deckung. Vorschlag 20° und 60 cm Reichweite, noch abzustimmen.
- V0.9 offen: Bewegung pro 45-s-Zug auf ca. 40 % der Tischlänge (96 cm) ausrichten; widerspricht früherer Verdreifachung bei rein zeitbasierter Bewegung. Vorschlag: schnelle Bewegung mit separatem Wegbudget 96 cm pro Zug und HUD-Anzeige; alternativ Geschwindigkeit 2,13 cm/s ohne Budget. Entscheidung ausstehend; frühere Geschwindigkeitsanforderung nicht stillschweigend verwerfen.

## Arbeitsweise
Zuerst diesen Beschlussstand und relevanten Code lesen. Änderungen zunächst im Chat diskutieren und laufend ausschließlich die README als Arbeitsstand aktualisieren (Dokumentationscommit ist erlaubt; kein Spielcode-Commit ohne ausdrückliche Versionsfreigabe). Bei Freigabe Code, README und CHANGELOG aktualisieren. Primär den aktuellen Beschlussstand und die offenen Punkte lesen; ältere Chats nur bei konkreten Lücken heranziehen. Beschlüsse, Implementierung und Tests trennen.

Spiel: https://pazen1000.github.io/Table-Games-/
