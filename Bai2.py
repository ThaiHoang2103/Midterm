import string
from collections import Counter

def main():
    text = input("Nhập đoạn văn bản: ")
    
 
    translator = str.maketrans('', '', string.punctuation)
    clean_text = text.translate(translator).lower() 
    words = clean_text.split()
    
  
    print(f"\nTổng số từ: {len(words)}")
    
   
    if words:
        
        most_common = Counter(words).most_common(1)[0]
        print(f"Từ xuất hiện nhiều nhất: '{most_common[0]}' ({most_common[1]} lần)")

if __name__ == "__main__":
    main()