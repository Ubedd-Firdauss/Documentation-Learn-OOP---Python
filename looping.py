print("==========WHILE==========")
i = 1
while i <= 10:
    print("Looping ke-", i)
    i += 1
print("==========FOR==========")
for j in range(1, 10):
    print("Looping ke-", j)
print("==========CONTINUE & BREAK==========")
print("==========CONTINUE==========")
for i in range(10):
    if i % 2 == 0: # jika i adalah genap, maka skip dulu (yang bisa dibagi 2)
        continue
    print(i)
print("==========BREAK==========")
for i in range(10):
    if i ==  5: #jika kondisi sudah benar == 5, maka cukup disitu alias break
        break
    print(i)
print("==========IF, ELIF, ELSE==========")
nilai = 100
if nilai >= 80:
    print("Lulus dengan nilai baik")
elif nilai >= 70:
    print("Lulus")
elif nilai < 70:
    print("Tidak lulus")
else:
    print("Nilai tidak valid")
print('==============================================================')
print('======== if else =======') #if else cuma bisa sekali
masukkanNama = input(str('Masukkan Nama Anda :'))
if masukkanNama == "":
    print('Nama Mu Tidak Boleh Kosong')
else:
    print(f'Halo {masukkanNama}, Selamat Datang Kembali Sayang!!👋😘')
print('==============================================================')
print('======== while loop =======') #while bisa lebih dari sekali
manaNamaMu = input(str('Masukkan Nama Bapak Anda :'))
while manaNamaMu == "":
    print('Nama Bapak Anda Tidak Boleh Kosong')
    manaNamaMu = input(str('Masukkan Nama Bapak Anda :'))
    print(f"Halo {manaNamaMu}, Welcome Back Bapakku!!!")