total_blocks = 15 #total numbers of blocks

hd_bitmap = [2,3,5,2,4,6,1,3,5,2,4,3,2,1,5] * total_blocks #bitmap representation

def allocate_bitmap(required_blocks): #allocates the consecıtive free blocks using bitmap. returns the starting index of allocated blocks.
    c = 0 #counts free spaces
    for indx in range(total_blocks):
        if hd_bitmap[indx] == 0: # checks if the block is free
            c += 1
            #if there are consecutive areas
            if c == required_blocks:
                #mark blocks as allocated
                for j in range(indx, indx - required_blocks, -1):
                    hd_bitmap[j] = 1

                return indx - required_blocks + 1
        else: #reset counter eğer block is already allocated
            c = 0
    #fail
    return -1

def free_bitmap(start_index, size): #frees allocated blocks back
    for i in range(start_index, start_index + size):
        hd_bitmap[i] = 0

def print_bitmap(): #prints result
    print("Bitmap: ", hd_bitmap)
#for example
s = allocate_bitmap(15)
print_bitmap()

free_bitmap(s,15)
print_bitmap()