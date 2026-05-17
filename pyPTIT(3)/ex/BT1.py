#Viết chương trình khởi tạo nhập vào một mảng số nguyên gồm 10 phần tử. Chương trình thực hiện 
# tính và hiển thị xem có bao nhiêu số nguyên lớn hơn hoặc bằng 10.

array = []
element = 0
count = 0
while True:
    try: 
        n = int(input("Nhập số lượng phần tử của mảng: "))
    except ValueError:
        print("Bạn dã nhập sai kiểu dữ liệu vui lòng nhập lại.")
    for i in range(0, n):
        element = int(input(f"Nhập số nguyên thứ {i + 1}: "))
        array.append(element)

    for j in array:
        if j >= 10:
            print(j, end=" ")
            count += 1
    if count == 0 :
        print("Không có số nào lớn hơn 10")
    

