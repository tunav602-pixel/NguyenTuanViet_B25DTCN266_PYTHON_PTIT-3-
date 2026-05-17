# Viết chương trình khởi tạo nhập vào một mảng số nguyên gồm 10 phần tử khác nhau. 
# Chương trình hiển thị ra được phần tử có giá trị lớn nhất trong mảng và vị trí của phần tử đó

array = []
element = 0
count = 0

while True:
    try: 
        n = int(input("Nhập số lượng phần tử của mảng: "))
        if n < 0:
            print("Số lượng phần tử không được âm.")
    except ValueError:
        print("Bạn dã nhập sai kiểu dữ liệu vui lòng nhập lại.")
    for i in range(0, n):
        element = int(input(f"Nhập số nguyên thứ {i + 1}: "))
        array.append(element)
    
    if len(array) > 0:
        so_lon_nhat = max(array)
        print(f"Số lớn nhất trong mảng là: {so_lon_nhat}")
    else:
        print(" Mảng trống rỗng, không có số lớn nhất!")    
        break
            