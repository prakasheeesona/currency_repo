from forex_python.converter import CurrencyRates
c=CurrencyRates()
amount=float(input("Enter the amount to convert: "))
rate=c.get_rate('USD', 'INR') 
result=amount*rate
print(f"{amount} USD is equal to {result} INR at the current exchange rate of {rate}.")