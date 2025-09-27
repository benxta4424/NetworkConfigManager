import time
import paramiko
from aiofiles import stderr


class SshConnection:
    def __init__(self, hos, por, usr, passw):
        self.hos = hos
        self.por = por
        self.usr = usr
        self.passw = passw
        self.ssh = None

    def connect(self):
        self.ssh = paramiko.SSHClient()
        self.ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        self.ssh.connect(
            hostname = self.hos,
            port= self.por,
            username = self.usr,
            password = self.passw
        )

    def configure(self, cmd: str):
        stdin, stdout, stderr = self.ssh.execute_command(cmd)
        return stdout.read().decode()

