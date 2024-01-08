def luck_check(st):
    if len(st)%2==0 and (sum([int(i) for i in st[0:len(st)//2] if i.isdigit()]) == sum([int(i) for i in st[len(st)//2:] if i.isdigit()])):
        return True
    return False
