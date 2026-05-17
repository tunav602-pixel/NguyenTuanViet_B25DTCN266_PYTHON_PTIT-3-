import math

array = []
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

while True:
    print('================== MENU ===================')
    print("""
    1. Nhập số phần tử cần nhập và giá trị các phần tử
    2. In ra giá trị các phần tử đang quản lý
    3. In ra giá trị các phần tử chẵn và tính tổng
    4. In ra giá trị lớn nhất và nhỏ nhất trong mảng
    5. In ra các phần tử là số nguyên tố trong mảng và tính tổng
    6. Nhập vào một số và thống kê trong mảng có bao nhiêu phần tử đó
    7. Thêm một phần từ vào vị trí chỉ định
    8. Thoát
    """)
    print('============================================')
    
    try:
        choice = int(input('Lựa chọn của bạn: '))
    except ValueError:
        print("Bạn vui lòng nhập đúng kiểu menu!")
        continue
        
    match choice:
        case 1:
            # Nhập mảng
            quantity_element = int(input("Nhập số lượng phần tử của mảng: "))
            for i in range(0, quantity_element):
                element = int(input(f"Nhập phần tử thứ {i + 1}: "))
                array.append(element)
            print("Nhập mảng thành công!")
            
        case 2:
            # Hiển thị mảng
            print("Các phần tử đang quản lý trong mảng là:")
            print(array)
            
        case 3:
            # Phần tử chẵn và tổng
            even_elements = [x for x in array if x % 2 == 0]
            print("Các phần tử chẵn trong mảng:", even_elements)
            print("Tổng các phần tử chẵn:", sum(even_elements))
            
        case 4:
            # Max  Min
            if len(array) == 0:
                print("Mảng đang rỗng!")
            else:
                print("Giá trị lớn nhất trong mảng:", max(array))
                print("Giá trị nhỏ nhất trong mảng:", min(array))
                
        case 5:
            # Số nguyên tố và tổng
            prime_elements = [x for x in array if is_prime(x)]
            print("Các phần tử là số nguyên tố:", prime_elements)
            print("Tổng các số nguyên tố:", sum(prime_elements))
            
        case 6:
            # Thống kê phần tử
            search_element = int(input("Nhập vào số cần thống kê: "))
            count = array.count(search_element)
            print(f"Số {search_element} xuất hiện {count} lần trong mảng.")
            
        case 7:
            # Chèn phần tử vào vị trí chỉ định
            insert_value = int(input("Nhập giá trị phần tử cần thêm: "))
            insert_index = int(input(f"Nhập vị trí index muốn chèn (từ 0 đến {len(array)}): "))
            
            if 0 <= insert_index <= len(array):
                array.insert(insert_index, insert_value)
                print("Thêm phần tử thành công!")
            else:
                print("Vị trí chỉ định vượt quá phạm vi của mảng!")
                
        case 8:
            print("Cảm ơn bạn đã lựa chọn chương trình của chúng tôi! Hẹn gặp lại bạn ở 1 ngày gần nhất.")
            break
            
        case _:
            print("Chúng tôi chưa có lựa chọn này! Bạn hãy vui lòng chọn lựa chọn khác.")