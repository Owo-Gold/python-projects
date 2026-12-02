import requests

class Currency:
    def __init__(self, amount, base):
        self.amount = amount
        self.base = base

    @classmethod 
    def from_dict(cls, data):
        return cls(data['rate'], data['code'])


def load():

    try:
        response = requests.get("https://open.er-api.com/v6/latest/USD")

    except requests.exceptions.RequestException as e:
        print(f"Could not reach API: {e}")
        return []

    if response.status_code == 200:
        #print(response.json())
        full_data = response.json()
        currency_data = full_data.get("rates", {})

        currencies = []
        for code, rate in currency_data.items():

            data = {'code': code, 'rate': rate}
            one_currency = Currency.from_dict(data)
            currencies.append(one_currency)
            #print(currency)

        return currencies

        
    else:
        print(f"data not found {response.status_code }")
        return []



def convert_amount(amount, target_code, rates):
    total = 0
    found = False
    for c in rates:

        if c.base.upper() == target_code.strip().upper():
            total = amount * c.amount
            print(c.base, c.amount)
            found=True

    print(f"The total amount is {total:.2f}")

    if not found:
         print("The target code is not founf")

        
if __name__ == "__main__":
    my_currency = load()
    convert_amount(10, "GBP", my_currency)