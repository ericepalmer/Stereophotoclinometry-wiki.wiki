From Terik Daly on 29 Nov 2017.

How to run [limber](limber) to create a starting shape model

 1.	Make a [LIMBFILES](LIMBFILES) directory if one doesn’t already exist in the moon’s directory (e.g., HELENE).

 2.	Make a list of images to tuck, called “TUCKER.TXT”.
  a.	Make a text file called “TUCKER.TXT” in the moon’s directory (e.g., HELENE). 
  a.	Take a look at the images on the Planetary Atlas or using ISIS and populate this text file with a list of unhelpful images that you want tucked away so that they are not included in the model (e.g., overlapping limbs with other moons, etc.). 
  a.	The last line of the file must be END.

 3.	Run “TUCKER”. This creates a lithos script. Copy and paste the script (two lines) into the command line. Doing so updates [PICTLIST.TXT](PICTLIST.TXT) and puts a ! in front the tucked images.

 4.	Erase contents of TUCKER.TXT (leave "END"). Otherwise if you run TUCKER again, it will untuck the images in the list.

 5.	Create [LIMBER.IN](LIMBER.IN) in the moon’s directory. Copy this over from another body (e.g., Helene) on which limber has already been run. 
  a.	You may need to update the shape to [SHAPE.TXT](SHAPE.TXT) in the first line.
  a.	This will need to be updated each time you run limber so that you don’t overwrite the previous shapes (e.g., SHAPEL.TXT for the first limber shape).
  a.	Some rows in [LIMBER.IN](LIMBER.IN) may need adjusted for different objects, and these will change as you iterate through [limber](limber) and [register](register). 
    i.	For Calypso: Bob changed max search range in pixels down to 10 (from 100) because Calypso is so tiny.
    i.	For Calypso: Bob changed the max phase for terminators to 10, then 20, then 30 because he wasn’t liking the results.
    i.	For Calypso: Bob changed the max height wrt shape down to 10, then up to 15
    i.	For Calypso: Bob also changed the scaling factor up to 4, then down to 3.

6. Make a list of images to use in limber, called [LIMBER.TXT](LIMBER.TXT)
  a. Make a text file called [LIMBER.TXT](LIMBER.TXT) in the moon’s directory (e.g., HELENE).
  a. Populate the text file with the image numbers of the images you want to use to make the limber model. 
  a. The format of this list is the same as [PICTLIST.TXT](PICTLIST.TXT) — a space before the image name, and END as the last line. END does not have a preceding space.
  a. Make sure these images have been registered as best they can to a triax, Stooke, or Thomas shape before running limber.

7. Run [limber](limber).
  a. [limber](limber) will extend vectors from the shape until it hits a limb in the image. 
  a. Running [limber](limber) populates [LIMBVECS.TXT](LIMBVECS.TXT) and the [LIMBFILES](LIMBFILES) directory.

8. Use DUMBER to dumb down the shape model a bit.
  a. Input infile: SHAPEFILES/SHAPEL.TXT (or whatever the shape was)
  a. Input outfile: SHAPEFILES/SHAPEX.TXT
  a. Input m: 4
  a. Trim albedo: y

9. Combine the limb vectors and shape vectors into a single file.
  a. Copy [LIMBVECS.TXT](LIMBVECS.TXT) to a new file called VECS.txt.
  a. Delete the first line (e.g., 64, 512, etc.)
  a. Copy the shape vectors from SHAPEX.TXT into the temporary file VECS.TXT.
  a. Once again, delete the first line (e.g., 64, 512, etc.)

10. Run [vecs2cube](vecs2cube). This will change SHAPEX.
  a. This doesn’t use any spherical harmonics, just the vectors, to make a crude shape model.
  a. Input vectorfile: VECS.TXT
  a. q: 16
  a. Input shapefile: SHAPEFILES/SHAPEX.TXT

11. Run [shape2maps](shape2maps) to see what the shape model looks like.
  a. Input shapefile: SHAPEFILES/SHAPEX.TXT.
  a. To actually visualize the shape, ./view_shape.txt
  a. (EEP - Run [view_shape](view_shape) to get an image)

12. Save new shape as VECS.TXT, removing the first line.
  a. Copy SHAPEFILES/SHAPEX.TXT to VECS.TXT, then remove the first line.

13. Run [vecs2shape](vecs2shape) to smooth model. This will update SHAPEX.
  a. This translates VECS.TXT into a format that SPC can read/visualize.
  a. Input vector file: VECS.TXT
  a. Input q, lmax: 512, 13
   i.	q is the resolution of the model
   i.	lmax is the max l for the spherical harmonic fit. Odd ones tend to work better.
   i.	You’ll fiddle with these values a lot as you iterate through limber/register later.
  a.	Input shapefile: SHAPEFILES/SHAPEX.TXT (or whatever the file is you are working with, e.g., SHAPEL.TXT, etc.)

 14.	Use [dumber](dumber) to dumb down the shape model a bit.
  a.	Input infile: SHAPEFILES/SHAPEX.TXT (or whatever the shape was)
  a.	Input outfile: SHAPEFILES/SHAPEL.TXT
  a.	Input m: 8
  a.	Trim albedo: y

 15.	Run [shape2maps](shape2maps) to see what the shape model looks like.
  a.	Input shapefile: SHAPEFILES/SHAPEL.TXT (or whatever shape you are on)
  a.	To actually visualize the shape, ./view_shape.txt

 16.	Run [register](register) and spot check how images compare to the shape.

 17.	Use [display](display) to spot check how well limber identified the limbs on those same images.
  a.	If the limbs weren’t identified correctly, then adjust parameters in [LIMBER.IN](LIMBER.IN) until the images’ limbs are ID’ed correctly.
  a.	Using the ORIGIN landmark in ROCKER provides a really easy way to view how well the shape aligns with the images at a glance.
  i.  (EEP rocker is an old program that is being used to show the origin and provide a general-health-of-the-model evaluation)

 18.	You can also use [coverage](coverage) to see how good the limb coverage is.
  a.	All maps
  a.	Scale: 0/100
  a.	Add limb vectors? y

 19.	Iterate through the process until you are happy with the shape. You’ll end up re-running LIMBER, DUMBER, VECS2CUBE, VECS2SHAPE, and REGISTER a lot, probably making some tweaks to [LIMBER.IN](LIMBER.IN) along the way. Bob cycled through this at least 5 times for Calypso. 
  a.	Before re-running LIMBER, make a copy of [SHAPE.TXT](SHAPE.TXT) (e.g., SHAPEL.TXT) so that you don’t lose the intermediate shape when you re-run LIMBER.
  a.	In [LIMBER.IN](LIMBER.IN), you need to update the shape in the first line to whatever shape you’ve been working on (e.g., SHAPEL.TXT) if you want to re-run/iterate.

}}}
