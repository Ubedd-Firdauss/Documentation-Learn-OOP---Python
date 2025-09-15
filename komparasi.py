print('\n======lebih besar dari (>)\n')
z = 5
s = 7
output = z > s
print(z, '>', s, '=', output)
output = z > 3
print(z, '>', 3, '=', output)
output = z > 5
print(z, '>', 5, '=', output)

print('\n======lebih kecil dari (<)\n')
z = 5
s = 7
output = z < s
print(z, '<', s, '=', output)
output = z < 3
print(z, '<', 3, '=', output)
output = z < 5
print(z, '<', 5, '=', output)

print('\n======lebih dari sama dengan(>=)\n')
z = 5
s = 7
output = z >= s
print(z, '>=', s, '=', output)
output = z >= 3
print(z, '>=', 3, '=', output)
output = z >= 5
print(z, '>=', 5, '=', output)

print('\n=======kurang dari sama dengan(<=)\n')
z = 5
s = 7
output = z <= s
print(z, '<=', s, '=', output)
output = z <= 3
print(z, '<=', 3, '=', output)
output = z <= 5
print(z, '<=', 5, '=', output)

print('\n======sama dengan (=)\n')
z = 5
s = 7
output = z == s
print(z, '==', s, '=', output)
output = z == 3
print(z, '==', 3, '=', output)
output = z == 5
print(z, '==', 5, '=', output)

print('\n======tidak sama dengan (!=)\n')
z = 5
s = 7
output = z != s
print(z, '!=', s, '=', output)
output = z != 3
print(z, '!=', 3, '=', output)
output = z != 5
print(z, '!=', 5, '=', output)

print('\n======object identity(is)\n')
#is komparasi objek identity (membandingkan memori)
x = 5 #assignment untuk membuat objek
y = 5#assignment untuk membuat objek
print('nilai x =', x, 'id =', hex(id(x)))
print('nilai y =', y, 'id =', hex(id(y)))
#nilai nya sama 5, walau variabel nya beda hex nya bakal sama
hasil = x is y #kalo is jgn pake literal (angka)
print('jadinya =', hasil)

print('\n======object identity(is not)\n')
x = 5
y = 5
print('nilai x =', x, 'id =', hex(id(x)))
print('nilai y =', y, 'id =', hex(id(y)))
hasil = x is not y
print('jadinya =', hasil)