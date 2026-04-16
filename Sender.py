import socket
p=61
q=53
e=17
n=p*q
phi=(p-1)*(q-1)
d=pow(e,-1,phi)
message=int(input("Enter the message to be sent: "))
print("Message sent to receiver: ",message)
print("Public key (e,n): ",(e,n))
print("Private key (d,n): ",(d,n))
ciphertext=pow(message,e,n)
print("Ciphertext sent to receiver: ",ciphertext)
sender=socket.socket()
sender.connect(("localhost",7000))
data=str(ciphertext)
sender.send(data.encode())
sender.close()


