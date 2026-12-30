packer { required_plugins { amazon = { source="github.com/hashicorp/amazon", version="~> 1" } } }
source "amazon-ebs" "ubuntu" { region="ap-south-1", instance_type="t3.micro", source_ami_filter { filters={name="ubuntu/images/*ubuntu-jammy-22.04-amd64-server-*"}, owners=["099720109477"], most_recent=true }, ssh_username="ubuntu", ami_name="hardened-{{timestamp}}" }
build { sources=["source.amazon-ebs.ubuntu"], provisioner "ansible" { playbook_file="playbook.yml" } }
