from pyats import aetest, topology

from connections.ssh_connection import SshConnection
from commands import command_list

host = "92.81.55.146"
port = 5117

dev = SshConnection(host, port, "admin", "Cisco@135")
dev.connect()
dev.configure("show run")
