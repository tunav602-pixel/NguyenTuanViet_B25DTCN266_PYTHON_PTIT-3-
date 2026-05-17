number_list = [10, 20, 30, 40, 50]
students_list = ["Trần Văn A", "Nguyễn Tuấn B", "Nguyễn Tùng C"]
randoms_list = [10, 20, True, False, "Hello World"]

array = []
element = 0
insert_element = 0
while True:
    print('--------- MENU--------- ')
    print("""
    1. Nhập vào mảng
    2. Hiển thị mảng
    3. Thêm phần tử
    4. Sửa phần tử  
    5. Xóa phần tử
    6. Thoát
    """)
    try:
        choice = int(input('Nhập lựa chọn:'))
    except ValueError:
        print("Bạn vui lòng nhập đúng kiểu menu!")
        continue
    match choice:
        case 1:
            #Nhập mảng
            quanlity_element = int(input("Nhập số lượng phần tử của mảng: "))
            for i in range(0, quanlity_element):
                element = input(f"Nhập phần tử thứ {i + 1}: ")
                array.append(element)
            print("Nhập mảng thành công! ")
            
        case 2: 
            #Hiện thị mảng
            print("--------- THÔNG TIN MẢNG ---------  ")
            print(array)
        case 3:
            #Thêm phần tử
            insert_element = input("Nhập nội dung phần tử: ")
            array.append(insert_element)
        case 4:
            update_index = int(input("Nhập vị trí index bạn muốn sửa: "))
            array[update_index] = input(f"Nhập giá trị mới cho phần tử {update_index}: ")
            print("Cập nhật phần tử thành công!")
        case 5:
            #Xóa phần tử
            print("1. Kiểu index\n2. Kiểu dữ liệu")
            choice_v2 = int(input("Bạn muốn xóa phần tử theo kiểu nào: "))
            match choice_v2:
                case 1:
                    remove_element = int(input("Nhập index muốn xóa"))
                    array.pop(remove_element)
                    print("Xóa phần tử thành công!")
                case 2:
                    element_remove = input("Nhập giá trị muốn xóa: ")
                    array.remove(element_remove)
                    print("Xóa phần tử thành công")
                case _:
                    print("Lựa chọn của bạn không hợp lệ!")
        case 6:
            print("Cảm ơn bạn đã lựa chọn chương trình của chúng tôi! Hẹn gặp lại bạn ở 1 ngày gần nhất.")
            break
        case _:
            print("Chúng tôi chưa có lựa chọn này! Bạn hãy vui lòng chọn lựa chọn khác.")


