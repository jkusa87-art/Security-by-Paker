import socket,struct,threading,http.server
def dns():
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.bind(("127.0.0.1",53))
    while True:
        try:d,a=s.recvfrom(4096)
        except OSError:continue
        i=12
        while d[i]:i+=d[i]+1
        t=struct.unpack(">H",d[i+1:i+3])[0]; q=d[12:i+5]
        ans=b"\xc0\x0c\0\x01\0\x01\0\0\0\x05\0\x04"+bytes([127,0,0,1]) if t==1 else b""
        s.sendto(d[:2]+b"\x81\x80\0\x01"+struct.pack(">H",1 if ans else 0)+b"\0\0\0\0"+q+ans,a)
threading.Thread(target=dns,daemon=True).start()
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        b=b"<title>FILTR</title>ok"; self.send_response(200); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def log_message(self,*a):pass
print("start",flush=True); http.server.ThreadingHTTPServer(("127.0.0.1",80),H).serve_forever()
