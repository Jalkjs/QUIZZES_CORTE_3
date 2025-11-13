# -*- coding: utf-8 -*-
"""
Created on Thu Oct 30 09:36:56 2025

@author: joseA
"""

# Capacidad de la mochila
capacidad = 50
peso_actual = 0
valor_total = 0

# Pesos y valores de cada objeto
peso_A = 10
valor_A = 60
peso_B = 20
valor_B = 100
peso_C = 30
valor_C = 120

# Valor por peso (simplemente lo calculamos)
vp_A = valor_A / peso_A
vp_B = valor_B / peso_B
vp_C = valor_C / peso_C

# Empezamos tomando el mejor valor por peso primero: A
# 1. Tomamos objeto A
peso_actual += peso_A
valor_total += valor_A

# 2. Tomamos objeto B
peso_actual += peso_B
valor_total += valor_B

# 3. Tomamos una parte de C
restante = capacidad - peso_actual
fraccion_C = restante / peso_C
valor_total += valor_C * fraccion_C
peso_actual += peso_C * fraccion_C

print("Tomamos objeto A completo")
print("Tomamos objeto B completo")
print("Tomamos", fraccion_C, "de objeto C")

print("\nValor total obtenido:", valor_total)
print("Peso total usado:", peso_actual)
