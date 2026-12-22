# para mostrar quantas semanas são necessárias para completar 75 aulas, com 4 aulas novas por semana.

# Input
total_lessons = 75
lessons_per_week = 4

# Processing
weeks_needed = total_lessons / lessons_per_week

# Output
print("Semanas necessárias:", weeks_needed)
# Resultado: 18.75

# Como 75 / 4 dá 18.75, na prática você precisará de 19 semanas

# pode ser realizado de outra maneira também utilizando a biblioteca math para utilzar o método:

import math

# Input
total_lessons = 75
lessons_per_week = 4

# Processing
weeks_needed = math.ceil(total_lessons / lessons_per_week)

# Output
print("Semanas necessárias:", weeks_needed)
# Resultado: 19