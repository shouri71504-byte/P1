import sys

def main():
    data = sys.stdin.read().split("\n")
    
    # Extract the first line of input safely
    if not data or len(data[0]) == 0:
        print("YES")
        return
        
    line = data[0]
    
    # Keep only alphanumeric characters and convert to lowercase
    cleaned = [char.lower() for char in line if char.isalnum()]
    
    # Check if the filtered characters read the same forwards and backwards
    if cleaned == cleaned[::-1]:
        print("YES")
    else:
        print("NO")

main()
