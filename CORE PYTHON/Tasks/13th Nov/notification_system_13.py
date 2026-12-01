# Task 13: Notification System 
# 
# Concept: Abstraction + Method Overriding + Polymorphism 
# 
# Question: Develop a notification system that supports multiple communication channels. 
# 
#  Create an abstract class Notification. 
# 
# Abstract method: send(message) 
# 
# 
# Create the following child classes: ● EmailNotification ● SMSNotification ● WhatsAppNotification 
# Each child class must implement the send() method according to its notification type. 
# 
# Expected Output: 
# Email → Sending email: "Your order is confirmed"  SMS → Sending SMS: "Your order is confirmed"  WhatsApp → Sending WhatsApp message: "Your order is confirmed" 
# 
# 
# Requirements: 
# 1. Create an abstract class Notification. 
# 2. Define the abstract method send(message). 
# 3. Implement the method in all three child classes. 
# 4. Create objects for each notification type. 
# 5. Pass the same message to all objects. 
# 6. Demonstrate abstraction and polymorphism by calling the same method on different objects. 
# 
# 
# Final Objective: Understand how abstraction hides implementation details and how polymorphism allows the same method to perform different actions depending on the object. 


from abc import ABC, abstractmethod

class Notification(ABC):

    @abstractmethod
    def send(self,message):
        pass


class EmailNotification(Notification):
    def send(self,message):
        print('Email → Sending email: "'+message+'"')


class SMSNotification(Notification):
    def send(self,message):
        print('SMS → Sending SMS: "'+message+'"')


class WhatsAppNotification(Notification):
    def send(self,message):
        print('WhatsApp → Sending WhatsApp message: "'+message+'"')


def send_notification(notification,message):
    notification.send(message)


e=EmailNotification()
s=SMSNotification()
w=WhatsAppNotification()

message="Your order is confirmed"

send_notification(e,message)
send_notification(s,message)
send_notification(w,message)


# Email → Sending email: "Your order is confirmed"
# SMS → Sending SMS: "Your order is confirmed"
# WhatsApp → Sending WhatsApp message: "Your order is confirmed"