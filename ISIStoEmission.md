# ISIS to Emission
- NOTE: We generate the emission data first since this shell script first initializes the LROC NAC EDR, which will be used by incidence and I/F.  The shell script here generates phoE.IMG.
```

file=$1
out=$2

if [ '$file' == '' ]
then
        echo "Usage $0 <calibratedIMG> <last5L>"
fi

if [ '$out' == '' ]
then
        echo "Usage $0 <calibratedIMG> <last5L>"
fi

echo "File: $file"
echo "Outfile: $out"

if [ 'two' == 'two' ]
then
        lronac2isis FROM=$file.IMG TO=$file.cub
        spiceinit FROM=$file.cub shape=ellipsoid
        caminfo FROM=$file.cub TO=info.txt

        phocube FROM=$file.cub TO=phoE-$out.cub I=false PHASE=false LAT=false LON=false
        isis2pds FROM=phoE-$out.cub to=phoE-$out.img BITTYPE=u16bit STRETCH=linear MINPER=0 MAXPER=100
fi

calFile=`echo $file | tr E C`
echo "calFile: $calFile"



```

- Generating the IMG takes awhile, so we have a wrapper to run all the images at once. NOTE: This wrapper requires directory setup. Each image is placed in its own folder; the folder name is the last 5 digits of the NAC, plus the L or R for left/right. The wrapper should be placed in the directory containing all the image folders.
```

file=$1
list=`cat $file`


for i in $list
do

  strLength=`echo $i | wc | cut -c23-24`
  if [ "$strLength" != "13" ]
  then
    if [ "$strLength" != "14" ]
    then
      echo "string length not supported"
      exit
    fi
  fi

  if [ "$strLength" == "13" ]
  then
    lastFive=`echo $i | cut -c6-11`
    echo $lastFive
  fi
  if [ "$strLength" == "14" ]
  then
    lastFive=`echo $i | cut -c7-12`
    echo $lastFive
  fi


  cd img-$lastFive
  ../ISISe.sh $i $lastFive
  cd ..

done
```

- With the emission IMG in hand, now attach the original image header. The source code is found here. [mergeEmission.c](files/ISIStoEmission/mergeEmission.c)
- Below is a wrapper to run the "merge" software.
```

file=$1
list=`cat $file`

cd /Users/JW/LDAP16/IMG_RG2

for i in $list
do

  strLength=`echo $i | wc | cut -c23-24`
  if [ "$strLength" != "13" ]
  then
    if [ "$strLength" != "14" ]
    then
      echo "string length not supported"
      exit
    fi
  fi

  if [ "$strLength" == "13" ]
  then
    lastFive=`echo $i | cut -c6-11`
    echo $lastFive
  fi
  if [ "$strLength" == "14" ]
  then
    lastFive=`echo $i | cut -c7-12`
    echo $lastFive
  fi


echo "$i.IMG" > emmTmp
echo "/Users/JW/LDAP16/CubesReinerGamma2/img-$lastFive/phoE-$lastFive.img" >> emmTmp
~/Dropbox/Ingenii/src/t.mergeEmission < emmTmp

\mv -f ME* /Users/JW/LDAP16/CubesReinerGamma2/working/NEW_IMAGES/

done

rm emmTmp
```
