def hitung_diskon(total):
    if total >= 1000000:
        return total * 0.25 
    elif total >= 800000:
        return total * 0.15  
    elif total >= 500000:
        return total * 0.10 
    elif total >= 200000:
        return total * 0.05  
    else:
        return 0
