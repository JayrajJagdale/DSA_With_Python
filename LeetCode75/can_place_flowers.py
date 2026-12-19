flowerbed = [1,0,0,0,1]
n = 2
l = len(flowerbed)
count = 0

for i in range(l):
    if flowerbed[i] == 0:
        left = (i == 0 or flowerbed[i-1] == 0)
        right = (i == l - 1 or flowerbed[i+1] == 0)

        if left and right:
            flowerbed[i] = 1
            count += 1

if count >= n:
        print(True)
else:
        print(False)

