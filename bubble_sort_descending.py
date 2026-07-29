n=[5,7,8,4,1,6,9,2]

def bubble_sort_des(n):
    k=len(n)-1
    while k>0:
        is_swap=False
        i=0
        while i<k:
            if n[i]<n[i+1]:
                n[i],n[i+1]=n[i+1],n[i]
                is_swap=True
            i+=1
        k-=1
        if is_swap==False:
            break
    return n
print(bubble_sort_des(n))
