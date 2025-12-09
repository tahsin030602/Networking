import requests
import socket
import threading
import random
import os

CLIENT_FOLDER = "client_folder"
folder_name = 'download'

nickname = input("Choose your nickname: ")

SERVER_URL = 'http://127.0.0.1:55559'
#request type define
LIST_ENDPOINT = '/list'
DATA_ENDPOINT = '/data'
CLOSE_ENDPOINT = '/close'
SEARCH_ENDPOINT = '/search'

#making download path
folder_path = os.path.join(CLIENT_FOLDER, folder_name)
try:
    os.makedirs(folder_path)
except:
    print(f"Already exists")

#list request no need to carry any data so i use here get
def list_files():
    response = requests.get(SERVER_URL + LIST_ENDPOINT)
    #process response
    if response.status_code == 200:
        print(response.text) 
    else:
        print("Error listing files")

def download_file(file_name):
    #it need to carry extra data [file_name] so here use post to request
    data = f'{nickname}:{file_name}'
    response = requests.post(SERVER_URL + DATA_ENDPOINT, data=data)

    if response.status_code == 200:
        file_path = os.path.join(folder_path, file_name)
        with open(file_path, "wb") as file:
            file.write(response.content)
        print(f"File {file_name} downloaded successfully")
    else:
        print(f"{response.status_code}: {response.text}")
    

def close_connection():
    #here nick name is constant put and get both can use. i use put
    data = f'{nickname}:close'
    response = requests.post(SERVER_URL + CLOSE_ENDPOINT, data=data)
    #responsing sms
    if response.status_code == 200:
        print("Connection closed successfully")
    else:
        print(f"Error closing connection: {response.text}")

def search_file(file_name):
    #it need to carry extra data [file_name] so here use post to request
    data = f'search:{file_name}'
    response = requests.post(SERVER_URL + SEARCH_ENDPOINT, data=data)
    print(response.text)

print('Enter [list] to see file,[search] to serach file, [file_name] to download, and [close or ctrl+c] to stop')

while True:
    message = input()
    if message.lower() == 'list':
        list_files()
    elif message.lower() == 'close':
        close_connection()
        break
    elif message.lower() == 'search':
        file = input('Enter file name to search   ')
        search_file(file)
    elif message:
        download_file(message)
