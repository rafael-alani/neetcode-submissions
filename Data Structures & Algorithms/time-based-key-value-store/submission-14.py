import heapq
class TimeMap:

    # we can still have 2 diff keys -> same hash 
    # hash colistion -> iterate over keys in hash bag
    # for timestamps -> use a list
    def __init__(self):
        self.DEFAULT_SIZE = 128
        self.size = self.DEFAULT_SIZE
        self.map = [[] for _ in range(self.size)]

        self.len = 0
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if self.len == self.size:
            self.size *= 2
            newMap = [[] for _ in range(self.size)]
            for listKeys in self.map:
                if not listKeys: continue
                # k, _ = listKeys[0]
                # newMap[hash(k) % self.size].append(listKeys)
                for (k, vals) in listKeys:
                    newMap[hash(k) % self.size].append((k, vals))
            self.map = newMap

        h = hash(key) % self.size
        
        for k, vals in self.map[h]:
            if k == key:
                vals.append((timestamp, value))
                return
    
        self.map[h].append((key, [(timestamp, value)]))
        self.len += 1
        
    def get(self, key: str, timestamp: int) -> str:
        h = hash(key) % self.size

        for k, vals in self.map[h]:
            if k == key and vals and vals[0][0] <= timestamp:
                
                l, r = 0, len(vals) - 1

                while l <= r: 
                    m = l + (r - l) // 2
                    if vals[m][0] <= timestamp:
                        l = m + 1
                    else:
                        r = m - 1
                
                return vals[r][1] if r >= 0 else ""


        return ""
