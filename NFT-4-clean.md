Clean as required

Add entries to the notes file as to what was done.

```

checkVar $ID $Res $logP

bigmap < nftConfig/nftBigmap-${ID}-$Res.IN
grep -Ff USED_MAPS.TXT MAPINFO.TXT > check



convert SIGMAS.pgm $logP/clean.jpg
convert SIGMAS.pgm 1.jpg

date >> notes
tail -1 SIGMAS.TXT >> notes

echo 4 | nftBlockFinish.sh nft.$ID

```


Make a sample final bigmap
```
checkVar $ID $Res $logP

bigmap < nftConfig/nftBigmap-$ID-A.IN

echo ${ID}A > tmpRun
cat nftConfig/nftBigmap-$ID-$Res.IN>> tmpRun
bigMapRef < tmpRun
cd MAPFILES
relink.sh $ID$Res.MAP XXXXXX.MAP
cd ..
 

echo XXXXXX | showmap
convert XXXXXX.pgm $logP/eval-show-$ID.jpg
score=`tail -2 SIGMAS.TXT | head -1 | cut -c 23-30`
mScore=`echo "scale=2; $score * 1000" | bc | cut -c -4`
convert SIGMAS.pgm   -fill white -gravity North -pointsize 15 -annotate +0+10 Max:${mScore}m   $logP/eval-sig-$ID.jpg

cp $logP/eval-show-$ID.jpg $logP/eval-sig-$ID.jpg ~/send/
```
