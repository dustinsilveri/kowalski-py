def main_function():
    
    addr = "11." + "22." + "33." + "55"

    u1 = "http://" + addr + ":12344" + "/index.html"

    import subprocess
    res = subprocess.run(['curl', u1], capture_output=True, text=True)
    print(res.stdout)


#main_function()

import status_report3

main_function()