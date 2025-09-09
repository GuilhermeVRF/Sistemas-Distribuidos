# server.py

import json
import socket
import threading
import xml.etree.ElementTree as ET

# Inicia o servidor
def iniciar_servidor(host='0.0.0.0', porta=12345):
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((host, porta))
    servidor.listen()

    print(f"Servidor iniciado em {host}:{porta}")

    while True:
        cliente_socket, endereco = servidor.accept()
        thread = threading.Thread(target=tratar_cliente, args=(cliente_socket, endereco))
        thread.daemon = True
        thread.start()

def tratar_cliente(cliente_socket, endereco):
    with cliente_socket:
        print(f"Cliente conectado: {endereco}")
        while True:
            try:
                mensagem = cliente_socket.recv(1024).decode()
                if not mensagem:
                    break
                print(f"Mensagem recebida de {endereco}: {mensagem}")

                parts = mensagem.split('|', 1)
                command = parts[0]
                print(f"Comando: {command}")
                if command == "JSON":
                    json_data = json.loads(parts[1])
                    cliente_socket.sendall(f"Mensagem em JSON de {json_data['nome']}: {json_data['mensagem']}".encode())
                if command == "CSV":
                    csv_data = parts[1].split(',')
                    cliente_socket.sendall(f"Mensagem em CSV de {csv_data[0]}: {csv_data[3]}".encode())

                if command == "XML":
                    xml_data = ET.fromstring(parts[1])
                    mensagem = xml_data.find('mensagem').text
                    cliente_socket.sendall(f"Mensagem em XML de {xml_data.find('nome').text}: {mensagem}".encode())

                if command == "YAML":
                    yaml_data = {}
                    for line in parts[1].strip().split('\n'):
                        key, value = line.split(':', 1)
                        yaml_data[key.strip()] = value.strip()
                    cliente_socket.sendall(f"Mensagem em YAML de {yaml_data['nome']}: {yaml_data['mensagem']}".encode())

                if command == "TOML":
                    toml_data = {}
                    table = parts[1].strip().split('\n')
                    columns = table[1:]
                    for column in columns:
                        key, value = column.split(' = ')
                        toml_data[key.strip()] = value.strip()
                    cliente_socket.sendall(f"Mensagem em TOML de {toml_data['nome']}: {toml_data['mensagem']}".encode())

            except Exception as e:
                print(f"Erro ao receber mensagem de {endereco}: {e}")
                break
        print(f"Cliente desconectado: {endereco}")

if __name__ == "__main__":
    iniciar_servidor()


