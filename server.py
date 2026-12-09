from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlparse,parse_qs
from pathlib import Path
import json,math,threading,os,swisseph as swe
from dasha_ephemeris_engine import positions_jd
lock=threading.Lock()
def calculate(q):
    if any(len(q.get(k,[]))!=1 for k in ('ms','lat','lon')): raise ValueError('Exactly one ms, lat and lon required')
    ms,lat,lon=[float(q[k][0]) for k in ('ms','lat','lon')]
    if not all(map(math.isfinite,(ms,lat,lon))) or not -89.9<=lat<=89.9 or not -180<=lon<=180: raise ValueError('Invalid input')
    jd=ms/86400000+2440587.5
    with lock:
        r=positions_jd(jd)
        r['ascendant']=swe.houses_ex(jd,lat,lon,b'W',swe.FLG_SIDEREAL)[1][0]%360
    return r
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u=urlparse(self.path); status=200
        try:
            if u.path=='/healthz': b=b'{"status":"ok"}'; typ='application/json'
            elif u.path=='/api/utc': b=json.dumps(calculate(parse_qs(u.query))).encode(); typ='application/json'
            else:
                n={'/':'index.html','/index.html':'index.html','/icon-192.png':'icon-192.png','/icon-512.png':'icon-512.png','/manifest.webmanifest':'manifest.webmanifest'}[u.path];b=Path(__file__).with_name(n).read_bytes();typ='text/html; charset=utf-8' if n.endswith('html') else ('application/manifest+json' if n.endswith('webmanifest') else 'image/png')
        except KeyError: status=404;b=b'{"error":"Not found"}';typ='application/json'
        except Exception as e: status=400;b=json.dumps({'error':str(e)}).encode();typ='application/json'
        self.send_response(status);self.send_header('Content-Type',typ);self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(b)
if __name__=='__main__': ThreadingHTTPServer((os.environ.get('HOST','127.0.0.1'),int(os.environ.get('PORT','8765'))),Handler).serve_forever()
