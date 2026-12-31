class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        edge0 = edges[0]
        edge1 = edges[1]
        return edge0[0] if edge0[0] in edge1 else edge0[1] 
        