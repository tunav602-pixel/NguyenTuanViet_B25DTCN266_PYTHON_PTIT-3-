# Viết một chương trình khai báo một mảng và nhập vào ký tự. In ra số “ký tự số” trong mảng.
array = []
element = 0
count = 0

while True:
    try: 
        n = int(input("Nhập số lượng phần tử của mảng: "))
        if n < 0:
            print("Số lượng phần tử không hợp lệ.")
    except ValueError:
        print("Bạn dã nhập sai kiểu dữ liệu vui lòng nhập lại.")
    for i in range(0, n):
        element = input(f"Nhập số nguyên thứ {i + 1}: ")
        array.append(element)

    print("\nCác ký tự số tìm thấy trong mảng là: ", end="")
    for j in array:
        if j.isdigit():
            print(j, end=(" "))
            count += 1
    if count == 0:
        print("Mảng không có ký tự số nào!")
    else:
        print(f"Tổng cộng có {count} ký tự số.")
    break