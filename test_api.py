import unittest, math
import swisseph as swe
from server import calculate
class Audit(unittest.TestCase):
 def test_samples(self):
  for y in [-2999,-2000,-1000,0,1,1000,1800,1900,1988,2026,2100,2500,3000]:
   for m in [1,4,7,10,12]:
    for lat,lon in [(0,0),(21.98,96.08),(-33.86,151.2)]:
     with self.subTest(y=y,m=m,lat=lat):
      jd=swe.julday(y,m,15,12); r=calculate({'ms':[str((jd-2440587.5)*86400000)],'lat':[str(lat)],'lon':[str(lon)]})
      self.assertEqual(len(r['longitude']),9)
      self.assertTrue(all(math.isfinite(x) and 0<=x<360 for x in r['longitude']+[r['ascendant']]))
      for i,k in [(6,'true_ketu'),(7,'mean_ketu')]: self.assertAlmostEqual((r[k]-r['longitude'][i])%360,180)
 def test_invalid(self):
  for q in [{},{'ms':['nan'],'lat':['0'],'lon':['0']},{'ms':['0'],'lat':['90'],'lon':['0']},{'ms':['0','1'],'lat':['0'],'lon':['0']},{'ms':['0'],'lat':['0'],'lon':['181']}]:
   with self.assertRaises(ValueError): calculate(q)
if __name__=='__main__': unittest.main()
