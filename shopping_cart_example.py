class Cart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def remove(self, item):
        if item in self.items:
            self.items.remove(item)
        else:
            print(f'{item} is not in cart!')

    def list_items(self):
        return self.items

    def __len__(self):
        return len(self.items)

    def __getitem__(self, key):
        return self.items[key]

    def __contains__(self, item):
        return item in self.items

    def __iter__(self):
        return iter(self.items)

cart = Cart()
cart.add('Laptop')
cart.add('Desktop')
cart.add('Mobile')
cart.add('Monitor')
cart.add('Headphones')

for item in cart:
    print(item, end=', ')

print(len(cart))
print(cart[2])

print('Monitor' in cart)
print('Earphones' in cart)

cart.remove('Monitor')
print(cart.list_items())
cart.remove('Earphones')