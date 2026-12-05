with open ("barcodes.txt", "r") as f:
    barcodes = f.read().readlines()

total = 0

for barcode in barcodes:
    n = len(barcode)

    # try patterns
    for p in range(1, n+1):
        works = True # assume this length works until we find conflict

        # check every character
        for i in range(n):

            # can be any color -> no conflict
            if barcode[i] == "?":
                continue

            # check pattern with length p
            for j in range(i+p, n, p):
                if barcode[j] != "?" and barcode[j] != barcode [i]:
                    works = False
                    break

            #stop checking if conflict
            if not works:
                break

        if works:
            total += p
            break

print(total)