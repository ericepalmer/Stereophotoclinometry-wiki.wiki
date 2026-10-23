Generates six ".MAP" files in the [SHAPEFILES](SHAPEFILES) directory.  These are used to make visualizations of the shape model using [view_shape](view_shape)

This is run from your working directory, so you must include SHAPEFILES in the path you provide to the program.  It makes the SHAPE[1-6].MAP and looks for SHAPEFILES in which to put it

## Input
The name of the shape file you want to use

```
SHAPEFILES/step1-shape.txt
```


## Output
Support files.  These are only needed for [view_shape](view_shape) (which needs geometry.in)

```
SHAPEFILES/SHAPE1.MAP
SHAPEFILES/SHAPE2.MAP
SHAPEFILES/SHAPE3.MAP
SHAPEFILES/SHAPE4.MAP
SHAPEFILES/SHAPE5.MAP
SHAPEFILES/SHAPE6.MAP
```



You can use the tool viewShape.sh to see it.
