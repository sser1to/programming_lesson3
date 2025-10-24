class Product:
    """Класс продукта"""

    def __init__(self, name, price, stock, category):
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category


class Order:
    """Класс заказа"""

    def __init__(self, customer, items, discount=0, tax_rate=0):
        self.customer = customer
        self.items = items
        self.discount = discount
        self.tax_rate = tax_rate
    

    def calculate_total(self):
        """Расчет цены заказа с учетом скидок и налогов"""
        subtotal = sum(item['product'].price * item['quantity'] for item in self.items)
        discounted = subtotal * (1 - self.discount)
        total = discounted * (1 + self.tax_rate)
        return total


class Customer:
    """Класс клиента"""

    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.order_history = []
    

    def add_order(self, order):
        """Добавление заказа в историю заказов клиента"""
        self.order_history.append(order)


class ShoppingCart:
    """Класс корзины покупок"""

    def __init__(self):
        self.items = []
    

    def add_item(self, product, quantity):
        """Добавление товара в корзину"""
        for item in self.items:
            if item['product'] == product:
                item['quantity'] += quantity
                return
        self.items.append({'product': product, 'quantity': quantity})
    
    
    def remove_item(self, product):
        """Удаление товара из корзины"""
        self.items = [item for item in self.items if item['product'] != product]
    

    def update_quantity(self, product, quantity):
        """Обновление количества товара в корзине"""
        for item in self.items:
            if item['product'] == product:
                item['quantity'] = quantity
                return
    

    def checkout(self, customer, discount=0, tax_rate=0):
        """Оформление заказа"""
        order = Order(customer, self.items.copy(), discount, tax_rate)
        customer.add_order(order)
        self.items = []
        return order

if __name__ == "__main__":
    # Тестирование
    product1 = Product("Ноутбук", 50000, 10, "Электроника")
    product2 = Product("Мышь", 1000, 50, "Аксессуары")
    product3 = Product("Клавиатура", 3000, 30, "Аксессуары")

    customer = Customer("Иван Иванов", "ivan@example.com")

    cart = ShoppingCart()

    cart.add_item(product1, 1)
    cart.add_item(product2, 2)
    cart.add_item(product3, 1)

    print("Товары в корзине:")
    for item in cart.items:
        print(f"{item['product'].name} x {item['quantity']} = {item['product'].price * item['quantity']} руб.")

    cart.update_quantity(product2, 3)
    print("\nПосле обновления количества продуктов:")
    for item in cart.items:
        print(f"{item['product'].name} x {item['quantity']} = {item['product'].price * item['quantity']} руб.")

    cart.remove_item(product3)
    print("\nПосле удаления товара:")
    for item in cart.items:
        print(f"{item['product'].name} x {item['quantity']} = {item['product'].price * item['quantity']} руб.")

    order = cart.checkout(customer, discount=0.1, tax_rate=0.2)

    print(f"\nЗаказ оформлен для {order.customer.name}")
    print(f"Итоговая цена: {order.calculate_total():.2f} руб.")

    print(f"\nИстория заказов покупателя {customer.name}:")
    for i, ord in enumerate(customer.order_history, 1):
        print(f"Заказ {i}: {ord.calculate_total():.2f} руб.")

    print(f"\nКорзина после оформления заказа: {len(cart.items)} товаров")