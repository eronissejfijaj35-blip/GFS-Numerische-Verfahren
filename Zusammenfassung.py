"""
GFS: Zusammenfassung aller numerischen Verfahren
Demonstration und Vergleich
"""

print("\n" + "=" * 80)
print(" " * 15 + "GFS: NUMERISCHE VERFAHREN IN ANALYSIS")
print("=" * 80)
print()

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                    1. NUMERISCHE INTEGRATION (Trapezregel)               ║
╚════════════════════════════════════════════════════════════════════════════╝

Idee: Approximiere das Integral durch Trapeze unter der Kurve.

Formel: ∫ᵃᵇ f(x)dx ≈ (b-a)/(2n) * [f(x₀) + 2f(x₁) + ... + 2f(xₙ₋₁) + f(xₙ)]

Vorteil:  
  ✓ Einfach zu verstehen und zu programmieren
  ✓ Konvergenzordnung 2 -> O(h²), O(1/n²)
  ✓ Gutes Preis-Leistungs-Verhältnis

Nachteil:
  ✗ Nicht so genau wie Simpson-Regel
  ✗ Braucht viele Schritte für hohe Genauigkeit

""")

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                      2. NUMERISCHES ABLEITEN                             ║
╚════════════════════════════════════════════════════════════════════════════╝

Idee: Verwende Differenzenquotienten zur Approximation der Ableitung.

Formel (Zentrale Differenzen - am genauesten):
  f'(x) ≈ [f(x+h) - f(x-h)] / (2h)

Methoden im Vergleich:
  1. Vorwärtsdifferenzen:  f'(x) ≈ [f(x+h) - f(x)] / h
     → Fehler: O(h)
  
  2. Rückwärtsdifferenzen: f'(x) ≈ [f(x) - f(x-h)] / h
     → Fehler: O(h)
  
  3. Zentrale Differenzen:  f'(x) ≈ [f(x+h) - f(x-h)] / (2h)
     → Fehler: O(h²)  ← AM GENAUESTEN!

Vorteil:
  ✓ Nicht immer notwendig, die Ableitung analytisch zu berechnen
  ✓ Sehr praktisch bei Messdaten

Nachteil:
  ✗ Numerische Fehler durch h (Rundungsfehler vs. Verfahrensfehler)
  ✗ Optimale Schrittweite finden ist nicht trivial

""")

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                    3. NEWTON-VERFAHREN (Nullstellensuche)                ║
╚════════════════════════════════════════════════════════════════════════════╝

Idee: Verwendet Tangenten zur iterativen Approximation von Nullstellen.
  
Rekursionsformel:
  x_{n+1} = x_n - f(x_n) / f'(x_n)
 
Algorithmus:
  1. Starte mit Näherung x₀
  2. Berechne Tangente an f(x₀)
  3. Finde Nullstelle der Tangente → neue Näherung x₁
  4. Wiederhole bis Konvergenz

Vorteil:
  ✓ Sehr schnelle Konvergenz (quadratisch!)
  ✓ Braucht wenig Iterationen
  ✓ Sehr genau

Nachteil:
  ✗ Braucht Ableitung f'(x)
  ✗ Divergiert bei schlechtem Startwert
  ✗ Kann oszillieren oder in lokale Minima gehen

""")

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                         VERGLEICHSTABELLE                                ║
╚════════════════════════════════════════════════════════════════════════════╝
""")

vergleich = [
    ["Verfahren", "Zweck", "Konvergenz", "Komplexität", "Praktisch"],
    ["-" * 25, "-" * 15, "-" * 15, "-" * 12, "-" * 15],
    ["Trapezregel", "Integration", "Konvergenzordnung 2 O(h²)", "Mittel", "Ja"],
    ["Zentrale Diff.", "Ableitung", "O(h²)", "Einfach", "Ja"],
    ["Newton", "Nullstelle", "Quadratisch", "Mittel", "Ja (mit f')"],
]

for zeile in vergleich:
    print(f"  {zeile[0]:25} {zeile[1]:15} {zeile[2]:15} {zeile[3]:12} {zeile[4]:15}")

print()
print("=" * 80)
print()
print("""
ZUSAMMENFASSUNG:

✓ Numerische Verfahren sind essentiell, wenn:
  • Keine analytische Lösung existiert
  • Nur Datenpunkte vorhanden sind (keine Formel)
  • Man schnelle Näherungen braucht

✓ Computer-Mathematik ist ein wichtiges Feld!
  • Alle wissenschaftlichen Berechnungen nutzen diese Verfahren
  • Maschinelles Lernen basiert auf numerischen Optimierungsmethoden
  • Simulationen (Wetter, Physik) brauchen numerische Integration

✓ Wichtige Erkenntnisse:
  • Mehr Schritte = höhere Genauigkeit, aber auch mehr Rechenzeit
  • Zentrale Differenzen sind besser als einseitige Differenzen
  • Newton-Verfahren ist sehr schnell, aber empfindlich gegenüber Startwert
""")

print("=" * 80)
print()
print("Um die Grafiken zu sehen, führe aus:")
print("  python 1_Numerische_Integration.py")
print("  python 2_Numerisches_Ableiten.py")
print("  python 3_Newton_Verfahren.py")
print()
print("=" * 80)

input("\nDrücke Enter um das Programm zu beenden...")
