import socket
import json
host = '127.0.0.1'
port = 55558

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def send_message(message):
    client.sendto(message.encode('ascii'), (host, port))

user_input = input("Enter a message to send: ")
send_message(user_input,)

connection_type = 'http'

if __name__ == "__main__":
    try:
        while True:
            reply, server_address = client.recvfrom(1024)
            res = json.loads(reply)
            if res['type'] == 'MX':
                connection_type = 'smtp'

            if res['flag'] == 1 and res['type'] == 'A':
                print(f"{user_input} site connecting via {res['ans']} ip using {connection_type} protocol")
                break
            elif res['flag'] == 1 and res['type'] == 'AAAA':
                print(f"{user_input} site connecting via {res['ans']} ip using {connection_type} protocol")
                break
            elif res['flag'] == -2:
                print(f"{res['addi']}")
                break
            else:
                send_message(res['ans'])  

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        client.close()
