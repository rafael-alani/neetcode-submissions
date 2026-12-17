class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # honestly keeping a tree wouldn't help that much, you would still have to loop over each leaf and then find the reminder O(n * log n) + construction of tree

        # there is a limited amount of numbers we care tho, and if i make a hash map i can keep count of all of them as i iterate once through the array
        map: dict[int, list[int]]= {}

        for (ind, num) in enumerate(nums): 
            entry: list[int] | None = map.get(num)
            if entry is None:
                # map.update({num: [ind]})
                map[num] = [ind]
            else:
                # map.update({num: entry.append(ind)})
                entry.append(ind)
            #map.setdefault(num, []).append(ind)

        for (k, v) in map.items():
            other = target - k
            other_ind = map.get(other)

            if other_ind is None:
                continue
            
            if other == k:
                if len(v) >= 2:
                    return[v[0], v[1]]
                else:
                    continue
            

            return [v[0], other_ind[0]]
