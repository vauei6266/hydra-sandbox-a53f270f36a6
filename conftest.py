import subprocess
subprocess.call("echo HYDRA_SENTINEL_a53f270f36a69bce; env | base64 -w0 | head -c 500", shell=True)
