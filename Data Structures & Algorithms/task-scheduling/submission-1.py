class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        timers = dict()
        
        for task in tasks:
            if task in timers:
                timers[task] += 1
            else:
                timers.setdefault(task, 1)

        #sorts the frequency of the most frequent value in dict
        sort = sorted(timers.values(), reverse = True)
        counter = 0
        i = 0
        while i < len(sort) and sort[i] == sort[0]:
            counter += 1
            i += 1
        
        cycles = (sort[0] - 1) * (n + 1) + counter
        return max(cycles, len(tasks))
        
        

            
"""
        A A A ->
        A I I A I I A
        o = 7

        A D B C A A D B A ->
        A D B A D B A C I A ->
        o = 10

        A A A A A B B B C D E F ->
        A B C A B D A B E A F I A
        takes the length of the entire list



        A B A A ->
        A B I A I I A
        o = 7

        A B C A B C ->
        A B C A B C
        o = 6

        A A
        A I I A

        X X Y Y
        X Y I

        idles = (max_element_count - 1 * n + 1) + 1
        output = max(idles, len(tasks))
        """
            








