# Test F3F Procedures Block-6B - TILE - BIGMAP
```





export testID=F3F-Photo
export subTestID=F3F1
export bigmapInFileNm=TILE05
export tilingSeedFileNm=XXX005
export gSD=0.00005
export dirID=test${subTestID}
export blockID=Block-6B-Tile-Bigmap-${subTestID}-${bigmapInFileNm}

cd /SPC_Test/$testID/$dirID/
script

echo $testID
echo $subTestID
echo $bigmapInFileNm
echo $tilingSeedFileNm
echo $gSD
echo $dirID
echo $blockID

date
pwd
ls -l

echo "Bigmap .in file: support/${bigmapInFileNm}.in"
cat support/${bigmapInFileNm}.in
bigmap -v
bigmap < support/${bigmapInFileNm}.in | tee log-${bigmapInFileNm}

echo ${bigmapInFileNm} | showmap


/opt/local/bin/display ${bigmapInFileNm}.pgm

/opt/local/bin/convert ${bigmapInFileNm}.pgm ~/send/${bigmapInFileNm}.jpg

/opt/local/bin/convert ${bigmapInFileNm}.pgm ${bigmapInFileNm}-beforeTiling.jpg

cp MAPFILES/${bigmapInFileNm}.MAP MAPFILES/XXXXXX.MAP
ls -l /usr/local/bin/map_coverage
echo "XXXXXX" > map_coverage.in
echo 0 >> map_coverage.in
echo $gSD >> map_coverage.in
map_coverage < map_coverage.in


/opt/local/bin/display coverage_m.pgm

/opt/local/bin/convert coverage_m.pgm ~/send/coverage_m.jpg

/opt/local/bin/convert coverage_m.pgm coverage_m-${bigmapInFileNm}-beforeTiling.jpg

echo "N" | make_tilefile | tee make_tilefile.out
sed 1d make_tilefile.out > temp.out
echo "XXXXXX" > make_scriptT.in
echo "scripts/${tilingSeedFileNm}.seed" >> make_scriptT.in
cat temp.out >> make_scriptT.in 
cat make_scriptT.in
cat scripts/${tilingSeedFileNm}.seed
make_scriptT
ls -l

ls run_script* > listRUN
while read line; do
echo $line
sed 's/\/usr\/local\/bin/\./g' $line > TEMP
mv TEMP $line
done < listRUN
head run_script.b

cat INIT_LITHOS.TXT
./LITHOS -v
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


/opt/local/bin/display coverage_m.pgm

cp coverage_m.pgm ~/send/

/opt/local/bin/convert coverage_m.pgm coverage_m-${bigmapInFileNm}-afterTiling.jpg


mkdir -p /SPC_Test/$testID/$dirID/log/log-${blockID}
mv coverage_m-${bigmapInFileNm}-beforeTiling.jpg /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv coverage_m-${bigmapInFileNm}-afterTiling.jpg /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv *.INN *.OOT run* /SPC_Test/$testID/$dirID/log/log-${blockID}/
mv log-fitT-${bigmapInFileNm} eval* /SPC_Test/$testID/$dirID/log/log-${blockID}/

sh rem_script.b
rm TESTFILES/*
rm TESTFILES1/*

bigmap < support/EVAL20.in
cp MAPFILES/EVAL20.MAP /SPC_Test/$testID/$dirID/log/log-${blockID}/EVAL20_${subTestID}_${bigmapInFileNm}.MAP
if [ ! -f MAPFILES/TVAL20.MAP ]; then
  ln -s /SPC_Test/truth/TVAL20.MAP MAPFILES/TVAL20.MAP
fi
bigMapRef < support/MREF20.in
cp MAPFILES/MREF20.MAP /SPC_Test/$testID/$dirID/log/log-${blockID}/MREF20_${subTestID}_${bigmapInFileNm}.MAP

date
exit

if [ ! -d /SPC_Test/$testID/log ]; then
  mkdir /SPC_Test/$testID/log
fi

mv typescript /SPC_Test/$testID/log/log-typescript-${blockID}

cat typescript >> /SPC_Test/$testID/log/log-typescript-${blockID}

```
