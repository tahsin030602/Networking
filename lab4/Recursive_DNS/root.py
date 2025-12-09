import socket
import threading
import json

host = '127.0.0.1'
port = 5555
FORMAT = 'utf-8'

server_map = {
    'com': ('127.0.0.1',5556),
    'bd': ('127.0.0.1',5557)
}

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((host, port))

def handle(client_address, message):
   message = message.decode(FORMAT)
   message = json.loads(message)
   try:
       if message['flag'] == 'r':
            sms = message['que'].split('.')
            if sms[-1] == '':
                sms.pop()
            print(sms)
            print(type(message['tld']))
            print(type(server_map['bd']))
            print(server_map[sms[-1]])
            message['tld'] = list(server_map[sms[-1]])
            message['addi'] = f'Redirecting to {sms[-1]} tld server'
            message['local'] = list(client_address)
            address = tuple(message['tld'])
            server.sendto(json.dumps(message).encode(FORMAT),address)

       elif message['flag'] == 'a':
           address = tuple(message['local'])
           server.sendto(json.dumps(message).encode(FORMAT),address)

   except:
       message['flag'] = 'c'
       message['addi'] = f'No such type of top level domain'
       message['local'] = list(client_address)
       server.sendto(json.dumps(message).encode(FORMAT),client_address)

def receive():
    while True:
        message, client_address = server.recvfrom(1024)
        thread = threading.Thread(target=handle, args=(client_address, message))
        thread.start()

if __name__ == "__main__":
    receive()
