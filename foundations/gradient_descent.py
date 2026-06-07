class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        minimizer = init
        while iterations>0:
            fx = 2*minimizer
            minimizer= minimizer - fx*learning_rate 
            iterations-=1
        return round(minimizer, 5)
    