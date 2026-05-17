# Viết chương trình nhập vào n số phần tử của mảng và nhập giá trị cho từng phần tử, 
# thực hiện kiểm tra xem mảng đó có phải dãy số fibonacci hay không
# Dãy Fibonacci có công thức:  an=an−1+an−2an​=an−1​+an−2​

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
    is_fibo = False
    for i in range(len(array_v2) - 1, 1, -1):
        if array_v2[i] == array_v2[i - 1] + array_v2[i - 2]:
            print(array_v2[i], end=" ")
            is_fibo = True
        else:
            is_fibo = False
    if is_fibo == False:
        print("Dãy số này không phải là dãy fibonanci")
    dem += 1