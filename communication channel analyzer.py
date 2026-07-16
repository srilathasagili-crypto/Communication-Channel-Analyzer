import sys

def longest_valid_window():

    input_str = sys.stdin.read().strip()
    if not input_str:
        print(0)
        return

    char_map = {}
    max_length = 0
    left = 0

    for right, char in enumerate(input_str):
    
        if char in char_map and char_map[char] >= left:
            
            left = char_map[char] + 1

        char_map[char] = right
        
        current_length = right - left + 1
        if current_length > max_length:
            max_length = current_length

    print(max_length)

if __name__ == '__main__':
    longest_valid_window()
