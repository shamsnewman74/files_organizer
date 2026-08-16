# Enter your code here. Read input from STDIN. Print output to STDOUT
thickness = 5
w = "H"
# Top Cone
for i in range(thickness):
    print((w*i).rjust(thickness - 1) + w + (w*i).ljust(thickness - 1))

# Top Half
for i in range(thickness + 1):
    print((w*thickness).center(thickness*2) + (w*thickness).center(thickness*6))

# Middle Half
for i in range((thickness + 1)//2):
    print((w*thickness*5).center(thickness*6))

# Bottom Half
for i in range(thickness + 1):
    print((w*thickness).center(thickness*2) + (w*thickness).center(thickness*6))

# Bottom Cone
for i in range(thickness):
    print(((w*(thickness-i-1)).rjust(thickness) + w + (w*(thickness-i-1)).ljust(thickness)).rjust(thickness*6))


