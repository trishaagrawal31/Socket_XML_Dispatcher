import os
import socket
import xml.etree.ElementTree as ET

# Configuration
INVENTORY_FILE = 'inventory.txt'
TASKS_DIR = 'tasks'


# Complete this function
def read_inventory(file_path):
    """Reads the inventory.txt file and returns a list of (ip, port) tuples."""
    hosts = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            ip, port = line.split(':')
            hosts.append((ip.strip(), int(port.strip())))
    return hosts


# Complete this function
def load_and_package_tasks(tasks_dir):
    """Reads .sh files, constructs an XML payload for each, and returns a list of tasks."""
    tasks = []
    for filename in sorted(os.listdir(tasks_dir)):
        if not filename.endswith('.sh'):
            continue
        file_path = os.path.join(tasks_dir, filename)
        with open(file_path, 'r', encoding='utf-8') as f:
            script_content = f.read().strip()

        task_elem = ET.Element('task')
        name_elem = ET.SubElement(task_elem, 'name')
        name_elem.text = f' {filename} '

        script_elem = ET.SubElement(task_elem, 'script')
        script_elem.text = f'\n{script_content}\n'

        xml_str = ET.tostring(task_elem, encoding='unicode')
        tasks.append(xml_str)
    return tasks


# Complete this function
def dispatch_tasks(hosts, tasks):
    """Distributes tasks to hosts using round-robin logic and dispatches them via sockets."""
    if not hosts or not tasks:
        return

    for idx, xml_payload in enumerate(tasks):
        ip, port = hosts[idx % len(hosts)]
        print(f"\n--- Dispatching Task {idx + 1} to {ip}:{port} ---")
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.connect((ip, port))
                sock.sendall(xml_payload.encode('utf-8'))
                sock.shutdown(socket.SHUT_WR)

                chunks = []
                while True:
                    data = sock.recv(4096)
                    if not data:
                        break
                    chunks.append(data.decode('utf-8'))

            raw_response = ''.join(chunks).strip()
            print("Received XML Response:")
            print(raw_response)

            resp_root = ET.fromstring(raw_response)
            name = (resp_root.findtext('name') or '').strip()
            status = (resp_root.findtext('status') or '').strip()
            output = (resp_root.findtext('output') or '').strip()
            print(f"Summary -> Task: {name} | Status: {status} | Output: {output}")
        except Exception as e:
            print(f"Failed to dispatch to {ip}:{port}: {e}")


# do not change the main function
if __name__ == '__main__':

    hosts = read_inventory(INVENTORY_FILE)
    for host in hosts:
        print(host)
        
    tasks = load_and_package_tasks(TASKS_DIR)
    for task in tasks:
        print(task)

    dispatch_tasks(hosts, tasks)
    print("Done!!!")
