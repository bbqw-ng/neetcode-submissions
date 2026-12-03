class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hm = OrderedDict()
        
        

    def get(self, key: int) -> int:
        if key in self.hm:
            self.hm.move_to_end(key, last = True)
            return self.hm[key]
        else:
            return -1;

        
    def put(self, key: int, value: int) -> None:
        #if they are the same capacity and we are just adjusting key values we allowsj
        if len(self.hm) == self.capacity:
            if key in self.hm:
                self.hm[key] = value
                self.hm.move_to_end(key)
            elif key not in self.hm:
                #pops first item from dict (least used)
                self.hm.popitem(last = False)
                self.hm[key] = value
        #if less than we can safely add a key-val pair
        elif len(self.hm) < self.capacity:
            self.hm[key] = value
            




        
