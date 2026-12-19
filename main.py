def convert(rub, rate):
    return rub / rate

if __name__ == "__main__":
    print(f"900 RUB = {convert(900, 90):.2f} USD")

def to_rubles(amount, rate):
    return amount * rate
