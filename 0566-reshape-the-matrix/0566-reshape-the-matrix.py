class Solution(object):
    def matrixReshape(self, mat, r, c):
        reshaped=[[0]*c for _ in range(r)]
        if r*c != (len(mat) * len(mat[0])):
            return mat
        count=0
        for i in range(len(mat)):
            for j in range(len(mat[0])):
                reshaped[count//c][count%c]=mat[i][j]
                count+=1
        return reshaped
        