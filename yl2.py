# yl2
# Kirjuta programm, mis küsib kasutajalt raadiuse 
# ja arvutab ringi pindala ja ümbermõõdu. (math.pi)

from math import pi

r = float(input('Raadius: '))

p = 2 * pi * r
s = pi * r * r

print('Ümbermõõt:', round(p, 2))
print('Pindala:', round(s, 2))

