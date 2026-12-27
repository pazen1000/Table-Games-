# Changelog

## V0.19 — 2026-12-27
V0.19 integration preview: V0.18 gameplay retained; Michelle eight shared-model color variants, Soldier, sequential name-confirmation intro with available dance/idle clips, GLTF props mapped to existing physics bodies, wood material from table asset, HDR and shadows. Only selected props replaced; no full room reconstruction, unique dances, verified clothing masks, full tactical AI, phase optimization or standalone Rapier migration. Runtime and deployment unverified; fallback assets possible.

## V0.18 — 2026-12-27
V0.18: doubled ground speeds, approved 20/4/25 jump parameters, object structure damage ×3 and fragments, extra mine with manual or round-end detonation and 2×2 tile removal, CPU ballistic shot checks and replanning heuristic. Syntax checked only; runtime, destruction balance, mine placement, AI navigation, FPS and deployment unverified. Full pathfinding, progressive fracture geometry and high quality graphics remain open.

## V0.17 — 2026-12-26
V0.17: default avatar 4 cm, menu 3–30 cm; independent run speed 65/130/200 cm/s default 130, CPU same, budget unchanged; fixed projectile size and avatar mass for knockback consistency; additional procedural cutlery and cookies; visible impact ring and vertical beam. Syntax checked; actual movement, impact prediction, small avatar collision and FPS unverified. External graphics assets remain open.

## V0.16 — 2026-12-26
V0.16: integrated independent swipe aim and vertical pull control, crosshair, lab power curve; Rapier capsule controller used for movement collision queries against synchronized Cannon bodies, Cannon remains dynamic simulation including jumps and impacts. Hybrid integration differs from standalone Physics Lab; runtime, jump landing, touch and FPS tests outstanding. No graphics upgrade. Both labs retained.

## V0.15 — 2026-12-26
V0.15: joystick capture reset on turn/mode/menu/blur/cancel, budget exhausted indicator, mobile zoom gesture prevention and reset view, avatar-only jump gravity 4 m/s² and target height twice avatar height, ground ray check and basic CPU jump. Syntax checked; iOS, landing and actual FPS not tested. High-quality character assets, LOD and external asset procurement remain open; no visual quality upgrade claimed.

## V0.14 — 2026-12-26
V0.14: eye camera with 360-degree joystick aim and wider swipe pitch; run/CPU speed increased 1.82×; distance-based 3/2/1 LP and knockback; improved CPU cover scoring via raycasts (not full pathfinding); green plasma below table and holes. Syntax checked, runtime and deployment unverified. External licensed asset procurement and photorealistic graphics NOT implemented; all remaining requirements retained. Green liquid zones and full map scaling remain incomplete.

## V0.13 — 2026-12-26
V0.13: photographic wood sample (96px), local author boundary editor with four image corners and metric JSON export, lethal rectangular bounds and optional map liquid zones, additional avatar-relative projectile offsets and spatial sleep optimization. No large liquid zone on Christmas Table. Editor export not automatically integrated into arbitrary maps; full photo object reconstruction, full map-relative physics, high-quality assets, runtime/iOS and 60 FPS verification remain open. No public AI upload/API.

## V0.12 — 2026-12-26
V0.12: Fullscreen-Toggle und Standalone-Manifest, Safe Areas, unabhängige Kamera-Wischgesten auf Canvas, Joystick-Pointer-ID, keine automatische horizontale Zielkameradrehung, Figurenhöhe 5–30 cm (Default 15), teilweise Skalierung von Körper/Kamera/Sprung/Laufen, Flüssigkeitsschaden 1 LP einmal je Pfütze. Syntax geprüft; iOS/Multitouch und Balancing nicht praktisch getestet. Fototexturen und originalgetreue Rekonstruktion, rechteckiger Map-Editor, große tödliche Flüssigkeitsflächen, vollständige Skalierung und räumliche Physikaktivierung weiterhin offen. Öffentlicher Upload/API weiterhin zurückgestellt.

## V0.11 — 2026-12-26
V0.11: Meteoriten-Textmeldungen entfernt, Warnfläche pulsiert; Avatar-Ausrichtung beim Zielen ergänzt und Bewegungsschwelle reduziert; detailliertere prozedurale Thermoskanne, Flasche, Kranz, Kerzen, Lebkuchenhaus und Bäume; Schlafparameter und Transform-Updates ruhender Körper optimiert. Keine vollständige Fotorekonstruktion, keine räumliche Physikdeaktivierung; 60 FPS und Laufzeitprüfung offen.

