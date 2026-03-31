import matplotlib.pyplot as plt
import numpy as np
# Datos de los sprints
sprints = ['Sprint 1', 'Sprint 2', 'Sprint 3', 'Sprint 4']
defectos = [25, 18, 12, 8]
# Crear la gráfica
plt.figure(figsize=(8,5))
plt.plot(sprints, defectos, marker='o', linestyle='-')
# Títulos y etiquetas
plt.title('Tendencia de Defectos por Sprint')
plt.xlabel('Sprints')
plt.ylabel('Número de defectos')
# Mostrar cuadrícula
plt.grid(True)
# Ajustes visuales
plt.xticks(rotation=45)
plt.tight_layout()
# Mostrar gráfica
plt.show()