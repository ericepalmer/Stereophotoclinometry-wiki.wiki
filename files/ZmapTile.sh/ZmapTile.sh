#!/bin/sh
#Fri Jul 29 10:29:41 MST 2016
#John R. Weirich
# Used to tile a list of Zmaps, run from the working directory.

file=$1

list=`grep -v "#" $file`

for item in $list; do
 GSD=0.00012
 SCRIPT=XXX012.seed
 bigmapName=$item

 echo $GSD > inputs
 echo $SCRIPT >> inputs
 echo $bigmapName >> inputs

 # Create a symbolic link to the Zmap used for tiling
 cd MAPFILES/
 rm -f XXXXXX.MAP
 ln -s $bigmapName.MAP XXXXXX.MAP
 cd ..

 #Setup tiling
 echo "XXXXXX" > map_coverage.in
 echo 0 >> map_coverage.in
 echo $GSD >> map_coverage.in
 map_coverage < map_coverage.in
 /opt/local/bin/convert coverage_m.pgm $bigmapName-beforeTiling.jpg
 echo "N" | make_tilefile | tee make_tilefile.out
 sed 1d make_tilefile.out > temp.out
 echo "XXXXXX" > make_scriptT.in
 echo "support/$SCRIPT" >> make_scriptT.in
 cat temp.out >> make_scriptT.in



 # Build the scripts
 make_scriptT

 # Run the scripts
 nohup sh run_script.b

 # When complete, save the results
 map_coverage < map_coverage.in
 /opt/local/bin/convert coverage_m.pgm $bigmapName-afterTiling.jpg
 find_nofitT | tee output
 mkdir steptile$bigmapName
 mv *INN *OOT output inputs *Tiling.jpg steptile$bigmapName



done


