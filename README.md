# Table Games — Christmas Table

## Aktueller Beschlussstand
- Browsergame, GitHub Pages, lokale rundenbasierte Mehrspielerpartie, 2–8 Menschen/CPU insgesamt, Standard 1+3. Einstellungen nur per Menü.
- Erste Map: fotografierter Esstisch 240 × 100 cm, vereinfachte 3D-Objekte; spätere Foto-Uploads, Map und Engine trennen.
- 45 Sekunden pro Zug, 2 Steinschleuderschüsse, 5 LP; Sturz oder 0 LP scheidet aus. Rechts ein Joystick, links Toggle Bewegung/Schießen; Sprung, Ducken, Höhenregler, Flugbahn, Zugrichtung entgegen Schuss, Neutralzone bricht ab.
- Kamera nah erhöht hinter aktiver Figur (ca. doppelte Avatarhöhe über Standfläche), folgt Laufrichtung, beim Aufziehen Augenperspektive exakt in Abschussrichtung; Zeitlupe während Steinflug; Tischkante und Boden sichtbar; CPU-Aktionen sichtbar.
- Ein unregelmäßiger Meteoriteneinschlag ca. 20 × 20 cm pro vollständiger Runde, eine Runde vorher warnen. Permanente Löcher, physikalischer Verlust der Auflage, Kettenreaktionen. Kein linearer Randzerfall.
- Heiße Flüssigkeit verursacht Schaden, kalte reduziert Haftung als Zielmechanik.

## Implementierungsstand V0.5
HTML mit Three.js/Cannon-es; vereinfachte Objekte, 5-cm-Tischkacheln, einfache KI und Flüssigkeitsflächen. Ducken nur visuell/Geschwindigkeit. Kamera ca. 12 cm über Standfläche, 10 cm hinter Avatar, Hindernisprüfung; Browserprüfung offen. Kalte Rutschphysik, echte Hohlräume, präzise Objektgeometrien und automatischer Fotoimport nicht bestätigt bzw. offen.

## Arbeitsweise
Bei Änderungen zuerst diesen Beschlussstand und relevanten Code lesen; nur bei Bedarf ältere Details nachschlagen. README und CHANGELOG bei Änderungen pflegen. Beschlüsse, Implementierung und Tests getrennt halten.

Spiel: https://pazen1000.github.io/Table-Games-/

V0.5: Augenperspektive beim Ziehen, Flugbahn ab tatsächlichem Abschusspunkt, Physikzeitlupe 35 % während frühem Steinflug (Reichweite unverändert), kontrastierende Tischseiten und Boden 75 cm tiefer. Browserprüfung offen.
