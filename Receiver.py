import socket
p=61
q=53
e=17
n=p*q
phi=(p-1)*(q-1)
d=pow(e,-1,phi)
print("Public key (e,n): ",(e,n))
print("Private key (d,n): ",(d,n))
receiver=socket.socket()
receiver.bind(("localhost",7000))
receiver.listen(1)
conn,addr=receiver.accept()
data=conn.recv(1024).decode()
ciphertext=int(data)
print("Ciphertext receiver from sender: ",ciphertext)
message=pow(ciphertext,d,n)
print("Decrypted message: ",message)
conn.close()
receiver.close()
