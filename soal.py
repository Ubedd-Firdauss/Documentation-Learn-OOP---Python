#GABUNGAN
print("==========GABUNGAN==========")
print("NOMOR 1")
#------0++++++5------8++++++11--------
inputDataUser = float(input("Masukkan Nilai lebih dari 0, dan kurang dari 5 \n atau lebih dari 8 dan kurang dari 11 :"))
#-----0+++++5------
isLebihDari = (inputDataUser > 0)
print("Hasil Dari > 0 :", isLebihDari)
isKurangDari = (inputDataUser < 5)
print("Hasil Dari < 5 :", isKurangDari)
isCorrect = isLebihDari and isKurangDari
print("Hasil Dari isCorrect :", isCorrect)
#-------8++++++11----------
IsLebihDari = (inputDataUser > 8)
print("Hasil Dari > 8 :", IsLebihDari)
IsKurangDari = (inputDataUser < 11)
print("Hasil Dari < 11 :", IsKurangDari)
IsGabungan = IsLebihDari and IsKurangDari
print("Hasil Dari IsGabungan :", IsGabungan)

#PENGGABUNGAN (------)0+++++5-------8++++++11--------
IsKebetulannya = isCorrect or IsGabungan
print("Hasil Dari Kebetulannya :", IsKebetulannya)

#IRISAN
print("==========IRISAN==========")
print("NOMOR 2")
inputForUser = float(input("Masukkan Nilai kurang dari 0 dan lebih dari 5 \n atau kurang dari 8 dan lebih dari 11 :"))
#++++0-----5+++++
iniKurangDari = (inputForUser < 0)
print("Hasil < 0 :", iniKurangDari)
iniLebihDari = (inputForUser > 5)
print("Hasil > 5 :", iniLebihDari)
isIrisanGabungan = iniKurangDari ^ iniLebihDari
print("Hasil IrisanGabungan :", isIrisanGabungan)
#---------8++++++++11---------
iniLebihDari = (inputForUser > 8)
print("Hasil > 8 :", iniLebihDari)
iniKurangDari = (inputForUser < 11)
print("Hasil < 11 :", iniKurangDari)
isGabunganIrisan = iniLebihDari ^ iniKurangDari
print("Hasil dari gabungan2 :", isGabunganIrisan)
#Hasil irisan +++++0------5++++++8-------11++++++
isFinaleIrisan = isIrisanGabungan ^ isGabunganIrisan
print("Hasil Kebenarannya :", isFinaleIrisan)
