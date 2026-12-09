class Solution:
    def climbStairs(self, n: int) -> int:
        def fibo(i):
            if i<=2:
                return(i)
            a,b=1,2
            for _ in range(3,i+1):
                curr=a+b
                a=b
                b=curr
            return(b)
        return(fibo(n))