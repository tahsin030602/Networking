import socket
import json
host = '127.0.0.1'
port = 4444
FORMAT = 'utf-8'

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


def send_message(message):
    dns_reply = {
        'flag': 'r',
        'que': '',
        'ans': '',
        'type': 'http',
        'ttl': '30',
        'ipv':'',
        'client': ('string_value', 42444),
        'local':('string',4444),
        'root':('string',4444),
        'tld' : ('string',4000),
        'auth': ('string',5000),
        'addi': 'No such time of top server'
    }
    dns_reply['que'] = message
    my_tuple = (host, port)
    dns_reply['local'] = my_tuple
    dns_que = json.dumps(dns_reply)
    client.sendto(dns_que.encode(FORMAT), my_tuple)

user_input = input("Enter a message to send: ")
send_message(user_input,)

if __name__ == "__main__":
    try:
        while True:
            reply, server_address = client.recvfrom(1024)
            res = json.loads(reply)
            print(f"We are now conneting {res['que']} via {res['ans']} ip address using {res['type']} protocol")
    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        client.close()
