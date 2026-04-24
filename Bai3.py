def main():
    try:
        weight = float(input("Nhập cân nặng (kg): "))
        height = float(input("Nhập chiều cao (m): "))
        
        80
        bmi = weight / (height ** 2)
        print(f"\nChỉ số BMI của bạn là: {bmi:.2f}")
        
       
        if bmi < 18.5:
            print("Phân loại: Gầy")
        elif 18.5 <= bmi <= 24.9:
            print("Phân loại: Bình thường")
        else:
            print("Phân loại: Thừa cân")
            
    except ValueError:
        print("\nLỗi: Vui lòng chỉ nhập số, không nhập chữ cái!")
    except ZeroDivisionError:
        print("\nLỗi: Chiều cao không thể bằng 0!")

if __name__ == "__main__":
    main()