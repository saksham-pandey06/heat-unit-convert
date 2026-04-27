'''
        Online Python Compiler.
    Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''
arr=[1,2,3,4,5]
n=5
for i in range(0,n-1):
    p=False
    for j in range(0,n-i-1):
        if(arr[j]>arr[j+1]):
            arr[j],arr[j+1]=arr[j+1],arr[j]
            p=True
    if(p!=True):
        break
for i in range(0,n):
    print(arr[i])
