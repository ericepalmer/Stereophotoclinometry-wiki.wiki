# Block-6B - TILE - BIGMAP
```





export testID=F3G-Nav
export subTestID=NONE
export bigmapInFileNm=TILE20
export tilingSeedFileNm=XXX020
export gSD=0.0002
export dirID=orig
export blockID=Block-6B-Tile-Bigmap-${subTestID}-${bigmapInFileNm}

cd /SPC_Test/$testID/$dirID/
script

echo $testID
echo $subTestID
echo $dirID
echo $blockID

date
pwd
ls -l

echo "Bigmap .in file: support/${bigmapInFileNm}.in"
cat support/${bigmapInFileNm}.in
ls -l /usr/local/bin/bigmap
bigmap < support/${bigmapInFileNm}.in | tee log-${bigmapInFileNm}

echo ${bigmapInFileNm} | showmap


Display ${bigmapInFileNm}.pgm

convert ${bigmapInFileNm}.pgm ~/send/${bigmapInFileNm}.jpg

convert ${bigmapInFileNm}.pgm ${bigmapInFileNm}-beforeTiling.jpg

cp MAPFILES/${bigmapInFileNm}.MAP MAPFILES/XXXXXX.MAP
ls -l /usr/local/bin/map_coverage
echo "XXXXXX" > map_coverage.in
echo 0 >> map_coverage.in
echo $gSD >> map_coverage.in
map_coverage < map_coverage.in


Display coverage_m.pgm

convert coverage_m.pgm ~/send/coverage_m.jpg

convert coverage_m.pgm coverage_m-${bigmapInFileNm}-beforeTiling.jpg

echo "N" | make_tilefile | tee make_tilefile.out
sed 1d make_tilefile.out > temp.out
echo "XXXXXX" > make_scriptT.in
echo "scripts/${tilingSeedFileNm}.seed" >> make_scriptT.in
cat temp.out >> make_scriptT.in 
cat make_scriptT.in
cat scripts/${tilingSeedFileNm}.seed
make_scriptT
ls -l

cat INIT_LITHOS.TXT
lithos -v
nohup sh run_script.b &

ls -l *.INN *.OOT
find_nofitT
sh support/logEvalP.sh

find_nofitT | tee log-fitT-${bigmapInFileNm}
sh support/tileEval.sh
cat evalImg.txt 
cat evalLow.txt
cat evalOut.txt
cat evalRedo.txt


map_coverage < map_coverage.in


display coverage_m.pgm

cp coverage_m-${bigmapInFileNm}-afterTiling.jpg ~/send/

convert coverage_m.pgm coverage_m-${bigmapInFileNm}-afterTiling.jpg


mkdir -p /SPC_Test/$testID/$dirID/log/log-${blockID}
mv coverage_m-${bigmapInFileNm}-beforeTiling.jpg ${bigmapInFileNm}-beforeTiling.jpg /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv coverage_m-${bigmapInFileNm}-afterTiling.jpg /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv *.INN *.OOT run* /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv log-fitT-${bigmapInFileNm} eval* /SPC_Test/$testID/$dirID/log/log-${blockID}/

sh rem_script.b
rm TESTFILES/*
rm TESTFILES1/*

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
