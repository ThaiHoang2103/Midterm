def main():
    # Khởi tạo một danh sách rỗng để lưu các công việc
    todo_list = []
    
    print("=== ỨNG DỤNG TO-DO LIST ===")
    print("Nhập các công việc bạn cần làm trong ngày.")
    print("(Nhấn Enter mà không nhập gì để kết thúc việc thêm công việc)\n")
    
    
    while True:
        task = input("Nhập công việc: ")
       
        if task.strip() == "":
            break
       
        todo_list.append(task)
        
  
    if len(todo_list) == 0:
        print("\nBạn chưa nhập công việc nào. Chương trình kết thúc.")
        return


    with open("todo_list.txt", "w", encoding="utf-8") as file:
        print("\n=== DANH SÁCH CÔNG VIỆC CỦA BẠN ===")
        
    
        for index, task in enumerate(todo_list, start=1):
           
            line = f"{index}. {task}"
            
            
            print(line)
            
        
            file.write(line + "\n")
            
    print("\n✅ Đã lưu thành công danh sách vào file 'todo_list.txt'!")

if __name__ == "__main__":
    main()