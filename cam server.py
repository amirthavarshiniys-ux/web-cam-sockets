import socket
import cv2
import pickle
import struct
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.bind(("127.0.0.1",6005))
s.listen(1)
con,adr=s.accept()
print("Connected:",adr)
c=cv2.VideoCapture(0)
while True:
    ret,frame=c.read()
    if not ret:
        break
    data=pickle.dumps(frame)
    message=struct.pack("Q",len(data))+data
    try:
        con.sendall(message)
    except:
        print("client disconnected")
        break
c.release()
con.close()
