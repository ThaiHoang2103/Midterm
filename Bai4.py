import random
import time

def main():
    words = ["python", "apple", "river"]
    secret_word = random.choice(words)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 5
    
    print("=== TRÒ CHƠI ĐOÁN CHỮ ===")
    start_time = time.time()

    
    while wrong_guesses < max_wrong:
       
        display = "".join([char if char in guessed_letters else "_" for char in secret_word])
        print(f"\nTừ bí mật: {display}")
        
       
        if "_" not in display:
            print("\n🎉 Chúc mừng! Bạn đã đoán đúng từ:", secret_word)
            break
            
        guess = input("Đoán 1 chữ cái: ").lower()
        
       
        if guess in secret_word:
            guessed_letters.add(guess)
            print("=> Đúng rồi!")
        else:
            wrong_guesses += 1
            print(f"=> Sai! Bạn bị trừ 1 lượt. (Còn lại: {max_wrong - wrong_guesses} lượt)")
    else:
       
        print(f"\n💀 Bạn đã thua! Từ bí mật là: '{secret_word}'")
        
   
    end_time = time.time()
    time_taken = round(end_time - start_time, 2)
    
    with open("hangman_log.txt", "a", encoding="utf-8") as f:
        f.write(f"Thời gian: {time_taken}s | Số lượt sai: {wrong_guesses}\n")
    print("Đã lưu kết quả vào file hangman_log.txt!")

if __name__ == "__main__":
    main()