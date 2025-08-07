numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

even_numbers = [n for n in numbers if n % 2 == 0]

if even_numbers:
    average = sum(even_numbers) / len(even_numbers)
    print(average)
else:
    print("No even numbers provided")
