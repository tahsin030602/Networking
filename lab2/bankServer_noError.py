import socket
import json

# Simple user database with ID, password, and balance information
user_database = {
    '1': {'password': '1234', 'balance': 1000},
    '2': {'password': '5678', 'balance': 500},
}

def server():
    # Setup server socket
    server_address = ('localhost', 55555)
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(server_address)
    server.listen(5)

    print("Waiting for ATM connection...")
    client, address = server.accept()
    print(f"Connection established with {address}")

    # Receive withdrawal request from ATM
    withdrawal_request = json.loads(client.recv(1024).decode('utf-8'))
    print(f"Withdrawal Request: {withdrawal_request}")

    # Validate user ID and password
    user_id = withdrawal_request.get('id', '')
    user_password = withdrawal_request.get('password', '')
    user = user_database.get(user_id)

    if user is None or user['password'] != user_password:
        server_acknowledgment = 'Failure'
        server_response = 'Invalid ID or password'
    else:
        # Check if the withdrawal amount is valid
        withdrawal_amount = withdrawal_request.get('amount', 0)
        if withdrawal_amount <= 0 or withdrawal_amount > user['balance']:
            server_acknowledgment = 'Failure'
            server_response = 'Invalid withdrawal amount'
        else:
            # Process withdrawal
            user['balance'] -= withdrawal_amount
            server_acknowledgment = 'Success'
            server_response = f'Withdrawal of {withdrawal_amount} successful. Remaining balance: {user["balance"]}'

    # Send server acknowledgment to ATM
    client.send(server_acknowledgment.encode('utf-8'))

    # Send server response to ATM
    client.send(server_response.encode('utf-8'))

    # Close the connection
    client.close()

if __name__ == "__main__":
    server()
