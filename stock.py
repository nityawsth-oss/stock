def stockportfolio():
    return {
        'AAPL': 50,
        'GOOGL': 30,
        'MSFT': 20
    }
print(stockportfolio())
stockportfolio()['AAPL'] = 60
print(stockportfolio())
