import os
import socket
import subprocess
import sys
import xml.etree.ElementTree as ET

# Configuration
HOST = '0.0.0.0'
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5000


def parse_task(xml_data):
    root = ET.fromstring(xml_data)
    name_elem = root.find('name')
    script_elem = root.find('script')
    if name_elem is None or script_elem is None:
        raise ValueError("Invalid XML: missing <name> or <script>")
    script_name = (name_elem.text or '').strip()
    script_content = (script_elem.text or '').strip()
    return script_name, script_content


def execute_script(script_name, script_content):
    script_path = f"./{os.path.basename(script_name)}"
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(script_content + '\n')
    os.chmod(script_path, 0o755)

    result = subprocess.run(
        ['/bin/bash', script_path],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        return 'success', result.stdout.strip()
    else:
        err_msg = result.stderr.strip() or result.stdout.strip()
        return 'failed', err_msg


def build_response(script_name, status, output):
    response = ET.Element('response')
    name_elem = ET.SubElement(response, 'name')
    name_elem.text = f' {script_name} '

    status_elem = ET.SubElement(response, 'status')
    status_elem.text = f' {status} '

    output_elem = ET.SubElement(response, 'output')
    output_elem.text = f' {output} '

    return ET.tostring(response, encoding='unicode')


# 1. write code to start server
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen()
print(f"[Executor] Server listening on {HOST}:{PORT}...")

# 2. write a loop to receive tasks, execute them and send results back to Controller node using sockets
while True:
    conn, addr = server_socket.accept()
    with conn:
        print(f"[Executor] Connected by {addr}")
        chunks = []
        while True:
            data = conn.recv(4096)
            if not data:
                break
            chunks.append(data.decode('utf-8'))

        raw_xml = ''.join(chunks).strip()
        if not raw_xml:
            continue

        try:
            script_name, script_content = parse_task(raw_xml)
            print(f"[Executor] Executing {script_name}...")
            status, output = execute_script(script_name, script_content)
        except Exception as e:
            script_name = 'unknown'
            status = 'failed'
            output = str(e)

        response_xml = build_response(script_name, status, output)
        conn.sendall(response_xml.encode('utf-8'))
        print(f"[Executor] Sent response for {script_name} ({status})")
