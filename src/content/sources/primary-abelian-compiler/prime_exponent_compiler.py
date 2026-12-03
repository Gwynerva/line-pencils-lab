"""Independent exact support closure for the prime-exponent compiler."""
from itertools import product
from collections import Counter
from pathlib import Path
import json,time

def spectrum(p,d):
    signs=[(1,)+s for s in product((-1,1),repeat=d-1)]
    masks=set()
    for a in product(range(p),repeat=d):
        mask=0
        for i,s in enumerate(signs):
            if sum(x*y for x,y in zip(a,s))**2%p==1:mask|=1<<i
        masks.add(mask)
    full=(1<<len(signs))-1
    closure={full}
    # This practical small-d audit is NOT the theoretical quasipolynomial algorithm.
    # It enumerates masks directly, making the comparison independent of span bases.
    for mask in sorted(masks,key=int.bit_count):
        closure.update(x&mask for x in tuple(closure))
    counts=sorted({x.bit_count() for x in closure})
    maxC=1<<(d-1)
    if d>=3:
        assert counts[-2:]==[3*(1<<(d-3)),maxC],(p,d,counts)
    return {'p':p,'d':d,'n':p**d,'raw_characters':p**d,'distinct_masks':len(masks),
            'closed_supports':len(closure),'C_values':counts,'profile_count':len(counts)}

if __name__=='__main__':
    start=time.perf_counter();results=[]
    for p,d in [(7,d) for d in range(1,6)]+[(11,3),(11,4),(13,3),(13,4)]:
        t=time.perf_counter();r=spectrum(p,d);r['seconds']=time.perf_counter()-t
        print(json.dumps(r),flush=True);results.append(r)
    out={'status':'exact finite-field and closure audit PASS','results':results,'seconds':time.perf_counter()-start}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2),encoding='utf8')
