# a = [2,4,6,8]

# for i in a:
#     a.remove(i)

# print(a)

# words = ["python", "java", "skills"]

# results = []
# for i in words:
#     results.append(i.upper())

# print(results)


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

expected = sum(range(1, len(numbers) + 2)) 

actual = sum(numbers)

missing = expected - actual


print(f"numbers: {numbers}")
print(f"The missing number is: {missing}")