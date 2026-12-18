flowerbed = [1,0,0,0,1]
count = 0
n = 1
l = len(flowerbed)


for i in range(0,l-1):
    left = flowerbed[i-1]
    right = flowerbed[i+1]
    if flowerbed[i] == 0:
        if left == 0 and right == 0:
            flowerbed[i] = 1

        count +=1
if(count >= n):
    print(True)
else:
    print(False)

print(flowerbed)