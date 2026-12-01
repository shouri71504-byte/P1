def main():
    # Read each line one by one
    n = int(input())
    arr1 = list(map(int, input().split()))
    m = int(input())
    arr2 = list(map(int, input().split()))

    # Merge and sort
    merged = sorted(arr1 + arr2)

    # Print space-separated output
    print(*merged)

main()
