# Test09 OBoptimal
- [Kris' Failed Trials](Kris'-Failed-Trials)
- [Kris' Successful trial](Kris'-Successful-trial)
## Goal
## Trial 3
Completed and in powerpoint form.

# Eval
```
echo 1 .001 .001 | residuals &
/usr/local/localBin/bigMapRef < RTAG1C-center.in
/usr/local/localBin/bigMapRef < RTAGSC-single.in
/usr/local/localBin/bigMapRef < maps/MMAPL1.in
/usr/local/localBin/bigMapRef < maps/MMAPL2.in
/usr/local/localBin/bigMapRef < maps/MMAPL3.in
/usr/local/localBin/bigMapRef < maps/MMAPL4.in
/usr/local/localBin/bigMapRef < maps/MMAPL5.in
echo MMAPL1 | /usr/local/localBin/flatMapVec
echo MMAPL2 | /usr/local/localBin/flatMapVec
echo MMAPL3 | /usr/local/localBin/flatMapVec
echo MMAPL4 | /usr/local/localBin/flatMapVec
echo MMAPL5 | /usr/local/localBin/flatMapVec

cp MMAPL*.TXT    MAPFILES/MTAG[1S]C.MAP  MAPFILES/MMAPL*.MAP      step##
cd MAPFILES

~/eval/bin/Maplet2FITS MTAG1C.MAP f;  ~/eval/bin/FITS2OBJ f mtag-1c.obj
~/eval/bin/Maplet2FITS MTAGSC.MAP f; ~/eval/bin/FITS2OBJ f mtag-sc.obj
~/eval/bin/CompareOBJ mtag-1c.obj ~/eval/bin/TTAG1L-25m2.5cm.obj
~/eval/bin/CompareOBJ mtag-sc.obj ~/eval/bin/TTAG1L-25m2.5cm.obj
~/eval/bin/CompareOBJ --compute-optimal-translation mtag-1c.obj ~/eval/bin/TTAG1L-25m2.5cm.obj
~/eval/bin/CompareOBJ --compute-optimal-translation mtag-sc.obj ~/eval/bin/TTAG1L-25m2.5cm.obj
~/eval/bin/CompareOBJ --compute-optimal-translation-and-rotation mtag-sc.obj ~/eval/bin/TTAG1L-25m2.5cm.obj
~/eval/bin/CompareOBJ --compute-optimal-translation-and-rotation mtag-1c.obj ~/eval/bin/TTAG1L-25m2.5cm.obj

~/eval/bin/Maplet2FITS MMAPL1.MAP f ; ~/eval/bin/FITS2OBJ --local f lockheed1.obj
~/eval/bin/Maplet2FITS MMAPL2.MAP f ; ~/eval/bin/FITS2OBJ --local f lockheed2.obj
~/eval/bin/Maplet2FITS MMAPL3.MAP f ; ~/eval/bin/FITS2OBJ --local f lockheed3.obj
~/eval/bin/Maplet2FITS MMAPL4.MAP f ; ~/eval/bin/FITS2OBJ --local f lockheed4.obj
~/eval/bin/Maplet2FITS MMAPL5.MAP f ; ~/eval/bin/FITS2OBJ --local f lockheed5.obj

~/eval/bin/CompareOBJ lockheed1.obj ~/eval/bin/TTAG1L-25m2.5cm.obj
~/eval/bin/CompareOBJ lockheed2.obj ~/eval/bin/TTAG1L-25m2.5cm.obj
~/eval/bin/CompareOBJ lockheed3.obj ~/eval/bin/TTAG1L-25m2.5cm.obj
~/eval/bin/CompareOBJ lockheed4.obj ~/eval/bin/TTAG1L-25m2.5cm.obj
~/eval/bin/CompareOBJ lockheed5.obj ~/eval/bin/TTAG1L-25m2.5cm.obj
```
