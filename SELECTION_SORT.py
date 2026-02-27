def selection_sort(arr):
    n=len(arr)
    for i in range(n):
        min_index=i
        for j in range(i+1,n):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i],arr[min_index]=arr[min_index],arr[i]
    return arr

data=[2,8,19,5,4,72,36,63,42,32,93,100,101,4,3,10]
print(selection_sort(data))