"""Standalone Lahiri engine prototype. Astronomical year numbering: 0 = 1 BCE."""
import swisseph as swe
import math, json, sys
swe.set_sid_mode(swe.SIDM_LAHIRI)
BODIES=[swe.SUN,swe.MERCURY,swe.VENUS,swe.MARS,swe.JUPITER,swe.SATURN,swe.TRUE_NODE,swe.MEAN_NODE,swe.MOON]
FLAGS=swe.FLG_MOSEPH|swe.FLG_SIDEREAL

def positions(year,month,day,hour=0):
    if not -2999<=year<=3000 or not 0<=hour<24: raise ValueError('Date outside supported range')
    jd=swe.julday(year,month,day,hour,swe.GREG_CAL)
    if swe.revjul(jd,swe.GREG_CAL)[:3]!=(year,month,day): raise ValueError('Invalid calendar date')
    return positions_jd(jd)

def positions_jd(jd):
    if not math.isfinite(jd) or not swe.julday(-2999,1,1,0,swe.GREG_CAL)<=jd<swe.julday(3001,1,1,0,swe.GREG_CAL):
        raise ValueError('UTC date outside supported range')
    vals=[swe.calc_ut(jd,p,FLAGS)[0][0]%360 for p in BODIES]
    return {'jd':jd,'longitude':vals,'true_ketu':(vals[6]+180)%360,'mean_ketu':(vals[7]+180)%360,'classification':[{'sign':int(x/30)+1,'nakshatra':int(x*27/360)+1,'pada':int(x*108/360)%4+1} for x in vals]}

def test():
    count=0
    for y in [-2999,-2000,-1000,0,1,1000,1800,1900,2026,2100,2500,3000]:
        for m in range(1,13):
            for d in [1,15,28]:
                r=positions(y,m,d,12)
                assert all(math.isfinite(x) and 0<=x<360 for x in r['longitude'])
                assert all(1<=x['sign']<=12 and 1<=x['nakshatra']<=27 and 1<=x['pada']<=4 for x in r['classification'])
                count+=9
    for args in [(1900,2,29),(2026,4,31),(3001,1,1)]:
        try: positions(*args)
        except ValueError: pass
        else: raise AssertionError(args)
    positions(2000,2,29)
    return {'version':swe.version,'sample_dates':count//9,'planet_calculations':count,'invalid_date_tests':3,'leap_date_test':True,'scope':'sampled computation and internal range checks; not independent accuracy validation'}
if __name__=='__main__':
    print(json.dumps(test() if len(sys.argv)==1 else positions(*map(int,sys.argv[1:])),indent=2))
