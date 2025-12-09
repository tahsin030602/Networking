import socket
import threading
import json

host = '127.0.0.1'
port = 5558
FORMAT = 'utf-8'

records = []
info_map = {}

with open("dns_record_auth.txt", 'r') as f:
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

print(info_map)
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((host, port))

def handle(client_address, message):
   message = message.decode(FORMAT)
   message = json.loads(message)
   try:
       if message['ans'] in info_map:
           key = message['ans']
           message['ttl'] = info_map[key][2]
           message['ipv'] = info_map[key][1]
           message['ans'] = info_map[key][0]
       message['addi'] = f"Redirecting to {message['que']} server"
       message['flag'] = 'c'
       message['local'] = list(client_address)
       print(message)
       server.sendto(json.dumps(message).encode(FORMAT),client_address)
   except:
       message['flag'] = 'c'
       message['addi'] = f'No such type of auth server'
       message['local'] = list(client_address)
       server.sendto(json.dumps(message).encode(FORMAT),client_address)

def receive():
    while True:
        message, client_address = server.recvfrom(1024)
        thread = threading.Thread(target=handle, args=(client_address, message))
        thread.start()

if __name__ == "__main__":
    receive()
