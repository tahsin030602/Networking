import socket
import threading
import json

host = '127.0.0.1'
port = 5557
FORMAT = 'utf-8'

records = []
info_map = {}
server_map = {
    'cse.du.ac': ('127.0.0.1',5558)
}

with open("dns_records.txt", 'r') as f:
    content = f.readline()
    while True:
        content = f.readline()
        if content:
            record = content.split()
            records.append(record)
            key = record[0]
            if key in info_map:
                continue
            else:
                info_map[key] = record[1:]
        else:
            break

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((host, port))

def handle(client_address, message):
   message = message.decode(FORMAT)
   message = json.loads(message)
   try:
       if message['flag'] == 'r':
            message['ans'] = message['que']
            if message['ans'] in info_map:
                while message['ans'] in info_map:
                    print(message['ans'])
                    if info_map[message['ans']][1] == 'MX':
                        message['type'] = 'smtp'
                    message['ans'] = info_map[message['ans']][0]
            message['auth'] = list(server_map['cse.du.ac'])
            message['addi'] = f'Redirecting to cse.du.ac auth server'
            message['flag'] = 'r'
            address = tuple(message['auth'])
            server.sendto(json.dumps(message).encode(FORMAT),address)
       elif message['flag'] == 'a':
           address = tuple(message['root'])
           server.sendto(json.dumps(message).encode(FORMAT),address)
   except:
       message['flag'] = 'c'
       message['addi'] = f'No such type of auth server'
       server.sendto(json.dumps(message).encode(FORMAT),client_address)

def receive():
    while True:
        message, client_address = server.recvfrom(1024)
        thread = threading.Thread(target=handle, args=(client_address, message))
        thread.start()

if __name__ == "__main__":
    receive()
