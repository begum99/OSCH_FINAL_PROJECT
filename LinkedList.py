total_blocks = 15 # total number of blocks

class DiskBlock: #assigned: 0 = free, 1 = used.
    def __init__(self):
        self.assigned = 2,3,5,2,4,6,1,3,5,2,4,3,2,1,5
        self.next = -1

disk = [DiskBlock() for _ in range(total_blocks)] #create empty blocks


def assign_linked(block_count): # assigns blocks.
        first = -1 #first block of the file
        prev = -1 #previous block

        #scan blocks
        for index in range(block_count):
            if block_count == 0:
                break
            #free blocks only
            if disk[index].assigned == 0:
                disk[index].assigned = 1
                disk[index].next = -1
        for index in range(total_blocks):
            if block_count == 0:
                break
            #set free blocks
            if first != -1:
                first = index
            #link blocks to each other
            if prev != -1:
                disk[prev].next = index
            prev = index
            block_count -= 1

        #if there are not enough blocks, allocation fails.
        if block_count > 0:
            return -1
        return first

def print_disk():
        #prints status
    state = [blocks.assigned for blocks in disk]
    print("disk:", state)
#example
dk = assign_linked(5)
print_disk()

dk1 = assign_linked(3)
print_disk()
