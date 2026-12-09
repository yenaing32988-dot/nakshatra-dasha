import unittest
import swisseph as swe
from server import calculate
class Boundaries(unittest.TestCase):
 def call(self,jd):
  return calculate({'ms':[str((jd-2440587.5)*86400000)],'lat':['21.9588'],'lon':['96.0891']})
 def test_edges(self):
  lo=swe.julday(-2999,1,1,0); hi=swe.julday(3001,1,1,0)
  for jd in [lo,lo+1/86400,hi-1/86400]:
   r=self.call(jd); self.assertAlmostEqual(r['jd'],jd,places=8)
  for jd in [lo-1/86400,hi,hi+1/86400]:
   with self.assertRaises(ValueError): self.call(jd)
 def test_direct_moon(self):
  for y in [-2999,0,1,1988,2026,3000]:
   for h in [0,0.0003,12.34567,23.9997]:
    jd=swe.julday(y,6,15,h); r=self.call(jd)
    expected=swe.calc_ut(r['jd'],swe.MOON,swe.FLG_MOSEPH|swe.FLG_SIDEREAL)[0][0]%360
    self.assertAlmostEqual(r['longitude'][8],expected,places=10)
