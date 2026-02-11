lst = [8,3,2,5,6,0,1,7,9]

def sec_largest(lst:list) -> int:
    high = lst[0]
    for i in lst:
        if i > high:
            high = i
    sec_high = lst[0]
    for i in lst:
        if sec_high < i < high:
            sec_high = i
    return sec_high
