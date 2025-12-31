from calculator.calculator import Calculator 

class TestCalculator: 
    def test_subtract(self): 

        # arrange 
        a = 4321 
        b = 1234 
        cal = Calculator() 

        # act 
        result = cal.subtract(a, b) 
        
        # assert 
        expected = 5555 
        assert result == expected