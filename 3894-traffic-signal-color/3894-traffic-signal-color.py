class Solution(object):
    def trafficSignal(self, timer):
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"
        """
        :type timer: int
        :rtype: str
        """
        