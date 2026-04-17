import socket
import cv2
import pickle
import struct
cl = socket.socket()
cl.connect(("127.0.0.1", 6005))
data = b""
size = struct.calcsize("Q")
while True:
    while len(data) < size:
        packet = cl.recv(4096)
        if not packet:
            break
        data += packet
    packed_msg_size = data[:size]
    data = data[size:]
    msg_size = struct.unpack("Q", packed_msg_size)[0]
    while len(data) < msg_size:
        data += cl.recv(4096)
    frame_data = data[:msg_size]
    data = data[msg_size:]
    frame = pickle.loads(frame_data)
    cv2.imshow("Webcam Stream", frame)
    if cv2.waitKey(1) == ord("q"):
        break
cl.close()
cv2.destroyAllWindows()
