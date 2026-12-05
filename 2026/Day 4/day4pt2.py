with open ("barcodes.txt", "r") as f:
    barcode = f.read().replace("\n","")

total = 0

n = len(barcode)

# try patterns
for p in range(1, n+1):
    works = True # assume this length works until we find conflict

    # with length p, there are p groups
    for i in range(p):

        color = "?"

        for j in range(i, n, p):
            if barcode[j] == "?": #unknown, no conflict
                continue
            
            if color == "?": 
                color = barcode[j] 
            elif barcode[j] != color: # a different known color, conflict
                works = False
                break


        #stop checking if conflict
        if not works:
            break

    if works:
        print(p)
        break