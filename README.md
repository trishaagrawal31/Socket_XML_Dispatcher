# NSSA 220: Socket-Based XML Dispatcher Engine (with Vagrant & Ansible)

## Folder Structure
- `Vagrantfile` — Spins up 3 Ubuntu 22.04 VMs (`node1`: 192.168.56.11, `node2`: 192.168.56.12, `node3`: 192.168.56.13) and triggers Ansible provisioning.
- `ansible/deploy_executor.yml` — Installs Python 3, copies `executor/executor.py` to `/opt/executor/executor.py`, and enables/starts the `xml-executor` systemd service on port `5000`.
- `controller/dispatcher.py` — Reads `inventory.txt`, packages `.sh` tasks from `tasks/` into XML, and sends them round-robin over TCP sockets.
- `controller/inventory.txt` — Target executor IPs and ports (`192.168.56.11:5000`, `192.168.56.12:5000`, `192.168.56.13:5000`).
- `controller/tasks/` — The 6 sample Bash scripts (`get_cores.sh` intentionally includes `nprocs` to demonstrate failed task `stderr` reporting).
- `executor/executor.py` — TCP socket server that parses `<task>` XML, runs the script via `subprocess`, and returns `<response>` XML.

## Quick Start
1. Start and provision all 3 VMs:
   ```bash
   vagrant up
   ```
2. Run the dispatcher from the `controller` directory:
   ```bash
   cd controller
   python3 dispatcher.py
   ```
3. Check service status/logs on any VM (optional):
   ```bash
   vagrant ssh node1 -c "sudo systemctl status xml-executor"
   ```
4. Stop or remove VMs when finished:
   ```bash
   vagrant halt        # pause VMs
   vagrant destroy -f  # delete VMs
   ```
