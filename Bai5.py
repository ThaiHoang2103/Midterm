import matplotlib.pyplot as plt

def main():
 
    kho_hang = {'Balo': 150, 'Tui xach': 80, 'Vali': 120}
    

    so_luong_vi = int(input("Nhập số lượng 'Vi da' cần thêm: "))
    kho_hang['Vi da'] = so_luong_vi
    

    kho_hang['Balo'] -= 30
    
    print("\nDữ liệu kho hàng hiện tại:", kho_hang)
    print("Đang vẽ biểu đồ...")
    

    labels = kho_hang.keys()
    sizes = kho_hang.values()
    
  
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title('Tỷ trọng phần trăm các mặt hàng trong kho')
    
   
    plt.axis('equal') 
    plt.show()

if __name__ == "__main__":
    main()