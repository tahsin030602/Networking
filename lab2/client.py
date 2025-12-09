import socket
import threading

nickname = input("Choose your nickname: ")

# Connecting To Server
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 55558))


def receive():
    while True:
        try:
            # Receive Message From Server
            # If 'NICK' Send Nickname
            message = client.recv(1024).decode('ascii')
            if message == 'NICK':
                client.send(nickname.encode('ascii'))
            if message=='exit':
                break
            else:
                print(message)
        except:
            # Close Connection When Error
            print("An error occured!")
            client.close()
            break

print("Choose 0 for lower, 1 to upper, 2 for prime, and 3 for palindrome, exit for leave")
def write():
    while True:
        message = input()
        client.send(message.encode('ascii'))
        if(message == 'exit'):
            break
        if message >='1' and message <='3':
            mess = input()
            client.send(mess.encode('ascii'))

# Starting Threads For Listening And Writing
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()