import socket

HOST = '127.0.0.1'
PORT = 12345

def enviar_mensagem():
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((HOST, PORT))

        nome = input("Informe seu nome:")
        cpf = input("Informe seu CPF:")
        idade = input("Informe sua idade:")
        mensagem = input("Digite sua mensagem:")

        json = f'{{"nome": "{nome}", "cpf": "{cpf}", "idade": {idade}, "mensagem": "{mensagem}"}}'
        client_socket.sendall(f"JSON|{json}".encode())

        resposta = client_socket.recv(1024).decode()
        print(resposta)

        csv = f"{nome},{cpf},{idade},{mensagem}"
        client_socket.sendall(f"CSV|{csv}".encode())

        resposta = client_socket.recv(1024).decode()
        print(resposta)

        xml = f'<dados><nome>{nome}</nome><cpf>{cpf}</cpf><idade>{idade}</idade><mensagem>{mensagem}</mensagem></dados>'
        client_socket.sendall(f"XML|{xml}".encode())

        resposta = client_socket.recv(1024).decode()
        print(resposta)

        yaml = f'''
            nome: {nome}
            cpf: {cpf}
            idade: {idade}
            mensagem: {mensagem}
        '''
        client_socket.sendall(f"YAML|{yaml}".encode())

        resposta = client_socket.recv(1024).decode()
        print(resposta)

        toml = f'''
            [usuario]
            nome = {nome}
            cpf = {cpf}
            idade = {idade}
            mensagem = {mensagem}
        '''
        client_socket.sendall(f"TOML|{toml}".encode())

        resposta = client_socket.recv(1024).decode()
        print(resposta)
    except Exception as e:
        print("Erro de conexão", f"Não foi possível conectar ao servidor: {e}")
        return


if __name__ == "__main__":
    app = enviar_mensagem()