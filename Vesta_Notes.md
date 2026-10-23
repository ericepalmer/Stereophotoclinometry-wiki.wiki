From Gaskell's AAA.TXT, posted in ~/Dropbox/Dawn-shape/Vesta in Nov 2011.

```

rm -f LMRKLIST1.TXT

cd ../../Volumes/Jacques/Planets/Real/Vesta
~/Planets/Real/Imager/map_coverage_p.e
~/Planets/Real/LITHOSPHERE/LITHOS
~/Planets/Real/Imager/coverage_p.e
~/Planets/Real/Utilities/SET_LIMBS.e

~/Planets/Real/Utilities/MAKE_TILES.e
.0625   500   1.234
ed MAKE_TILES.b

~/Planets/Real/Utilities/MAKE_TILESP.e
.0625   500   1.234

ed SHOW_TILES.TXT

sftp rgaskell@dscws.igpp.ucla.edu
Bob123

FC21A0006301
ZS0618  FE  (FL)
ZS0450  FM  (FB)



..................................
poles
..................................

~/Planets/Real/LITHOSPHERE/POLE.e

   308.03    41.51     292.0    1617.332776

   308.85178    41.84786   292.00000  1617.33277600
     0.00322     0.00543     0.00057

   308.56862    41.76723   292.00000  1617.33277600
     0.00176     0.00284     0.00057

   308.77546    41.97534   292.00000  1617.33277600
     0.00085     0.00159     0.00057

   308.89501    42.09545   292.00000  1617.33277600
     0.00080     0.00153     0.00057

   309.01404    42.17906   292.00000  1617.33277600
     0.00053     0.00103     0.00057

   309.02419    42.22045   292.00000  1617.33277600
     0.00056     0.00109     0.00057

RA = 309.02283, DEC = 42.23399  Nick 11/08/17  used

   309.02268    42.23592    76.06000  1617.33277600


..................................
Shape
..................................

Volume =      0.74920D+08
Area =        0.89578D+06
Offset =      0.92848D+00    0.22029D+00    0.18214D+01

              2.57061    -0.00476    -0.00239
I/M =        -0.00476     2.65293    -0.00389   x 10 ^  4
             -0.00239    -0.00389     3.16736

dPM =         3.31097



..................................

cd ../DAWN/NEW_IMAGES_2011_ddd
ls -1 > ../../Vesta/newpix.txt
cd ../../Vesta
../DAWN/UTILITIES/PROCESS_IMG.e

../DAWN/UTILITIES/make_sumfiles.e
y
1

~/Planets/Real/Utilities/MAKE_PICTLISTX.e

ed PICTLIST.TXT
ed make_script.in
Copy new images (bottom of PICTLIST.TXT) to make_script.in

REGISTER script:

~/Planets/Real/LITHOSPHERE/REGISTER.e


[picnm]
s
2
3
y
1
1
3
y
0
y
n
n

[picnm]
m
0
.25
a
3
y
1
0.1
3
y
0
y
n
n


./rem_script.b
rm -f ./TESTFILES/*
~/Planets/Real/Utilities/make_scriptR.e
./run_script.b &

ed NVIZLIST.TXT
cp make_script.in NVIZEX.TXT
~/Planets/Real/Utilities/NVIZEX.e
add output to NVIZLIST.TXT

.....

./rem_script.b
rm -f ./TESTFILES/*
~/Planets/Real/Utilities/make_scriptA.e
./run_script.b &
~/Planets/Real/Utilities/find_nofit.e
ls -ltr *.OOT

...

 or

...

./rem_script.b
rm -f ./TESTFILES/*
rm -f ./TESTFILES1/*
~/Planets/Real/Utilities/make_scriptAP.e

~/Planets/Real/Utilities/find_nofit.e

.....

cp make_script.in LIMBEX.TXT
~/Planets/Real/Utilities/LIMBEX.e > fred.txt
cp fred.txt LIMBLIST2.TXT

cp make_script.in LIMBLIST1.TXT
~/Planets/Real/Utilities/list.e


mv LIMBLIST.TXT LIMBLISTX.TXT
cp LIMBLIST2.TXT LIMBLIST.TXT
./New_Limbs.b &

~/Planets/Real/Utilities/lister.e
~/Planets/Real/Utilities/duplicates.e

~/Planets/Real/Utilities/make_limblist.e
```