## V0.10 — 2026-12-26
V0.10: separate configuration, map population, character and visual modules; remaining physics, camera, AI and UI in engine.js. Movement budget menu 20–100%, analog movement, left jump/duck, synchronized toggles, six procedural character styles with basic limb animation, procedural wood and cup details. Only Christmas Table selectable. Not photorealistic; original photo reconstruction, GLB assets, full map-relative geometry/boundaries, full engine decomposition, advanced animation, map library/preview and runtime tests remain open. Public upload/API keys/prompt deferred by owner. 60 FPS target not measured.

## V0.9 — 2026-12-26
- Fester Abschusswinkel 20°, begrenzte Zugkraft, nominelle Reichweite ca. 60 cm; Winkelregler entfernt.
- Dreifache Laufgeschwindigkeit mit 96 cm Bewegungsbudget je Zug und HUD.
- Eliminierungspartikel und Meldung; dezenter roter Rahmen und 2× DAMAGE bei Bonus.
- Syntax geprüft; Browserprüfung offen. Automatisches Zugende nach zwei Schüssen weiterhin offen.

## V0.8 — 2026-12-26
- Tisch-Rendering und Kollisionskörper gebündelt, Splitter instanziert, Schlafzustände, 120-Hz-Physik mit zusätzlicher Stein-Strahlprüfung.
- Flugbahn/LP-Texturen gecacht, adaptive Renderauflösung, FPS-Anzeige.
- Sichtfreistellung entlang Avatar und Flugbahn, Laufgeschwindigkeit verdoppelt.
- Syntax geprüft; iOS, tatsächliche FPS, Kollisionsverhalten und Deployment offen.

## V0.7 — 2026-12-26
- Adaptive Schulterkamera statt Ego-Perspektive, Blickneigung entkoppelt, Auftreffpunkt markiert.
- Eigene LP seitlich im HUD, fremde Balken über Figuren.
- Helle Tischplatte und kontrastierende Seiten.
- Kleinere Physikschritte, zusätzliche Prüfung gegen Tisch-Tunneling, fünf getrennte Aufpralle als Splitterauslöser; Ruhe-/Zeitfallback. Browserprüfung offen.

## V0.6 — 2026-12-26
- Modusabhängige Ego-Kamera, höhere Bewegungskamera, nahe Hindernisse transparent, Kollisionsvorschau.
- 10 LP, Balken, Treffer- und Umgebungsschäden, Geschenkboni.
- Pausierbare Minimap, Gegnerfilter, farbige Bodenschimmer.
- Seitliche Zuschauerkamera, Meteoritenanimation, tödliche Einschlagzone, CPU-Vorspulen und taktische Heuristik, Rangliste.
- Begehbare Steinsplitter. JS-Syntax geprüft; Browserprüfung offen. CPU-Vorspulen 8×, Wegplanung und Effekte vereinfacht.

## V0.5 — 2026-12-26
- Augenperspektive beim Aufziehen entlang Abschussrichtung und Winkel, eigener Avatar ausgeblendet.
- Steinflug in Physikzeitlupe (35 %), Flugbahnvorschau am Abschusspunkt.
- Kontrastierende Tischkanten und sichtbarer Boden. Browserprüfung offen.

## V0.4 — 2026-12-26
- Nahe Schulterkamera: ca. doppelte Avatarhöhe über Standfläche, rund 10 cm Abstand nach hinten, Blick nach vorne und einfache Hindernisprüfung. Browserprüfung offen.

## V0.3 — 2026-12-26
- Kamera näher und erhöht hinter der Figur; sichtbare Versionskennung im Startbildschirm. Browser-/iOS-Test und Veröffentlichung noch offen.

## V0.2
- Laufrichtungsabhängige Kameraführung und stabiler Joystick-Bezug beim Ziehen. Commit 1e21c37; Nutzer meldete keine sichtbare Verbesserung.

## V0.1
- Erster 3D-Prototyp mit Tisch, Steinschleuder, CPU, Meteoriten, beweglichen Objekten und vereinfachten Flüssigkeiten. GitHub Pages eingerichtet.
