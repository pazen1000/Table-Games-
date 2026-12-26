# Table Games — Christmas Table

## Aktueller Beschlussstand V0.7
- Browsergame, GitHub Pages, lokale rundenbasierte Mehrspielerpartie, 2–8 Menschen/CPU insgesamt, Standard 1+3. Einstellungen per Menü.
- Map: Esstisch 240 × 100 cm, vereinfachte 3D-Objekte; später Fotoimport und getrennte Map/Engine.
- 45 Sekunden, 2 Steinschleuderschüsse pro Zug, 10 LP. Sturz oder 0 LP scheidet aus. Rechts Joystick, links Toggle; Sprung, Ducken, Flach/Hoch-Regler, Flugbahn, Neutralzone bricht ab.
- Bewegungskamera V0.5 um 20 % höher; adaptive Schulterperspektive sofort im Schussmodus, folgt horizontal der Abschussrichtung, Zoom und Höhe abhängig von Flugbahn, vertikale Blickrichtung entkoppelt. Nahe Hindernisse transparent, physisch unverändert; Flugbahn markiert Kollision. Steinflug Zeitlupe.
- Eigene LP seitlich im HUD, fremde Lebensbalken, Schadensanzeige; direkte Steine 2 LP, abgeprallt 1 LP; Umgebungsschaden energieabhängig, heiße Flüssigkeit schädigt, kalte soll rutschig sein.
- Minimap Draufsicht, vollständige Pause, eigener Spieler und Gefahren/Geschenke sichtbar; Gegner global umschaltbar.
- Pro vollständiger Runde ein angekündigter Meteorit ca. 20 × 20 cm, permanente Löcher, tödliche Einschlagzone, physikalische Kettenreaktionen.
- Pro Spielerzug ein identisches Geschenk: zufälliger ausgeglichener Pool Heilung +2 LP oder Doppeltschaden für nächste zwei Schüsse. Faire erreichbare Positionen; max. vier als vorläufiges Balancing.
- Bodenschimmer in Spielerfarbe: Radius Mensch 6 cm, CPU 12 cm.
- CPU-Züge und Meteoriten feste seitliche Übersicht; Standard normal, optional vorspulen bis Mensch dran. KI bewegt sich, sucht Deckung/Geschenke, meidet Meteoriten, bevorzugt Menschen (Gewicht 3).
- Ende beim letzten ausgeschiedenen Menschen oder einem verbleibenden Spieler, Rangliste nach Überleben, LP, Schaden bzw. Ausscheidungsreihenfolge.
- Steine prallen bis zu fünfmal auf und hinterlassen begehbare Splitter; intakte Tischplatte darf nicht durchtunnelt werden. Helle Tischplatte und kontrastierende Kanten.

## Implementierungsstand
V0.7: JavaScript-Syntax geprüft; praktische Kamera-, Physik- und iOS-Tests offen.
V0.6: obige Mechaniken als vereinfachter Prototyp implementiert; JS-Syntax geprüft, Browser/iOS und Deployment nicht verifiziert. KI-Zielwahl und sichere Geschenkpositionen heuristisch, keine vollständige Wegplanung; CPU-Spulen beschleunigt 8× statt sofortiger Simulation; Splitter statisch nach Steinablauf, keine echte Bruchsimulation; Meteoritenanimation vereinfacht; Transparenz anhand Nähe, Flugbahn per Strahlprüfung. Ducken weiterhin visuell/Geschwindigkeit, kalte Rutschphysik und Fotoimport offen. 

## Offene Entscheidungen und nächste Version
- V0.7 umgesetzt im Code: adaptive Schulterkamera, eigener HUD-Lebensbalken, Tischkontrast, kleinere Physikschritte und zusätzliche Tisch-Kollisionsprüfung, Aufprallzählung und Splitter. Browserprüfung aller Punkte offen; insbesondere Tunneling bei anderen Objekten und exakte Aufprallzählung testen. Ruhende Steine können vor fünf Aufprallen zerfallen; Sicherheitsablauf nach 12 s.
- Browser-/iOS-Test und Veröffentlichung weiterhin zu prüfen.
- Bekannte technische Restpunkte siehe Implementierungsstand. Nicht als erledigt behandeln.
- Jeden neuen Änderungswunsch und jede offene Entscheidung unmittelbar hier dokumentieren, auch während der Konzeptphase. Status: offen, beschlossen, umgesetzt oder verworfen; bei Verwerfen Begründung erhalten.
- Bei Versionsfreigabe alle seit der letzten Version gesammelten beschlossenen Änderungen abgleichen und umsetzen; offene oder nur teilweise umgesetzte Punkte bleiben erhalten. Erledigte Punkte mit Versionsreferenz in CHANGELOG übernehmen, erst dann aus der offenen Liste entfernen. Keine Anforderungen stillschweigend löschen.

- V0.8 neue Anforderungen (beschlossen, noch nicht umgesetzt): dynamische Sichtfreistellung in adaptiver Schulterkamera; verdeckende Objekte zwischen Kamera, Avatar, Flugbahn und Auftreffpunkt transparent darstellen, physische Kollision unverändert. Nutzer meldet starkes Ruckeln in V0.7. Performanceprofiling und Optimierung: Tisch-Rendering bündeln, Kollisionskörper intakter Bereiche zusammenfassen, gezielte kontinuierliche Steinkollision statt globaler 600-Hz-Physik, Flugbahn und LP-Texturen nur bei Änderungen aktualisieren, Schlafzustände, Splitter bündeln, adaptive Renderauflösung. Optionale FPS-Anzeige und Ziel 60 FPS / mindestens 30 FPS als Vorschläge; tatsächliche Leistung messen. Keine Spielcodeänderung ohne Versionsfreigabe.

- V0.8 weitere beschlossene Anforderungen (noch nicht umgesetzt): durchgehend flüssige 60 FPS als verbindliches Performanceziel für die Spielansicht; adaptive visuelle Vereinfachungen ausdrücklich erlaubt, insbesondere außerhalb des Sichtfelds (Culling, LOD, reduzierte Effekte/Aktualisierungsrate). Spielrelevante Physik, Treffer, Fairness und persistente Zustände auch außerhalb des Sichtfelds erhalten. Ziel auf iPhone/iPad messen, keine ungetestete Garantie. Bewegungsgeschwindigkeit mindestens verdoppeln: zunächst normales Laufen 0,23 → 0,46 m/s, geducktes Laufen 0,10 → 0,20 m/s; CPU entsprechend skalieren, damit Bewegung taktisch wichtiger wird. Balancing und Kollisionsprüfung testen.

## Arbeitsweise
Zuerst diesen Beschlussstand und relevanten Code lesen. Änderungen zunächst im Chat diskutieren und laufend ausschließlich die README als Arbeitsstand aktualisieren (Dokumentationscommit ist erlaubt; kein Spielcode-Commit ohne ausdrückliche Versionsfreigabe). Bei Freigabe Code, README und CHANGELOG aktualisieren. Primär den aktuellen Beschlussstand und die offenen Punkte lesen; ältere Chats nur bei konkreten Lücken heranziehen. Beschlüsse, Implementierung und Tests trennen.

Spiel: https://pazen1000.github.io/Table-Games-/
