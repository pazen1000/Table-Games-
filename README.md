# Table Games — Christmas Table

## Aktueller Beschlussstand V0.13
- Browsergame, GitHub Pages, lokale rundenbasierte Mehrspielerpartie, 2–8 Menschen/CPU insgesamt, Standard 1+3. Einstellungen per Menü.
- Map: Esstisch 240 × 100 cm, vereinfachte 3D-Objekte; später Fotoimport und getrennte Map/Engine.
- 45 Sekunden, 96 cm Bewegungsbudget, Laufgeschwindigkeit Mensch 138/60 cm/s, CPU 114 cm/s, 2 Steinschleuderschüsse pro Zug, 10 LP. Sturz oder 0 LP scheidet aus. Rechts Joystick, links Toggle; Sprung, Ducken, fester Winkel 20°, variable Zugkraft, nominelle Reichweite ca. 60 cm, Flugbahn, Neutralzone bricht ab.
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
V0.13: photographic wood sample (96px), local author boundary editor with four image corners and metric JSON export, lethal rectangular bounds and optional map liquid zones, additional avatar-relative projectile offsets and spatial sleep optimization. No large liquid zone on Christmas Table. Editor export not automatically integrated into arbitrary maps; full photo object reconstruction, full map-relative physics, high-quality assets, runtime/iOS and 60 FPS verification remain open. No public AI upload/API.

V0.12: Fullscreen-Toggle und Standalone-Manifest, Safe Areas, unabhängige Kamera-Wischgesten auf Canvas, Joystick-Pointer-ID, keine automatische horizontale Zielkameradrehung, Figurenhöhe 5–30 cm (Default 15), teilweise Skalierung von Körper/Kamera/Sprung/Laufen, Flüssigkeitsschaden 1 LP einmal je Pfütze. Syntax geprüft; iOS/Multitouch und Balancing nicht praktisch getestet. Fototexturen und originalgetreue Rekonstruktion, rechteckiger Map-Editor, große tödliche Flüssigkeitsflächen, vollständige Skalierung und räumliche Physikaktivierung weiterhin offen. Öffentlicher Upload/API weiterhin zurückgestellt.

V0.11: Meteoriten-Textmeldungen entfernt, Warnfläche pulsiert; Avatar-Ausrichtung beim Zielen ergänzt und Bewegungsschwelle reduziert; detailliertere prozedurale Thermoskanne, Flasche, Kranz, Kerzen, Lebkuchenhaus und Bäume; Schlafparameter und Transform-Updates ruhender Körper optimiert. Keine vollständige Fotorekonstruktion, keine räumliche Physikdeaktivierung; 60 FPS und Laufzeitprüfung offen.

V0.10: separate configuration, map population, character and visual modules; remaining physics, camera, AI and UI in engine.js. Movement budget menu 20–100%, analog movement, left jump/duck, synchronized toggles, six procedural character styles with basic limb animation, procedural wood and cup details. Only Christmas Table selectable. Not photorealistic; original photo reconstruction, GLB assets, full map-relative geometry/boundaries, full engine decomposition, advanced animation, map library/preview and runtime tests remain open. Public upload/API keys/prompt deferred by owner. 60 FPS target not measured.

V0.9: Spielcode und unveränderliche Release-Datei gespeichert; Deployment und Browsertest noch zu prüfen.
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

- V0.9 umgesetzt: fester Winkel 20°, reduzierte Zugkraft/Reichweite ca. 60 cm (Abpraller können darüber hinaus gelangen), schnelle Bewegung mit 96 cm Wegbudget und HUD, Eliminierungspartikel/Meldung, roter Rahmen und 2× DAMAGE im Schussmodus. Syntax geprüft; praktische Tests von Reichweite, Wegbudget, CPU-Taktik und Effekten offen.
- Offen: automatisches Zugende nach zwei Schüssen nicht entschieden; bisheriges Verhalten bleibt.
- Dauerhaft 60 FPS als Ziel; reale Messung offen. Alle bisherigen technischen Restpunkte bleiben bestehen.

