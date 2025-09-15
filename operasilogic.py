#operasi logika/data booleaan
#not, or, and, xor
print('=====NOT=====')
a = True
print('data a =', a)
print('----NOT-----')
c = not a
print('data c =', c)

#jika salah satu true, maka hasilnya  (seperti operasi +)
print('=====OR=====')
a = False
b = False
c = a or b
print(a, 'OR', b, '=',c)
a = False
b = True
c = a or b
print(a, 'OR', b, ' =',c)
a = True
b = False
c = a or b
print(a, ' OR', b, '=',c)
a = True
b = True
c = a or b
print(a, ' OR', b, ' =',c)

#kebalikan dari OR (seperti operasi *)
print('=====AND=====')
a = False
b = False
c = a and b
print(a, 'and', b, '=',c)
a = False
b = True
c = a and b
print(a, 'and', b, ' =',c)
a = True
b = False
c = a and b
print(a, ' and', b, '=',c)
a = True
b = True
c = a and b
print(a, ' and', b, ' =',c)

#XOR dia akan true jika hanya salah satunya true
print('=====XOR=====')
a = False
b = False
c = a ^ b
print(a, 'XOR', b, '=',c)
a = False
b = True
c = a ^ b
print(a, 'XOR', b, ' =',c)
a = True
b = False
c = a ^ b
print(a, ' XOR', b, '=',c)
a = True
b = True
c = a ^ b
print(a, ' XOR', b, ' =',c)

#MATERI KULIAH
if True :
    print("salah")
else :  
    print("true")