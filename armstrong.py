n = input("num: ")
# list_ = []
armstrong = 0
length = len(str(n))
# n_string = str(n)
for i in n:
    armstrong += int(i)**length
    print(armstrong)
    # list_.append(armstrong)
# k = 0
# for i in range(len(list_)):
#     k += list_[i]
if(armstrong == int(n)):
    print("this is an armstrong number")
else:
    print("not an armstrong number")