## V0.10/V0.11 – Architektur und Grafik (beschlossen, noch nicht umgesetzt)
- Universelle modulare Engine; zentrale Konfiguration, getrennte Physik, Kampf, Kamera, Steuerung, KI, Rundenlogik, Renderer/Performance, Map-Verwaltung und UI. Three.js/Cannon-es zunächst behalten, GitHub Pages und versionierte Releases beibehalten.
- Map-Schnittstelle mit JSON-Metadaten, separaten visuellen GLB/glTF-Assets, einfachen Kollisionskörpern, Material-/Masse-/Gefahreneigenschaften. Erste Christmas Table Map aus neun Nutzerfotos, Maße 240 × 100 cm. V0.10 Architektur, V0.11 fotorealistische Map.
- Später einmalige KI-Map-Generierung per Menü/Fotoupload, Anbieter-/Modellauswahl und persönliche API-Keys anderer Spieler; keine Keys im öffentlichen Repo oder Release. Sichere Backend-Anbindung für dauerhafte Schlüsselverwaltung; kein KI-Aufruf im normalen Spiel. Generierte Maps persistent speichern, wieder auswählbar; zunächst lokale IndexedDB-Bibliothek vorgeschlagen, später Cloud/Teilen. Anbieter- und 3D-Generierungspipeline noch zu konkretisieren.
- Charaktere: kleine menschliche Figuren mit normaler Kleidung; Menschen süß/fancy, auswählbare Charaktere; CPU schurkig, eher graue/dunkle Kleidung. Keine Selfie-Uploads. Gemeinsames Skelett, Animationen für Gehen/Rennen, Ducken, Sprung/Landung, Zielen/Schießen und Treffer; Geschwindigkeit an Bewegung koppeln. Sechs kosmetische Charaktere als Vorschlag, keine spielerischen Vorteile.
- Keine Echtzeitschatten zunächst. 60 FPS haben Vorrang, adaptive visuelle Qualität; Physik und Fairness erhalten.
- Steuerung: Springen und Ducken links neben Modus-Toggle; rechts nur Joystick. Analoge Auslenkung steuert Laufgeschwindigkeit stufenlos; 96 cm Bewegungsbudget bleibt. Praktische Steuerbarkeit testen.
- Bestehende offene Anforderungen und technische Restpunkte bleiben erhalten. Architekturumbau und Grafik noch nicht implementiert.

- Neue UI-Anforderungen (beschlossen, noch nicht umgesetzt): Modus-Toggle zeigt unmittelbar und eindeutig den tatsächlich aktiven Zustand „Bewegen“ bzw. „Schießen“, inklusive visueller Unterscheidung. CPU-Vorspulbutton bei jedem Zustandswechsel und Spielerwechsel mit tatsächlichem Tempo synchronisieren; Standard Normaltempo, Beschriftung eindeutig als aktueller Zustand (Normaltempo / Vorspulen aktiv), keine veraltete Anzeige. Nutzer meldet inkonsistente Beschriftung nach erneutem CPU-Zug. Zentralen UI-State beim Architekturumbau berücksichtigen und Übergänge testen.

- Neue Architektur-/Map-Anforderung (beschlossen, noch nicht umgesetzt): keine fest verdrahteten Christmas-Table-Abmessungen für Balancing. Map-Metadaten enthalten reale Maße, begehbare Flächen, charakteristische Objektgrößen und eine Referenzlänge (bei rechteckigem Tisch zunächst längste Seite, bei komplexen Maps sinnvoller begehbarer Maßstab). Referenz Christmas Table 2,40 × 1,00 m: Bewegungsbudget 40 % der Referenzlänge, Lauf-/Duck-/CPU-Geschwindigkeit proportional zur Referenzlänge (1,38/0,60/1,14 m/s bei 2,40 m), nominelle Schussreichweite 25 % (60 cm), Figurenhöhe ungefähr 50 % typischer relevanter Objekthöhe (Referenz ca. 6 cm); Ausreißer und unpassierbare Geometrie berücksichtigen. Zugzeit 45 s, zwei Schüsse, Flug-/Animationsdauer und Zeitlupe auf vergleichbares Spielgefühl kalibrieren; physikalische Einheiten, Massen, Schwerkraft und Kollisionsgrößen konsistent behandeln, nicht blind skalieren. Meteoriten, Sprung, Geschenkgröße und weitere räumliche Parameter relativ zur Map/Figur auslegen. Bei Fotoimport maximal 1–2 gezielte Rückfragen zu realen Abmessungen bzw. Spielfläche/Referenzobjekt; bei fehlenden Angaben plausible Annahmen treffen und speichern. Automatische Validierung von Spawnpunkten, Erreichbarkeit, Deckung, Fluchtwegen, Schussreichweite und Performance; bei Bedarf automatische Balancing-Korrekturen, damit auch Nichtentwickler ohne manuelle Konfiguration eine spielbare Map erhalten. Konkrete Skalierungsformeln für komplexe Maps und Validierungsverfahren noch auszuarbeiten.

