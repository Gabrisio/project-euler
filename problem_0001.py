def series(x,n):
   return(x*n*(n+1)/2)

def lim(x,n):
    return((n-1)//x)

maxi = 1000
a = series(3, lim(3,maxi))
b = series(5, lim(5,maxi))
c = series(15, lim(15,maxi))
print(a+b-c)
