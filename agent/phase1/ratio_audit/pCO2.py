"""Milestone 93, C4: CO2 for the sodium bicarbonate block.
The soda loop (bicarbonate -> carbonate -> cobaltate) gives back exactly the 25 CO2 a bicarbonate craft uses
(12.5 from carbonate, 12.5 from cobaltate), so it has no margin and the bicarbonate plants wait for CO2 30-50%.
The limestone block's CO2 network (tank farm x 8..34, y 443..451) has CO2 to spare: its surplus goes to the drain
at (61.5,152.5). A pipe joins the two networks: from the pipe (5,443) south on x 5 (underground under the belts
y 454 and 458), east on y 460, north on x 161 (underground under the belt y 454) into the soda CO2 pipe (161,432).
usage: python pCO2.py check | place"""
import sys; sys.path.insert(0,'.')
from place_world import occupied,place
def build():
    L=[['pipe',5.5,y+0.5,0,''] for y in range(444,453)]
    L+=[['pipe-to-ground',5.5,453.5,0,''],['pipe-to-ground',5.5,459.5,8,'']]
    L+=[['pipe',x+0.5,460.5,0,''] for x in range(5,162)]
    L+=[['pipe',161.5,y+0.5,0,''] for y in range(456,460)]
    L+=[['pipe-to-ground',161.5,455.5,8,''],['pipe-to-ground',161.5,453.5,0,'']]
    L+=[['pipe',161.5,y+0.5,0,''] for y in range(433,453)]
    return L
if __name__=='__main__':
    L=build(); print(len(L),'entities')
    if sys.argv[1]=='check': print('occupied:',occupied(L) or 'none')
    else: print(place(L))
