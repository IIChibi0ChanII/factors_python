def roman_to_int(n):
    roman_dic = {"I":1, "V":5,"X":10, "L":50, "C":100,"D":500, "M":1000}
    int_ = 0
    for i in range(len(n)):
        if i+1<len(n) and roman_dic[n[i]] < roman_dic[n[i+1]]:
            int_ -= roman_dic[n[i]]
        else:
            int_ += roman_dic[n[i]]
    return int_
num = input().upper()
print(f"the numerical version of {num} is {roman_to_int(num)}")
