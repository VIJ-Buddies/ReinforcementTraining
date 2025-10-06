import cv2
import socket
import struct
import pickle

# Server settings
HOST = "0.0.0.0"
PORT = 9999

# Setup server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print("🚀 Server started, waiting for connection...")

conn, addr = server_socket.accept()
print(f"✅ Connected by {addr}")

data = b""
payload_size = struct.calcsize(">L")

while True:
    # Receive message size
    while len(data) < payload_size:
        packet = conn.recv(4096)
        if not packet:
            break
        data += packet

    if not data:
        break

    packed_size = data[:payload_size]
    data = data[payload_size:]
    msg_size = struct.unpack(">L", packed_size)[0]

    # Receive full frame
    while len(data) < msg_size:
        data += conn.recv(4096)

    frame_data = data[:msg_size]
    data = data[msg_size:]

    # 🔹 Decode JPEG frame back into OpenCV image
    encoded_frame = pickle.loads(frame_data)
    frame = cv2.imdecode(encoded_frame, cv2.IMREAD_COLOR)

    # Show frame
    cv2.imshow("Stream from Pi", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

conn.close()
cv2.destroyAllWindows()
