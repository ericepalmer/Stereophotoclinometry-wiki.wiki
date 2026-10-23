### 1 User input
```
export gsd=XX #Enter ground sample distance in cm (ex. 20 for 20cm, 05 for 5cm)
```
### 2 Tile
```
cd test
rm LMRKLIST1.TXT
cat support/TILE${gsd}.in
ls -l /usr/local/bin/bigmap
/usr/local/bin/bigmap < support/TILE${gsd}.in | tee log-TILE${gsd}
echo "TILE${gsd}" | showmap
convert TILE${gsd}.pgm TILE${gsd}.jpg
cp TILE${gsd}.jpg ~/send/

rm MAPFILES/XXXXXX.MAP
ln -s TILE${gsd}.MAP MAPFILES/XXXXXX.MAP

rm make_scriptT.in
ln -s lsupport/tile${gsd}_make_scriptT.in make_scriptT.in
cat make_scriptT.in
cat scripts/F3H-XXX0${gsd}.seed
make_scriptT
ls -l

cat INIT_LITHOS.TXT
lithos -v
nohup sh run_script.b &

exit 

script

cd test
date
pwd
ls -l


find_nofitT


map_coverage
XXXXXX
0 .000XX # NEED TO REPLACE THE XX WITH THE GSD!
convert coverage_m.pgm coverage_m-TILE${gsd}-afterTiling.jpg
cp coverage_m-TILE${gsd}-afterTiling.jpg ~/send/

/usr/local/bin/bigmap < lsupport/TAG50.in | tee log-TAG50$_{gsd}cm
echo "TAG150" | SHOWMAP
convert TAG150.pgm TAG150_${gsd}cm.jpg
cp TAG150_${gsd}cm.jpg ~/send/
convert SIGMAS.pgm TAG150SIGMAS_${gsd}.jpg
cp TAG150SIGMAS_${gsd}.jpg ~/send/


mkdir log/TILE${gsd}

find_nofitT | tee log/TILE${gsd}/log-fit
sh support/tileEval.sh |  tee log/TILE${gsd}/tileEval-fit
cat evalImg.txt
cat evalLow.txt
cat evalRedo.txt
cat evalOut.txt
cp *INN *OOT run_script*.b evalImg.txt evalLow.txt evalRedo.txt evalOut.txt log/TILE${gsd}

sh rem_script.b
rm TESTFILES/*
rm TESTFILES1/*

```
