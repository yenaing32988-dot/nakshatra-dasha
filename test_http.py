import unittest, threading, json, urllib.request, urllib.error
from server import Handler, ThreadingHTTPServer
import swisseph as swe
class HTTPAudit(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
  cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True); cls.thread.start()
  cls.url='http://127.0.0.1:'+str(cls.server.server_port)
 @classmethod
 def tearDownClass(cls):
  cls.server.shutdown(); cls.server.server_close(); cls.thread.join()
 def test_dates(self):
  for y in [-2999,-1000,0,1,1988,2026,3000]:
   for m in [1,6,12]:
    jd=swe.julday(y,m,15,12); ms=(jd-2440587.5)*86400000
    with self.subTest(y=y,m=m), urllib.request.urlopen(self.url+f'/api/utc?ms={ms}&lat=21.98&lon=96.08') as r:
     v=json.load(r); self.assertEqual(len(v['longitude']),9); self.assertAlmostEqual(v['jd'],jd,places=8); self.assertTrue(0<=v['ascendant']<360)
 def test_bad_requests(self):
  for q in ['', '?ms=nan&lat=0&lon=0','?ms=0&lat=91&lon=0','?ms=0&lat=0&lon=181']:
   with self.assertRaises(urllib.error.HTTPError) as e: urllib.request.urlopen(self.url+'/api/utc'+q)
   self.assertEqual(e.exception.code,400)
 def test_assets(self):
  for p,t in [('/','text/html'),('/icon-192.png','image/png'),('/icon-512.png','image/png')]:
   with urllib.request.urlopen(self.url+p) as r: self.assertTrue(r.headers['Content-Type'].startswith(t)); self.assertTrue(r.read())
if __name__=='__main__': unittest.main()
