for f in range(1,45):
    for m in range((3*f+3)//2,(5*f+1)//3+1):
        d=m-f
        for x in range(4*m if m==7 else 1):
            fire={x};saved=set()
            for t,j in enumerate([2*d+1,4*d,2*(m+2*d-1-f)+1,2*(m+d)]):
                risk={(v+i)%(4*m) for i in range(1,2*m,2) for v in fire}-fire-saved
                block={(x+j+2*i)%(4*m) for i in range(f)}
                assert len(block)==f and block<=risk
                saved|=block;fire|=risk-block
            assert not risk-block and len(fire)==5*m-6*f-1<2*m+1-f
            if m==7 and x==0:print('K14,14',len(fire))
print('All eligible cases through f=44 passed')
