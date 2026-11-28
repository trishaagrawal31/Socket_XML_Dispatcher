# Socket-Based XML Dispatcher Engine

A three-node Vagrant and Ansible project that distributes Bash tasks from a controller to executor servers using TCP sockets and XML messages.

## Project Structure

- `Vagrantfile` - Creates the `node1`, `node2`, and `node3` Ubuntu virtual machines.
- `hosts` - Ansible inventory with each VM's SSH settings.
- `playbook.yml` - Copies `executor.py` to each VM and starts it.
- `start_executor.sh` - Stops an existing executor and starts a new copy in the background.
- `controller/dispatcher.py` - Reads the inventory and sends packaged XML tasks to the executors in round-robin order.
- `controller/inventory.txt` - Controller-side executor addresses.
- `controller/tasks/` - Six Bash tasks, including `get_cores.sh`.
- `executor/executor.py` - Receives task XML, executes the Bash script, and returns a response XML.

## Requirements

- VirtualBox
- Vagrant
- Ansible
- Python 3

## Setup

1. Start the three virtual machines:

   ```bash
   vagrant up
   ```

2. Deploy and start the executor service on all nodes:

   ```bash
   ansible-playbook -i hosts playbook.yml
   ```

3. From the project root, run the dispatcher:

   ```bash
   cd controller
   python3 dispatcher.py
   ```

## How It Works

The dispatcher reads executor addresses from `controller/inventory.txt`, reads the Bash scripts from `controller/tasks/`, wraps each script in XML, and sends it to the nodes in round-robin order. Each executor writes the received script to disk, runs it with Bash, and sends back an XML response containing the task name, status, and output or error.

The `get_cores.sh` task intentionally contains `nprocs` instead of `nproc` so that the demo includes a failed task and demonstrates stderr capture and failed-response handling.

## Useful Commands

Check executor processes and logs on a VM:

```bash
vagrant ssh node1 -c "ps aux | grep executor.py | grep -v grep"
vagrant ssh node1 -c "cat ~/executor/executor.log"
```

Stop all virtual machines:

```bash
vagrant halt
```
