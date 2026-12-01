class Payment:
    def __init__(self,payment_mode,amount):
        self.payment_mode=payment_mode
        self.amount=amount

class Order:
    def __init__(self,order_id,product_name,payment_mode,amount):
        self.order_id=order_id
        self.product_name=product_name
        self.payment=Payment(payment_mode,amount)

    def display_order(self):
        print("===========ORDER AND PAYMENT INFORMATION===========")
        print("Order ID: ",self.order_id)
        print("Product Name: ",self.product_name)
        print("Payment Mode: ",self.payment.payment_mode)
        print("Amount: ",self.payment.amount)


o_i=int(input("Enter order ID: "))
p_n=input("Enter product name: ")
p_m=input("Enter payment mode: ")
a=float(input("Enter amount: "))

o1=Order(o_i,p_n,p_m,a)

o1.display_order()

del o1
#composition