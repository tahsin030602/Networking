import socket
import threading
import json

hosts = '127.0.0.1'
ports = 4444
FORMAT = 'utf-8'

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((hosts, ports))

dns_map = {}

def handle(client_address, message):
    message = message.decode(FORMAT)
    message = json.loads(message)
    if message['flag'] == 'r':
        if message['que'] in dns_map:
            dns_reply = dns_map[message['que']]
            dns_reply = json.dumps(dns_reply)
            server.sendto(dns_reply.encode(FORMAT), client_address)
        else:
            message['client'] = list(client_address)
            root_server = ('127.0.0.1',5555)
            message['root'] = list(root_server)
            message['flag'] = 'l'
            server.sendto(json.dumps(message).encode(FORMAT),root_server)

    elif message['flag'] == 'c':
       dns_map[message['que']] = message
       address = tuple(message['client'])
       message = json.dumps(message)
       server.sendto(message.encode(FORMAT),address)
    
    elif message['flag'] == 't':
        print(message['addi'])
        address = tuple(message['tld'])
        server.sendto(json.dumps(message).encode(FORMAT),address)
    elif message['flag'] == 'a':
        address = tuple(message['auth'])
        print(message['addi'])
        server.sendto(json.dumps(message).encode(FORMAT),address)
    else:
        message['addi'] = f'something wrong'
        message['flag'] = 'w'
        address = tuple(message['client'])
        try:
            server.sendto(json.dumps(message).encode(FORMAT),address)
        except:
            print("A error occur")

def receive():
    while True:
        message, client_address = server.recvfrom(1024)
        thread = threading.Thread(target=handle, args=(client_address, message))
        thread.start()

if __name__ == "__main__":
    receive()
