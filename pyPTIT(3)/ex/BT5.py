#Viết chương trình nhập vào n với n là số phần tử trong mảng,
#  nhập vào ký tự vào mảng, thực hiện tính tổng các ký tự là số

array = []
element = 0
count = False
array_v2 = []
total = 0
dem = 0
while dem < 6:
    try: 
        n = int(input("Nhập số lượng phần tử của mảng: "))
        if n < 0:
            print("Số lượng phần tử không hợp lệ.")
    except ValueError:
        print("Bạn dã nhập sai kiểu dữ liệu vui lòng nhập lại.")
    for i in range(0, n):
        element = input(f"Nhập số nguyên thứ {i + 1}: ")
        array.append(element)
    for j in array:
        if j.isdigit():
            array_v2.append(j)
            count = True
    for number in array_v2:
        total += int(number)
    if n == 0:
        print("Mảng trống, không có phần tử nào.")
        dem += 1
    elif count:
        print(f"Tổng các ký tự số trong mảng là: {total}")
        dem += 1
    else:
        print("Mảng có phần tử nhưng không có ký tự số nào để tính tổng!")   
        dem += 1
    break

