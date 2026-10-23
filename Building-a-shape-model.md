For the shape model, we start with a basic model and reduce the Q level (how many vectors).  We "dumb" it down so we have a more blank slate to add the topography.

If you are starting with a Q=512, then you typically will reduce it by a factor of 16.  If you have a Q lower than that, than adjust respectively.  

shape2map allows you to run the [view_maps](view_maps), which displays the shape model


## Bob's Script
Taken from densify.txt

```
....................................
do this
....................................

cd SHAPEFILES
chmod +w SHAPE.TXT
cd ..

~/Planets/Real/Shaper/dumber.e  
SHAPEFILES/SHAPE.TXT
SHAPEFILES/SHAPED.TXT
16
y
ed SCRIPTS/view_shape.txt

....................................
optional equalize ICQ cells (can be iterated)
....................................

EQUALIZE
SHAPEFILES/SHAPED.TXT
SHAPEFILES/SHAPEE.TXT
shape2maps
SHAPEFILES/SHAPEE.TXT
cp SHAPEFILES/SHAPEE.TXT SHAPEFILES/SHAPED.TXT

....................................
then do this
....................................

densify
SHAPEFILES/SHAPED.TXT
2, 30, 1.8675743
SHAPEFILES/SHAPEX.TXT
1
.005
.025
1
1
1
1
1
1
1
1
1
1
1
1
1
1
0
shape2maps
SHAPEFILES/SHAPEX.TXT
shape_info
SHAPEFILES/SHAPEX.TXT
cp SHAPEFILES/SHAPEX.TXT SHAPEFILES/SHAPE0.TXT

densify
SHAPEFILES/SHAPE0.TXT
2, 10, 1.6938756
SHAPEFILES/SHAPEX.TXT
1
.005
.025
1
1
1
1
1
1
1
1
1
1
1
1
1
1
0
shape2maps
SHAPEFILES/SHAPEX.TXT
shape_info
SHAPEFILES/SHAPEX.TXT
cp SHAPEFILES/SHAPEX.TXT SHAPEFILES/SHAPE1.TXT

densify
SHAPEFILES/SHAPE1.TXT
2, 10, 1.5691027
SHAPEFILES/SHAPEX.TXT
1
.005
.025
1
1
1
1
1
1
1
1
1
1
1
1
1
1
0
shape2maps
SHAPEFILES/SHAPEX.TXT
shape_info
SHAPEFILES/SHAPEX.TXT
cp SHAPEFILES/SHAPEX.TXT SHAPEFILES/SHAPE2.TXT

....................................
do this for
SHAPE AND SIGMA
....................................

densify
SHAPEFILES/SHAPE2.TXT
2, 10, 1.7041457
SHAPEFILES/SHAPEX.TXT
1
.005
.025
1
1
1
1
1
1
1
1
1
1
1
1
1
1
0
shape2maps
SHAPEFILES/SHAPEX.TXT
shape_info
SHAPEFILES/SHAPEX.TXT
cp SHAPEFILES/SHAPEX.TXT SHAPEFILES/SHAPE.TXT
cp SHAPEFILES/SHAPEX.TXT SHAPEFILES/SHAPE3.TXT

....................................
do this for
SHAPE AND ALBEDO
....................................

densifya
SHAPEFILES/SHAPE2.TXT
2, 10, 1.7041457
SHAPEFILES/SHAPEA.TXT
1
.005
.025
1
1
1
1
1
1
1
1
1
1
1
1
1
1
0
shape2mapsA
SHAPEFILES/SHAPEA.TXT
shape_info
SHAPEFILES/SHAPEA.TXT


dumber  
./SHAPEFILES/SHAPEA.TXT
./SHAPEFILES/SHAPE.TXT
1
y

cp SHAPEFILES/SHAPE.TXT SHAPEFILES/SHAPE3.TXT

dumber  
./SHAPEFILES/SHAPE.TXT
./SHAPEFILES/SHAPE0.TXT
8
y

....................................
Make DSK files (optional)
....................................

cd SHAPEFILES
rm -f ceres512.bds
~/alpha_dsk/exe/mkdsk
COMMAND.TXT
cd ..

cd SHAPEFILES
rm -f ceres064.bds
~/alpha_dsk/exe/mkdsk
COMMAND0.TXT
cd ..

cd SHAPEFILES
rm -f ceres128.bds
~/alpha_dsk/exe/mkdsk
COMMAND1.TXT
cd ..

....................................
```
