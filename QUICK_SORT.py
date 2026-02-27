def hoare_partition(arr,low,high):
    mid=arr[low]
    i=low-1
    j=high+1
    while True:
        i+=1
        while arr[i]<mid:
            i+=1
        j-=1
        while arr[j]>mid:
            j-=1
        if i>=j:
            return j
        arr[i],arr[j]=arr[j],arr[i]

def quicksort(arr,low,high):
    if low < high:
        parts=hoare_partition(arr,low,high)
        quicksort(arr,low,parts)
        quicksort(arr,parts+1,high)

arr=[9,3,7,11,2,4,6,22,1,12,25,13]
quicksort(arr,0,len(arr)-1)
print(arr)
   


    



