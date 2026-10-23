## X-Map
Steps for making an "X-map" for Lockheed NFT.  An X-map is a single maplet that is exported from SPC and used for navigation on the OSIRIS-REx mission's NFT.  The GSD and pixel width is what Lockheed defines in their feature definitions.


```
ID=00000
Res=5

logP=log/$ID$Res
mkdir -p $logP


checkVar $ID $Res $logP
bigmap < nftConfig/nftBigmap-$ID-A.IN


```





```
bigmap < nftConfig/nftBigmap-$ID-A.IN
cd MAPFILES
relink.sh ${ID}A.MAP XXXXXX.MAP
cd ..

echo "c" > XTMP.INN
echo "${ID}X" >> XTMP.INN
head -3 nftConfig/nftBigmap-$ID-A.IN >> XTMP.INN
head -4 nftConfig/nftBigmap-$ID-A.IN | tail -1 | cut -c1-20 >> XTMP.INN
echo "i" >> XTMP.INN
echo "${ID}X" >> XTMP.INN
Sleng=`wc nftConfig/nftSeed-$ID-6.seed | cut -c1-12 | bc`
Tleng=`echo "$Sleng-4" | bc`
tail -$Tleng nftConfig/nftSeed-$ID-6.seed >> XTMP.INN

vi XTMP.INN

rm XTMP.*


```

```
bigmap < nftConfig/nftBigmap-$ID-A.IN
cd MAPFILES
relink.sh ${ID}A.MAP XXXXXX.MAP
cd ..

echo "c" > WTMP.INN
echo "${ID}W" >> WTMP.INN
head -3 nftConfig/nftBigmap-$ID-A.IN >> WTMP.INN
head -4 nftConfig/nftBigmap-$ID-A.IN | tail -1 | cut -c1-20 >> WTMP.INN
echo "i" >> WTMP.INN
echo "${ID}W" >> WTMP.INN
Sleng=`wc nftConfig/nftSeed-$ID-6.seed | cut -c1-12 | bc`
Tleng=`echo "$Sleng-4" | bc`
tail -$Tleng nftConfig/nftSeed-$ID-6.seed >> WTMP.INN

vi WTMP.INN

rm WTMP.*

```

## Evaluate
Run this when you are ready to evaluate.  You can also run it at the start or intermediate steps so you can see the current state.  Note, the entries on the web get added on, but the files get updated.  Thus, you can see the table stats from earlier runs, but the actual files will be updated when you run mapletWeb.sh again

If you want to avoid adding an extra line to the web-table, use "mapletWeb.sh <id> n"

```

mapletWeb.sh $ID

```
