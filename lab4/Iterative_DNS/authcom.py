import socket
import threading
import json

host = '127.0.0.1'
port = 55558

records = []

with open("dns_records.txt", 'r') as f:
    content = f.readline()
    while True:
        content = f.readline()
        if content:
            record = content.split()
            records.append(record)
        else:
            break

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((host, port))

def handle(client_address, message):
   message = message.decode('ascii')
   dns_reply = {
        'ip': '',
        'port': -1,
        'flag': -2,
        'que': '',
        'ans': '',
        'type':'',
        'ttl': '',
        'addi': 'No such time of domain name'
    }
   for record in records:
    if record[0] == message:
        dns_reply['que']= message
        dns_reply['ans'] = record[1]
        dns_reply['type'] = record[2]
        dns_reply['ttl'] = record[3]
        dns_reply['flag'] = 1
        dns_reply['addi'] = "Ok"
        break
   json_data = json.dumps(dns_reply) 
   server.sendto(json_data.encode('ascii'), client_address)

def receive():
    while True:
        message, client_address = server.recvfrom(1024)
        thread = threading.Thread(target=handle, args=(client_address, message))
        thread.start()

if __name__ == "__main__":
    receive()
