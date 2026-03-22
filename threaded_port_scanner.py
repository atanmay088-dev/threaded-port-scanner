import socket
import time
import threading

threading_lock = threading.Lock()

def test (port , target):
    s = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((target , port))
    if result==0:
        with threading_lock:
            print("connection estabalished with port number :", port)
            try :
                banner = s.recv(1024).decode()
                print(" |service banner at port ",port," :",banner.strip())
            except:
                print("unknown service banner")
    s.close()
        

target_domain_or_ip = input("enter domain name or ip address :")
try :
    target_ip = socket.gethostbyname(target_domain_or_ip)
    thread_list = []
    starttime = time.time()
    port_init = int(input("enter start port to scan :"))
    port_final = int(input("enter final port to scan :"))
    while port_init<=port_final:
        t1 = threading.Thread(target=test , args=(port_init , target_ip))
        t1.start()
        thread_list.append(t1)
        port_init+=1
    for t in thread_list:
        t.join()
    print(round(time.time()-starttime,2),"seconds is time consumed")
except socket.gaierror:
    print("Error : invalid ip address")