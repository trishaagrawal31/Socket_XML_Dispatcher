Vagrant.configure("2") do |config|
  config.vm.box = "ubuntu/jammy64"

  nodes = [
    { name: "node1", ip: "192.168.56.11" },
    { name: "node2", ip: "192.168.56.12" },
    { name: "node3", ip: "192.168.56.13" }
  ]

  nodes.each do |node|
    config.vm.define node[:name] do |subconfig|
      subconfig.vm.hostname = node[:name]
      subconfig.vm.network "private_network", ip: node[:ip]
      subconfig.vm.provider "virtualbox" do |vb|
        vb.memory = "512"
        vb.cpus = 1
      end
    end
  end

  config.vm.provision "ansible" do |ansible|
    ansible.playbook = "ansible/deploy_executor.yml"
  end
end
