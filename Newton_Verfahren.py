"""
GFS: Newton-Verfahren
Thema: Numerische Nullstellensuche
"""

import numpy as np
import matplotlib.pyplot as plt

# ========== DEFINITION DER FUNKTIONEN ==========
def f(x):
    """Die Funktion, deren Nullstelle wir suchen"""
    return x**3 - 2*x - 7


def f_ableit(x):
    """Die Ableitung von f"""
    return 3*x**2 - 2


# ========== NEWTON-VERFAHREN ==========
def newton_verfahren(x0, tol=1e-10, max_iter=100):
    """
    Newton-Verfahren zur Nullstellensuche
    
    Rekursionsformel: x_{n+1} = x_n - f(x_n) / f'(x_n)
    
    Parameter:
    - x0: Startwert
    - tol: Toleranz (Genauigkeit)
    - max_iter: Maximale Anzahl Iterationen
    
    Rückgabe:
    - (nullstelle, iterationen, alle_x_werte)
    """
    
    x_werte = [x0]  # Alle Zwischenwerte speichern
    x = x0
      
    for iteration in range(max_iter):
        fx = f(x)
        fpx = f_ableit(x)
        
        # Newton-Schritt
        x_neu = x - fx / fpx
        x_werte.append(x_neu)
        
        # Abbruchkriterium
        if abs(x_neu - x) < tol:  # tol= 1e-10 = 0.0000000001; Abweichung= |neue_Näherung-letzte Näherung|
            return x_neu, iteration + 1, x_werte
        
        x = x_neu
    
    print("Warnung: Maximale Iterationen erreicht!") #falls es nicht konvergiert
    return x, max_iter, x_werte


# ========== AUSWERTUNG ==========
print("=" * 70)
print("NEWTON-VERFAHREN - NUMERISCHE NULLSTELLENSUCHE")
print("=" * 70)
print()

print(f"Funktion: f(x) = x³ - 2x - 7")
print(f"Ableitung: f'(x) = 3x² - 2")
print()
print("Newton-Verfahren: x_{{n+1}} = x_n - f(x_n) / f'(x_n)")
print()
print("-" * 70)
print()

# Teste mit verschiedenen Startwerten
startwerte = [2.0, -1.0, 3.0]

for x0 in startwerte:
    nullstelle, iterationen, x_werte = newton_verfahren(x0)
    
    print(f"Startwert x₀ = {x0}:")
    print(f"  Nullstelle: x* ≈ {nullstelle:.15f}")
    print(f"  Iterationen: {iterationen}")
    print(f"  f(x*) = {f(nullstelle):.2e}")
    print()

# Beste Lösung speichern
nullstelle_best, iter_best, x_werte_best = newton_verfahren(-1.0) #Starte Newton_Verfahren mit dem ersten Startwert(-1)
print(f"Beste Nullstelle: {nullstelle_best:.15f}")
print()


# ========== VISUALISIERUNG ==========
fig, axes = plt.subplots(1, 2, figsize=(14, 5)) #erstellt zwei Diagramme nebeneinander

# Linkes Diagramm: Newton-Verfahren Visualisierung
ax1 = axes[0]

# Funktion zeichnen
x = np.linspace(-3, 5, 500) #500 x_Werte erstellen zwischen -3 und 5 
y = f(x)                   #Die y-Werte der Gleichung f(x) dann ausrechnen
ax1.plot(x, y, 'b-', linewidth=2.5, label='f(x) = x³ - 2x - 7') #zeichne eine durchgehende Linie mit der Breite...
ax1.axhline(y=0, color='k', linewidth=0.8, linestyle='-', alpha=0.3)  #horizontale Linie bei y=0
ax1.axvline(x=0, color='k', linewidth=0.8, linestyle='-', alpha=0.3)  #vertikale Linie bei x=0

# Newton-Schritte visualisieren
nullstelle, iter_count, x_vals = newton_verfahren(-1.0) #Starte Newton_Verfahren mit dem ersten Startwert(-1.0)

# Zeige die ersten Iterationen
for i in range(min(5, len(x_vals) - 1)):
    x_i = x_vals[i]
    y_i = f(x_i)
    
    # Punkt auf Kurve
    ax1.plot(x_i, y_i, 'ro', markersize=8)
    
    # Tangente - aber NUR wenn es einen nächsten Punkt gibt
    if i < len(x_vals) - 1:
        x_next = x_vals[i + 1]
        
        # ⭐ WICHTIG: Zeichne die Tangente vom aktuellen Punkt
        x_tang = np.linspace(x_i, x_next, 50)
        y_tang = y_i + f_ableit(x_i) * (x_tang - x_i)
        ax1.plot(x_tang, y_tang, 'r--', alpha=0.6, linewidth=1.5)
        
        # Vertikale Linie zur x-Achse
        ax1.plot([x_next, x_next], [0, f(x_next)], 'g--', alpha=0.6, linewidth=1.5)
# Nullstelle markieren
ax1.plot(nullstelle, 0, 'g*', markersize=20, label=f'Nullstelle ≈ {nullstelle:.4f}') #Zeichne grünen Stern bei der gefundenen angenäherten Nullstelle

ax1.set_xlabel('x', fontsize=12) #Formatierung des linken Diagramms
ax1.set_ylabel('f(x)', fontsize=12)
ax1.set_title('Newton-Verfahren - Geometrische Interpretation', fontsize=14, fontweight='bold')
ax1.set_xlim(-3, 3)
ax1.set_ylim(-15, 15)
ax1.grid(True, alpha=0.3)
ax1.legend(fontsize=10)

# Rechtes Diagramm: Konvergenz
ax2 = axes[1]  #arbeite mit dem rechten Diagramm

# Mehrere Startwerte
startwerte_konv = [2.0, -1.0, 3.0] #teste drei verschiedene Startwerte 
colors = ['r', 'g', 'b'] #jede Konvergenz der unterschiedliche Startwerte wird mit unterschiedlichen Farben dargestellt

for x0, color in zip(startwerte_konv, colors): #Führe Newton-verfahren durch und brechne Abweichung bei jedem Schritt
    nullstelle, iter_count, x_vals = newton_verfahren(x0)
    fehler = [abs(x - nullstelle) for x in x_vals]
    
    ax2.semilogy(range(len(fehler)), fehler, 'o-', color=color, linewidth=2, 
                 markersize=6, label=f'Start x₀ = {x0}')# y-Achse ist logarithmisch (10^0, 10^-2, 10^-4, 10^-6, ...)

ax2.set_xlabel('Iterationsnummer', fontsize=12) #Formatierung des Diagramms rechts 
ax2.set_ylabel('Fehler |x_n - x*| (log-Skala)', fontsize=12)
ax2.set_title('Konvergenz des Newton-Verfahrens', fontsize=14, fontweight='bold')
ax2.grid(True, alpha=0.3, which='both')
ax2.legend(fontsize=10) #gehört zur Formatierung 

plt.tight_layout()
plt.savefig('3_Newton_Verfahren.png', dpi=150, bbox_inches='tight') #Bild speichern
print("Grafik gespeichert: 3_Newton_Verfahren.png")
input("\nDrücke Enter um das Programm zu beenden...")
plt.show() #Bild(Diagrammme) zeigen





