import socket
import threading

host = '192.168.0.111'
port = 55558

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen(5)

clients = []
nicknames = []

def broadcast(message):
    for client in clients:
        client.send(message)

def is_prime(number):
    if number == 0 or number == 1:
        return False
    elif number == 2:
        return True
    else:
        for i in range(2, number):
            if number % i == 0:
                return False
                break
            else:
                return True
    
def broadcastisprime(num):
    isPrime = is_prime(num)
    mess = ""
    if isPrime:
        mess = f"{num} is a prime number"
    else:
        mess = f"{num} is not a prime number"
    mess = mess.encode('ascii')
    broadcast(mess)

def is_palindrome(s):
    return s == s[::-1]

def handle(client):
    while True:
        try:
            message = client.recv(1024)
            mes = message.decode('ascii')
            if mes == '0':
                mess =  client.recv(1024)
                mess = mess.decode('ascii')
                print(mess)
                mess = mess.lower()
                mess = mess.encode('ascii')
                broadcast(mess)
            if mes == '1':
                mess =  client.recv(1024)
                mess = mess.decode('ascii')
                print(mess)
                mess = mess.upper()
                mess = mess.encode('ascii')
                broadcast(mess)
            elif mes == '2':
                mess =  client.recv(1024)
                mess = mess.decode('ascii')
                try:
                    num = int(mess)
                    broadcastisprime(num)
                except:
                    messs = f"This is not a number"
                    messs = messs.encode('ascii')
                    broadcast(messs)
            elif mes == '3':
                mess =  client.recv(1024)
                mess = mess.decode('ascii')
                ispal = is_palindrome(mess)
                mes = ''
                if ispal:
                    mes = f'{mess} is a palindrome'
                else:
                    mes = f'{mess} is not a palindrome'
                mes = mes.encode('ascii')
                broadcast(mes)
            elif mes == 'exit':
                broadcast(message)
            else:
                mess = f"Choose correct option"
                mess = mess.encode('ascii')
                broadcast(mess)
                
        except:
            # Removing And Closing Clients
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            broadcast('{} left!'.format(nickname).encode('ascii'))
            nicknames.remove(nickname)
            break




# Receiving / Listening Function
def receive():
    while True:
        # Accept Connection
        client, address = server.accept()
        print("Connected with {}".format(str(address)))

        # Request And Store Nickname
        client.send('NICK'.encode('ascii'))
        nickname = client.recv(1024).decode('ascii')
        nicknames.append(nickname)
        clients.append(client)

        # Print And Broadcast Nickname
        print("Nickname is {}".format(nickname))
        broadcast("{} joined!".format(nickname).encode('ascii'))
        client.send('Connected to server!'.encode('ascii'))

        # Start Handling Thread For Client
        thread = threading.Thread(target=handle, args=(client,))
        thread.start()


print("Server is listing...")
receive()