## Präzisierung Map-Veröffentlichung
- Beschlossen: vorerst ausschließlich Patrick erstellt neue Maps mit Unterstützung dieser ChatGPT-Instanz und stellt sie über GitHub bereit. Spieler wählen bereitgestellte Maps; kein öffentlicher Foto-Upload, kein API-Key-Feld, kein Promptfenster. Frühere öffentliche KI-Importpläne zurückgestellt, nicht Teil der nächsten Releases. Map-Format und Import-Schnittstelle für spätere Erweiterung offen halten.
- Spielfläche bei Map-Erstellung explizit auswählen: KI schlägt große geeignete Bereiche vor (Raum, Tisch, Sofa, Teppich); natürliche/künstliche tödliche Grenzen oder begrenzende Wände klar unterscheiden und visualisieren. Gesamte gewählte Spielwelt = 100 %. Bewegungsbudget im Menü 20–100 % in Zehnerschritten, Standard 40 %, für Mensch und CPU gleich; Referenzweg bei komplexen Maps sinnvoll kalibrieren.
- Keine automatische Nutzung von Patricks ChatGPT-Konto durch das veröffentlichte Spiel.

- Nächste Version, beschlossen: Avatar blickt in tatsächliche Laufrichtung und beim Zielen in Abschussrichtung; Kamera folgt. Deutlich realistischere, anhand Originalfotos erkennbare Gegenstände und menschliche Charaktere; visuelle Geometrie getrennt von einfachen Kollisionskörpern. Physikoptimierung durch räumliche Aktivierung und Schlafzustände außerhalb Bewegungs-/Schussradius plus Sicherheitsbereich; bewegte Objekte, Meteoriten, Flüssigkeiten und Kettenreaktionen bleiben unabhängig vom Sichtfeld aktiv. 60 FPS priorisieren; tatsächliche Messung erforderlich. Keine Echtzeitschatten. Noch nicht umgesetzt.

- V0.11: Meteoriten-Textmeldungen entfernt; praktische Prüfung offen.

- Nächste Version: Touch-first Multitouch-Kamera, unabhängiger zweiter Finger auf freier Spielfläche dreht Perspektive horizontal/vertikal sowohl beim Bewegen als auch Schießen; Joystick und Zugkraft bleiben unabhängig, keine unbeabsichtigte Schussauslösung, Blickneigung begrenzen. Zielrichtung und Flugbahn konsistent halten. Noch nicht umgesetzt.
- Grafik: Nutzer fordert erkennbare Rekonstruktion des konkreten fotografierten Tisches und seiner Gegenstände, nicht weitere generische Primitive. Asset-Pipeline mit fotografischen Texturen, individuellen 3D-Modellen, komprimierten GLB-Assets, einfachen Kollisionskörpern und LOD prüfen; Originalbilder und ggf. zusätzliche Ansichten erforderlich. 60 FPS weiterhin Ziel, nicht nachgewiesen. Noch offen.

