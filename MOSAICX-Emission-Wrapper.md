Here is the MOSAICX Emission Wrapper.

- Note that image info is read from meta files.

```


bigmap=$1
Img=$2
list=`cat $Img`

echo "$bigmap"

for i in $list
do

 RtStr=`echo "$i" | cut -c3-11`
 SUMFILE="NE$RtStr"
 echo $SUMFILE
 lastFive=`echo $SUMFILE | cut -c6-`
 echo $lastFive


  echo $SUMFILE > MOSAICX.TXT
  echo "END" >> MOSAICX.TXT

  echo $bigmap > tinJRW
  grep scale NEW_IMAGES/$i\.IMG-meta | cut -c11- >> tinJRW
  grep " Offset:" NEW_IMAGES/$i\.IMG-meta | cut -c12- >> tinJRW
  ../bin/e.rawMOSAICXjrw < tinJRW

  mv -f raw.txt rawE-$bigmap.txt
  ascii2isis from=rawE-$bigmap.txt to=rawE-$bigmap.cub samples=1415 lines=1415
  mv -f rawE* ../img-$lastFive/

done
```
