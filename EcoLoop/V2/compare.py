"""Projected clearance only, mm. Run with Python 3.8+."""
from math import hypot
# Fan grille approx 408 mm. Use a conservative 450 mm disk for the rotor.
cx,cz,r=-172.5,247.5+32.3961,225
def clearance(x,z):
    # Closest point of fin pack with 21 mm return allowance on either side
    dx=max(x-21-cx,cx-x-321,0)
    dz=max(z-cz,cz-z-180,0)
    return hypot(dx,dz)-r
if __name__=='__main__':
    print('Position,projected coil clearance mm,front plane offset mm')
    print('HR00,absent,absent')
    for name,x,y,z in [('HR01',100,-465,205),('HR02',-320,-465,600),('HR03',100,-765,205)]:
        gap=clearance(x,z)
        print(f'{name},{gap:.1f},{-y-60-350}')
        assert gap>0