## Neue Beschlüsse nach V0.11 (offen zur Umsetzung)
- Zielen: Nutzer meldet schwer korrigierbare Abschussrichtung bei anfänglich falschem Aufziehen. Direkte, verzögerungsfreie 360°-Richtungskorrektur während des Ziehens; keine Rückkopplung durch automatisch rotierende Kamera. Multitouch-Blicksteuerung unabhängig von Zugkraft und Schussauslösung. Neutralzone weiterhin Abbruch. Konkrete Gestenlogik testen.
- Map-Erstellung: bisherige Auswahl wesentlicher Gegenstände/automatische Figurenhöhe durch explizite rechteckige Spielfeldgrenze im Hauptfoto und frei einstellbare Figurenhöhe ersetzen. Uploader gibt X/Y-Abmessungen ein, erhält visualisiertes Rechteck, kann Position/Ausrichtung und Maße korrigieren und bestätigt Grenze. Außerhalb endet Spielwelt tödlich, innerhalb grundsätzlich bespielbar unter Berücksichtigung massiver Hindernisse. Weiche/flauschige Gegenstände als starre Körper modellieren.
- Größere vorhandene Flüssigkeitsflächen als tödliche Löcher behandeln; Kontakt mit ausgelaufener Flüssigkeit kostet 1 LP, keine sofortige Eliminierung. Schwelle für große Flüssigkeitsflächen und Wiederholungsschaden noch festlegen.
- Vor jedem Spiel im Hauptmenü Figurenhöhe in cm (Default 15 cm) und Bewegungsbudget 20–100 % in 10er-Schritten (Default 40 %) einstellen. Sprunghöhe und Laufgeschwindigkeit relativ zur Figurenhöhe skalieren; Wegbudget weiterhin relativ zur gesamten gewählten Spielfläche. Kamera, Kollision, Bodenschimmer und Animation entsprechend skalieren. Spielbarkeit bei extremen Größen prüfen.
- Öffentlicher Upload/API-Key/Prompt weiterhin zurückgestellt; Map-Erstellungsworkflow zunächst für Patrick. Diese Beschlüsse ersetzen widersprechende ältere Vorgaben, übrige Anforderungen bleiben erhalten.

- V0.12 beschlossen, noch nicht umgesetzt: Vollbild-Toggle für Touchgeräte, insbesondere iPad/iPhone; Fullscreen API per Nutzergeste soweit unterstützt, Zustandsanzeige synchronisieren. Für iOS ohne API-Unterstützung installierbare Home-Screen-Web-App mit Standalone-Modus, Anleitung im Menü; Safe Areas und dynamische Viewportgröße berücksichtigen. Keine Garantie für echtes Vollbild in Safari auf allen Geräten.

## V0.14 – neue Anforderungen
- Schussmodus: Augenperspektive erneut vorsehen, diesmal freie unmittelbare horizontale 360°-Blick-/Zielkorrektur per Joystick und deutlich größerer vertikaler Blickbereich per Wischgeste; keine Kopplung der Kameraneigung an festen Abschusswinkel, keine verzögerte Rückkopplung. Zugkraft und Neutralabbruch erhalten. Konkrete Gestenlogik und Sichtfreistellung testen.
- Bewegung: Nutzer meldet zu langsame Bewegung bzw. weniger als erwartete 40 % der Map pro Zug. Tatsächliche Wegstrecke, Budgetverbrauch, Reibung, Eingabe und Zeitlupe prüfen; Geschwindigkeit erhöhen, konfiguriertes Wegbudget zuverlässig nutzbar machen. Standard 40 % bleibt; konkrete Geschwindigkeit nach Messung kalibrieren.
- CPU: aktives taktisches Verhalten statt statischer Positionen. Deckung anhand tatsächlicher Sicht-/Schusslinien bewerten, erreichbare Positionen planen, Gegner flankieren, Geschenke nutzen, Gefahren meiden, nach Schüssen Deckung suchen, sofern Zeit/Budget verbleiben. Gleiche Regeln wie Menschen, bevorzugte Angriffe auf Menschen beibehalten. Verhalten praktisch testen.
- Noch nicht umgesetzt; ältere offene Anforderungen bleiben erhalten.

## Arbeitsweise
Zuerst diesen Beschlussstand und relevanten Code lesen. Änderungen zunächst im Chat diskutieren und laufend ausschließlich die README als Arbeitsstand aktualisieren (Dokumentationscommit ist erlaubt; kein Spielcode-Commit ohne ausdrückliche Versionsfreigabe). Bei Freigabe Code, README und CHANGELOG aktualisieren. Primär den aktuellen Beschlussstand und die offenen Punkte lesen; ältere Chats nur bei konkreten Lücken heranziehen. Beschlüsse, Implementierung und Tests trennen.

Spiel: https://pazen1000.github.io/Table-Games-/
