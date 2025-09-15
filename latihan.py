# latihan logika dan komparasi
# menggabungkan area rentang dari angka
#+++++++3---------------10+++++++++++
inputUser = float(input("Masukkan angka yang bernilai\nkurang dari 3 \natau \nlebih besar dari 10:")) #tipe data yg berada di inputan

#++++++++3---------------
# memeriksa angka kurang dari 3
isKurangDari = (inputUser < 3) #utk sbagai note sistem
print('Hasil Dari Kurang dari :', isKurangDari)
#----------10+++++++++++
# memeriksa angka lebih dari 10
isLebihDari = (inputUser > 10)
print('Hasil Dari Lebih dari :', isLebihDari)

#+++++++3---------------10+++++++++++
# mengecek hasil kedua diatas
isCorrect = isKurangDari or isLebihDari
print("Angka yang anda masukkin :", isCorrect)

print("=======================================")
#-------3++++++10-----------
# irisan
userInput = float(input("Masukkan Angka Lebih dari 3 atau kurang dari 10 :")) 
#memeriksa > 3
isLebih = (userInput > 3)
print("Hasil > Dari :", isLebih)
#memeriksa < 10
isKurang = (userInput < 10)
print("Hasil < Dari :", isKurang)
#menggabungkannya
isKeduanyaBenar = isLebih and isKurang
print("Inilah Hasil Keduanya :", isKeduanyaBenar)