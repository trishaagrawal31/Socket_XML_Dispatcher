# Vagrantfile: three Ubuntu VMs that will run executor.py
Vagrant.configure("2") do |config|

  # VirtualBox settings (applies to all VMs)
  config.vm.provider "virtualbox" do |vb|
    vb.memory = "1024"
    vb.cpus = 1
  end

  # Node1
  config.vm.define "node1" do |node1|
    node1.vm.box = "ubuntu/jammy64"
    node1.vm.hostname = "node1"
    node1.vm.network "private_network", ip: "192.168.56.11"
  end

  # Node2
  config.vm.define "node2" do |node2|
    node2.vm.box = "ubuntu/jammy64"
    node2.vm.hostname = "node2"
    node2.vm.network "private_network", ip: "192.168.56.12"
  end

  # Node3
  config.vm.define "node3" do |node3|
    node3.vm.box = "ubuntu/jammy64"
    node3.vm.hostname = "node3"
    node3.vm.network "private_network", ip: "192.168.56.13"
  end
end