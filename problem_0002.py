#In this solution, I used the even Fibonacci numbers identity
#We may generate every Fibonacci number and check if it's even
#We may generate every Fibonacci number and check if it's the third one

x = 2
y = 8
z = x + 4*y

s = 10

lim = 4000000

while (z<lim):
    s+=z
    x = y
    y = z
    z = x+4*y

print(s)
