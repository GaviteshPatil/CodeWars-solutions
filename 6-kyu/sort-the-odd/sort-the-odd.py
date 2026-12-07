def sort_array(source_array):
    odd_array=[]
    for index in range(0,len(source_array)):
        if source_array[index]&1==1:
            odd_array.append(source_array[index])
    odd_array.sort(reverse=True)
    for index in range(0,len(source_array)):
        if source_array[index]&1==1:
            source_array[index]=odd_array.pop()
    return source_array