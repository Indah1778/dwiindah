saldo = 8000000         # -----> variabel global

def tarik_tunai(pin, nominal):
    result = "gagal"
    global saldo
    if pin==412261:
        saldo = saldo-nominal   
        print("anda berhasil tarik uang {}".format(nominal))
        print("sisa saldo {}".format(saldo))
        result = "sukses"
    else:
        print("pin anda salah")

    return result

def transfer_uang(pin, norek, nominal):
    result = "gagal"
    global saldo
    if pin==412261 and norek==1234567890:
        saldo = saldo-nominal
        print("anda behasil transfer uang {} ke rekening {}".format(norek, nominal))
        print("sisa saldo {}".format(saldo))
        result = "sukses"
    else:
        print("pin anda salah")

    return result

proses_tarik = tarik_tunai(412261, 3000000)
print(proses_tarik)

proses_transfer = transfer_uang(412261, 1234567890, 3000000)
print(proses_transfer)
