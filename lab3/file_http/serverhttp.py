from http.server import BaseHTTPRequestHandler, HTTPServer
import socket
import threading
import random
import os

SERVER_FOLDER = "server_folder"

host = '127.0.0.1'
port = 55559
SIZE = 1024
FORMAT = 'utf-8'

#define uplod path
path = os.path.join(SERVER_FOLDER, "uploads")

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        #response on get request, only list request no need to send extra variable type data so here we can use get
        if self.path == '/list':
            #responsing the request
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            #find the files contain it upload folder to response list command
            files = sorted(os.listdir(path))
            file_list = '\n'.join(files)
            #data of response
            self.wfile.write(file_list.encode(FORMAT))
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write("404 Not Found".encode(FORMAT))

    def do_POST(self):
        #response on post request, here doanload file name and search command file name
        #file chage per command. So send extra data we use put command
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length).decode('utf-8') # read data containg by put command
        nick, file_name = post_data.split(':') # split data

        if file_name.upper() == 'CLOSE':
            self.send_response(200)
            self.end_headers()
            #data of response
            self.wfile.write('CLOSE:a'.encode(FORMAT))
            try:
                self.client.close()
            except:
                print("Error closing client")
        elif nick.upper() == 'SEARCH':
            file_name = file_name.upper()
            #find the files contain it upload folder to response list command
            files = sorted(os.listdir(path))
            mess = ''
            for file in files:
                if file_name in file.upper():
                    mess = f'{mess}{file}\n'
            mess = mess[:-1]
            #responsing the request
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            #data of response
            self.wfile.write(mess.encode(FORMAT))
        else:
            ok = True
            try:
                file_path = os.path.join(path, file_name)
                with open(file_path, "rb") as file:
                    file_data = file.read()
            # except:
            #     mess = f'Error:No such file'
            #     ok = False
            #404 send when file not find but make it same as file share by socket i send response using code 200 both
            #file find or not found
            #responsing the request
            # if ok:
            #     self.send_response(200)
            # else:
            #     self.send_response(404)  
            #making samilar to task1
                    self.send_response(200)
                    self.send_header('Content-type', 'application/octet-stream')
                    self.send_header('Content-Disposition', f'attachment; filename="{os.path.basename(file_path)}"')
                    self.end_headers()
                    self.wfile.write(file_data)
                print(f'{nick} to {file_name} send')
            except FileNotFoundError:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'File not found')

def run(server_class=HTTPServer, handler_class=MyHandler):
    server_address = (host, port)
    httpd = server_class(server_address, handler_class)
    print(f"Server is listening on http://{host}:{port}")
    httpd.serve_forever()

threading.Thread(target=run).start()
