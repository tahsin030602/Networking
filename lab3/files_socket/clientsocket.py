import socket
import threading
import random
import os
CLIENT_FOLDER = "client_folder"
folder_name = 'download'

nickname = input("Choose your nickname: ")

# Connecting To Server
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('192.168.0.111', 55556))
SIZE = 1024
FORMAT = 'utf-8'

#define download path
folder_path = os.path.join(CLIENT_FOLDER, folder_name)
try:
    os.makedirs(folder_path)
except:
    pass

#send nick name to store user info
client.send(nickname.encode(FORMAT))


def receive():
    while True:
        try:
            #receive response sms
            msg = client.recv(SIZE).decode(FORMAT)
            if msg:
                taken = msg.split(":")
                # if response sms tag is list then print it to show the list of file
                if taken[0] == 'LIST':
                    for item in taken[1:]:
                        print(item)
                # if response sms tag is data then open a file and write bits to it
                elif taken[0] == 'DATA':
                    file_name = taken[1]
                    file_path = os.path.join(folder_path, file_name)
                    print(file_path)
                    print("File download start")
                    #it indicate content send over
                    ending_string = 'FILE_TRANSMISSION_COMPLETE'.encode()
                    with open(file_path, 'wb') as file:
                        while True:
                            #receiving content
                            content = client.recv(SIZE)
                            if content.endswith(ending_string):
                                content = content[:-len(ending_string)]
                                break
                            file.write(content)
                        file.write(content)
                        print("File downloaded successful")
                elif taken[0] == 'CLOSE':
                    break
                elif taken[0] == 'Error':
                    print(taken[1])
        except:
            print("An error occured!")
            client.close()
            break

print('Enter [list] to see file [search] to search file [file_name] to download and [close or ctrl+c] to stop')

def write():
    while True:
        message = input()
        if(message.upper()=='SEARCH'):
            #search need to file name input to find data
            file = input('Enter file name to search  ')
            message = f'{message}:{file}'
        else:
            #to download and list command we need only one type data so i add nickname with it to make it two split
            message = f'{nickname}:{message}'
        client.send(message.encode(FORMAT))
        if(message.upper()=='CLOSE'):
            break

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()