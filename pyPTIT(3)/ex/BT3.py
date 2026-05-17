# Viết chương trình nhập vào n là số phần tử của mảng, 
# thực hiện nhập các phần tử vào mảng và đếm số nguyên âm trong một mảng và in kết quả ra màn hình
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
        element = int(input(f"Nhập số nguyên thứ {i + 1}: "))
        array.append(element)
    
    for j in array:
        if j < 0:
            count += 1 
        else:
            print(" Mảng trống rỗng, không có số lớn nhất!")    
            break
    print(f"Có {count} số nguyên âm")