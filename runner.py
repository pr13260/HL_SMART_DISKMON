from subprocess import Popen, PIPE
import json

def run_command(command):
    process = Popen(command, stdout=PIPE, stderr=PIPE, shell=True)
    out, err = process.communicate()
    return out.decode('utf-8'), err.decode('utf-8'), process.returncode

def get_drive_list():
    command = "lsblk -o NAME,TYPE,SIZE,MOUNTPOINT -J"
    out, err, returncode = run_command(command)
    drivelist = []
    if returncode != 0:# some drive was mouted but wasnt recognized by lsblk
        raise Exception(f"Error running command '{command}': {err}")
    else:
        try:
            drives = json.loads(out)
            for drive in drives['blockdevices']:
                if drive['type'] == 'disk':
                    drivelist.append("/dev/" + drive['name'])
        except json.JSONDecodeError as e:
            raise Exception(f"Error parsing JSON output from command {e}")
    return drivelist

def fetch_smart_data(drive):
    command = f"smartctl -a {drive} -d auto"# ok nvme dies randomly
    out = run_command(command)
    return out
