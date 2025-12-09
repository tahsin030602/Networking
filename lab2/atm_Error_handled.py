import socket
import json
import random
import timeit

def atm():
    # Establish connection to the server
    server_address = ('localhost', 55555)
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(server_address)

    # Take user input for ID, password, and withdrawal amount
    user_id = input("Enter your ID: ")
    user_password = input("Enter your password: ")
    withdrawal_amount = int(input("Enter withdrawal amount: "))

    # Construct withdrawal request
    withdrawal_request = {
        'id': user_id,
        'password': user_password,
        'amount': withdrawal_amount
    }

    # Send withdrawal request to the server
    client.send(json.dumps(withdrawal_request).encode('utf-8'))

    # Counter for attempts in the while loop
    attempt_count = 0

    # Measure the start time
    start_time = timeit.default_timer()

    # Generate random number until it's greater than 2
    while True:
        random_num = random.randint(1, 100)
        attempt_count += 1
        if random_num > 30:
            break

    # Measure the end time
    end_time = timeit.default_timer()

    # Calculate and print the time taken
    time_taken = (end_time - start_time) * 1e6
    print(f"Total time taken: {time_taken} microseconds")

    # Print the number of attempts
    print(f"Number of attempts: {attempt_count}")
    
    # Receive server acknowledgment
    acknowledgment = client.recv(1024).decode('utf-8')
    print(f"Server Acknowledgment: {acknowledgment}")

    # Receive server response
    response = client.recv(1024).decode('utf-8')
    print(f"Server Response: {response}")

    # Close the connection
    client.close()

if __name__ == "__main__":
    atm()
