"""
GFS: Numerisches Ableiten
Thema: Numerische Approximation von Ableitungen
"""

import numpy as np
import matplotlib.pyplot as plt

# ========== DEFINITION DER FUNKTION ==========
def f(x):
    """Die Funktion, deren Ableitung wir approximieren wollen"""
    return np.sin(x) + 0.5*x**2


def f_analytisch(x):
    """Die exakte Ableitung (zum Vergleich)"""
    return np.cos(x) + x


# ========== NUMERISCHES ABLEITEN - VERSCHIEDENE METHODEN ==========

def vorwaerts_differenzen(x, h):
    """Vorwärtsdifferenzen-Methode"""
    return (f(x + h) - f(x)) / h


def rueckwaerts_differenzen(x, h):
    """Rückwärtsdifferenzen-Methode"""
    return (f(x) - f(x - h)) / h


def zentrale_differenzen(x, h):
    """Zentrale Differenzen-Methode (genauer!)"""
    return (f(x + h) - f(x - h)) / (2 * h)


# ========== AUSWERTUNG ==========
print("=" * 70)
print("NUMERISCHES ABLEITEN")
print("=" * 70)
print()


x0 = 1.0 #Testpunkt
exakte_ableitung = f_analytisch(x0) #also cos(1)+1

print(f"Funktion: f(x) = sin(x) + 0.5*x²")
print(f"Exakte Ableitung: f'(x) = cos(x) + x")
print(f"Auswertung an x = {x0}")
print(f"Exakte Ableitung: f'({x0}) = {exakte_ableitung:.10f}")
print()
print("-" * 70)
print("Vergleich der Methoden mit verschiedenen Schrittweiten h:")
print("-" * 70)
print()

# Teste mit verschiedenen Schrittweiten
h_values = [0.1, 0.01, 0.001, 0.0001]  #unterschiedliche Werte für h

for h in h_values: #Berechnung der drei Approximationen
    vorw = vorwaerts_differenzen(x0, h)
    rueck = rueckwaerts_differenzen(x0, h)
    zent = zentrale_differenzen(x0, h)
    
    print(f"h = {h}:")
    print(f"  Vorwärtsdifferenzen:  {vorw:.10f}  (Fehler: {abs(vorw - exakte_ableitung):.2e})")
    print(f"  Rückwärtsdifferenzen: {rueck:.10f}  (Fehler: {abs(rueck - exakte_ableitung):.2e})")
    print(f"  Zentrale Differenzen: {zent:.10f}  (Fehler: {abs(zent - exakte_ableitung):.2e})")
    print()


# ========== VISUALISIERUNG ==========
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Linkes Diagramm: Funktion und ihre Ableitung
ax1 = axes[0] #auswählen des linken Diagramms
x = np.linspace(-0.5, 3, 300) #koordinatensystem mit Werten von -0.5 bis 3, insgesamt werden 300 x-Werte erstellt
y = f(x) #Berechnung der Funktionswerte 
y_ableit = f_analytisch(x) #exakte Ableitung zum Vergleich

ax1.plot(x, y, 'b-', linewidth=2.5, label='f(x) = sin(x) + 0.5x²') #Zeichnung der Funktion
ax1.plot(x, y_ableit, 'r-', linewidth=2.5, label="f'(x) = cos(x) + x") #Zeichnung der abgeleiteten Funktion
ax1.axvline(x=x0, color='gray', linestyle='--', alpha=0.5, label=f'x = {x0}')
ax1.plot(x0, f(x0), 'bo', markersize=8) #Markiere den Punkt auf der Funktion
ax1.plot(x0, exakte_ableitung, 'ro', markersize=8) #Markiere den Punkt auf der Ableitung 

ax1.set_xlabel('x', fontsize=12) #Formatierung 
ax1.set_ylabel('f(x) / f\'(x)', fontsize=12)
ax1.set_title('Funktion und ihre exakte Ableitung', fontsize=14, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.legend(fontsize=10) #Formatierung

# Rechtes Diagramm: Fehlervergleich
ax2 = axes[1] # rechtes Diagramm auswählen

h_range = np.logspace(-5, -0.5, 50)
fehler_vorw = [] #Speicher für die Fehler erstellen als Listen 
fehler_rueck = []
fehler_zent = []

for h in h_range:
    vorw = vorwaerts_differenzen(x0, h)
    rueck = rueckwaerts_differenzen(x0, h)
    zent = zentrale_differenzen(x0, h)
    #Abweichungen bzw. fehler für alle drei Methoden differenziert berechnen:
    #Fehler=| Approximation-exakter Wert |
    fehler_vorw.append(abs(vorw - exakte_ableitung)) 
    fehler_rueck.append(abs(rueck - exakte_ableitung))
    fehler_zent.append(abs(zent - exakte_ableitung))
#Die Fehlerlinien zeichnen 
ax2.loglog(h_range, fehler_vorw, 'b-', linewidth=2, label='Vorwärtsdifferenzen', marker='o', markersize=4, markevery=5)
ax2.loglog(h_range, fehler_rueck, 'g-', linewidth=2, label='Rückwärtsdifferenzen', marker='s', markersize=4, markevery=5)
ax2.loglog(h_range, fehler_zent, 'r-', linewidth=2, label='Zentrale Differenzen', marker='^', markersize=4, markevery=5)

ax2.set_xlabel('Schrittweite h', fontsize=12) #Formatierung
ax2.set_ylabel('Absoluter Fehler', fontsize=12)
ax2.set_title('Fehler vs. Schrittweite (log-log)', fontsize=14, fontweight='bold')
ax2.grid(True, alpha=0.3, which='both')
ax2.legend(fontsize=10) #Formatierung

plt.tight_layout()
plt.savefig('2_Numerisches_Ableiten.png', dpi=150, bbox_inches='tight') #Name usw.. von der Datei
print("Grafik gespeichert: 2_Numerisches_Ableiten.png")
input("\nDrücke Enter um das Programm zu beenden...")
plt.show()
