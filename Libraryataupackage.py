def pembayaran(produk_eli, uang_kembalian):
    produk = {"premen":500, "mie":3000}
    
    bayar = 0
    for key, value in produk_beli.items():
        if key in produk:
            bayar+=produk[key]*value
    print("Harus bayar : {}".format(bayar))
    
    kembalian = uang_pembayaran - bayar
    return kembalian

if __name__ == "__main__":
    produk_beli = {"permen":2, "mie":5}
    uang_pembayaran = 30000
    print("Uang pembayaran : {}".format(uang_pembayaran))
    pembayaran_pertama = pembayaran(produk_beli, uang_pembayaran)
    print("Kembalian : {}".format(pembayaran_pertama))
    

        