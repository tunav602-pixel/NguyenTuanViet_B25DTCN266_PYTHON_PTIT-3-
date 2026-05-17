# Viết chương trình nhập vào n là số lượng phần tử của mảng và nhập vào các giá trị của mảng,
# thực hiện tìm số lớn thứ hai trong mảng và in ra màn hình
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
        element = int(input(f"Nhập số nguyên thứ {i + 1}: "))
        array.append(element)
    array_v2 = sorted(array)
    array_v2.pop(-1)
    if n == 0:
        print("Mảng không có phần tử nào")
    else:
        print(f"Số lớn thứ 2 của mảng là: {max(array_v2)}")