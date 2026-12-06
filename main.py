#!/usr/bin/env python3
import argparse,math
p=argparse.ArgumentParser(description="Floor tile estimator");p.add_argument("--room",nargs=2,type=float,required=True);p.add_argument("--tile-cm",nargs=2,type=float,required=True);p.add_argument("--waste",type=float,default=10);a=p.parse_args()
rw,rl=a.room;tw,tl=a.tile_cm
if min(rw,rl,tw,tl)<=0 or a.waste<0:p.error("Dimensions must be positive and waste non-negative")
area=rw*rl;unit=tw*tl/10000;n=math.ceil(area/unit*(1+a.waste/100))
print(f"Room: {area:.2f} m²\\nTile: {unit:.4f} m²\\nRequired tiles: {n}\\nPurchased coverage: {n*unit:.2f} m²")
