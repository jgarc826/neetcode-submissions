class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        array = list(zip(position,speed))
        array.sort(reverse = True)
        stack = []
        
        for x in range(len(array)):
            position,speed = array[x]
            time = (target - position) / speed
            if not stack:
                stack.append(time)
                continue
            time_at_top = stack[-1]
            if time <= time_at_top:
                continue
            stack.append(time)
        return len(stack)

            










            






        

        