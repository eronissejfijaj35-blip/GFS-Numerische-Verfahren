"""
GFS: Numerische Integration - Trapezregel
Thema: Numerische Approximation von Integralen
"""

import numpy as np
import matplotlib.pyplot as plt

# ========== DEFINITION DER FUNKTION ==========
def f(x):
    """Die Funktion, deren Integral wir berechnen wollen"""
    return x**2 + 2*x + 1


# ========== TRAPEZREGEL - EINFACHE VERSION ==========
def trapezregel_einfach(a, b, n):
    """
    Trapezregel: Approximiert das Integral mittels Trapeze
    
    Parameter:
    - a: Untere Grenze
    - b: Obere Grenze
    - n: Anzahl der Trapeze (je mehr, desto genauer)
    
    Rückgabe:
    - Approximiertes Integral
    """
    # Breite jedes Trapez
    h = (b - a) / n
    
    # Startwert: erste Funktionsstelle
    integral = f(a) + f(b)  # Erste und letzte Stelle zählen einfach
    
    # Alle inneren Stellen zählen doppelt
    for i in range(1, n): #Schleife läuft von 1 bis n-1
        x_i = a + i * h  
        integral += 2 * f(x_i)
    
    # Multiplikation mit Breite und Division durch 2
    integral *= h / 2
    
    return integral


# ========== TRAPEZREGEL - AUSWERTUNG ==========
print("=" * 60)
print("NUMERISCHE INTEGRATION - TRAPEZREGEL")
print("=" * 60)
print()

# Beispiel: Integral von f(x) = x² + 2x + 1 von 0 bis 2
a, b = 0, 2

print(f"Funktion: f(x) = x² + 2x + 1")
print(f"Integrationsgrenzen: von {a} bis {b}")
print()

# Teste mit verschiedenen Anzahl von Trapezen
print("Genauigkeit mit unterschiedlich vielen Trapezen:")
print("-" * 60)

for n in [4, 10, 100, 1000]:
    result = trapezregel_einfach(a, b, n)
    print(f"n = {n:4d} Trapeze: Integral ≈ {result:.10f}")

print()

# Exakte Lösung (analytisch):
# ∫(x² + 2x + 1)dx = x³/3 + x² + x
# Von 0 bis 2: (8/3 + 4 + 2) - 0 = 8/3 + 6 = 26/3 ≈ 8.6667
exakt = (b**3/3 + b**2 + b) - (a**3/3 + a**2 + a)
print(f"Exakte Lösung (analytisch): {exakt:.10f}")
print()


# ========== VISUALISIERUNG ==========
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Linkes Diagramm: Funktion mit Trapezen (n=8)
n_vis = 8
h = (b - a) / n_vis
x_punkte = np.linspace(a, b, n_vis + 1)
y_punkte = f(x_punkte)

ax1 = axes[0] #linke Abbildung
x_smooth = np.linspace(a, b, 200) # im Bereich a bis b erstelle 200 x-Werte
y_smooth = f(x_smooth)

ax1.plot(x_smooth, y_smooth, 'b-', linewidth=2, label='f(x) = x² + 2x + 1') # zeichne durchgehende Linie
ax1.fill_between(x_smooth, 0, y_smooth, alpha=0.2, color='blue', label='Fläche unter Kurve')

# Zeichne Trapeze
for i in range(n_vis):
    x1, x2 = x_punkte[i], x_punkte[i+1] #wo die Trapeze anfangen 
    y1, y2 = f(x1), f(x2) #jeweils die Grundseiten des Trapezes
    
    # Trapez zeichnen
    trapez_x = [x1, x2, x2, x1, x1] #Eckpunkte des Trapezes->5 Eckpunkte damit die Figur geschlossen ist und vom Programm gezeichnet werden kann
    trapez_y = [0, 0, y2, y1, 0]  #Eckpunkte des Trapezes 
    ax1.plot(trapez_x, trapez_y, 'r-', linewidth=1.5, alpha=0.7) #zeichnet Umriss
    ax1.fill(trapez_x, trapez_y, alpha=0.1, color='red') #Trapez wird gefüllt

ax1.set_xlabel('x', fontsize=12) #Formatierung
ax1.set_ylabel('f(x)', fontsize=12)
ax1.set_title(f'Trapezregel mit n={n_vis} Trapezen', fontsize=14, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.legend(fontsize=10) #Formatierung

# Rechtes Diagramm: Konvergenz (Fehler vs. Anzahl Trapeze)
n_values = np.array([4, 8, 16, 32, 64, 128, 256, 512]) #Untersuchung wie mehr Trapeze die Abweichung verringern
fehler = [] #Hier wird der Fehler gespeichert

for n in n_values: #für jedes n Trapeze
    approx = trapezregel_einfach(a, b, n) # Integral approzimieren
    fehler.append(abs(approx - exakt)) #Fehler bzw. Abweichung berechnen

ax2 = axes[1] #Formatierung 
ax2.loglog(n_values, fehler, 'ro-', linewidth=2, markersize=8)
ax2.set_xlabel('Anzahl Trapeze (n)', fontsize=12)
ax2.set_ylabel('Absoluter Fehler |Approximation - Exakt|', fontsize=12)
ax2.set_title('Konvergenz der Trapezregel', fontsize=14, fontweight='bold')
ax2.grid(True, alpha=0.3, which='both') #Formatierung

plt.tight_layout() 
plt.savefig('1_Numerische_Integration.png', dpi=150, bbox_inches='tight')
print("Grafik gespeichert: 1_Numerische_Integration.png")
input("\nDrücke Enter um das Programm zu beenden...")
plt.show()

