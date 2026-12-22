def bubble_sort(items, key=lambda x:x):
    """Return a new list sorted from the smallest to largest by key"""
    result=items[:]
    n=len(result)
    for i in range(n-1):
        swapped=False
        for j in range(n-1-i):
            if key(result[j])>key((result[j+1])):
                result[j],result[j+1]=result[j+1],result[j]
                swapped=True

        if not swapped:
            break
    return result

def linear_search(items,target,key=lambda x:x):
    """return a list of all items whose key equals target"""
    matches=[]
    for item in items:
        if key(item)==target:
            matches.append(item)
    return matches

def binary_search(sorted_items,target,key=lambda x:x):
    """return one item whose key equals target or None.the list must be sorted by the key."""
    low, high=0, len(sorted_items)-1
    while low<=high:
        mid=(low+high)//2
        if key(sorted_items[mid])==target:
            return sorted_items[mid]
        elif key(sorted_items[mid])<target:
            low=mid+1
        else:
            high=mid-1
    return None







