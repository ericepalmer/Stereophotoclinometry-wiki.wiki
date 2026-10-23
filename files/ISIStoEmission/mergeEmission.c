/*
cc -O3 mergeEmission.c -o t.mergeEmission
 -- not permanent because you have to update
		offset (based on phase.img)
		5064 if required (based on the file itself - currently a single record)
		scaling factor
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define SIZE 5064
#define	VERSION 2

int readLine (FILE *in, char *buf) {
	int	i;
	char	val;
	for (i=0; i<255; i++) {
		val = fgetc (in);
		buf [i] = val;
		buf [i+1] = '\0';
		if (val == '\n')
			return i;
	}//fori
	return i;

}

int main (int argc, char *argv []) {
	int	j;
	
	char headFile [100];
	char *root ;
	char headerStr [255];
	char phaseStr [255];
	char outFile [100];

	printf ("Version %d\n", VERSION);
	if (argc == 3) {
		strcpy (headerStr, argv [1]);
		strcpy (phaseStr, argv [2]);
		}
	else {
		printf ("Batch usage: %s <header.IMG> <baseEmm.img> \n", argv [0]);
		printf ("Enter source image to clone header from:  ");
		scanf ("%s", headerStr);
		printf ("Enter emission ISIS-generated img file:  ");
		scanf ("%s", phaseStr);
	}//else 


	// Set up the output by using the source header file and change 2nd char to E
	sprintf (headFile, "%s", headerStr);
	sprintf (outFile,  "%s", headerStr);
	outFile [1] = 'E';

	FILE *headF = fopen (headFile, "r");
	if (! headF ) { fprintf (stderr, "Can't open %s\n", headFile); exit (1); }
	FILE *dataF = fopen (phaseStr, "r");
	if (! dataF ) { fprintf (stderr, "Can't open %s\n", phaseStr); exit (1); }

	FILE *outF = fopen (outFile, "w");
	if (! outF ) { fprintf (stderr, "Can't open %s\n", outFile); exit (1); }

	sprintf (outFile,  "%s-meta", headerStr);
	outFile [1] = 'E';
	FILE *metaF = fopen (outFile, "w");
	if (! metaF ) { fprintf (stderr, "Can't open %s\n", outFile); exit (1); }


	// Copy header from template image into the new output image
	int	i;
	for (i=0; i<SIZE; i++) {
		char ch = fgetc (headF);
		fputc (ch, outF);
	}//for

	char buf [256], other [255];
	char keyword [256];
	short	byteOffset = 9999;
	float offset = -1;
	float scalingFactor = -1;
	long sum = 0;
	char offsetStr [100];
	char scalingStr [100];
	int flag=0;				// Tracks how many important options are set so we can stop
	// Read in header for the phase file, stop when we get the buf char
	// 1000 is a crazy max, and we should never get there
	for (i=0; i<1000; i++) {
		sum += readLine (dataF, buf);
		sscanf (buf, "%s = %s", keyword, other);

		// Find the keywords and set values
		fprintf (stderr, "%ld) %s  <-->  %s\n", sum, keyword, other);
		if (strcmp ("LABEL_RECORDS", keyword) == 0) {
			byteOffset = atoi (other);
			printf ("################ - found byte %d rec\n", byteOffset);
			flag++;
		}//if

		if (strcmp ("OFFSET", keyword) == 0) {
			strcpy (offsetStr, other);
			offset = atof (other);
			flag++;
		}//if

		if (strcmp ("SCALING_FACTOR", keyword) == 0)  {
			strcpy (scalingStr, other);
			scalingFactor = atof (other);
			flag++;
		}//if


		// We found all 3 parameters, break and scan lines
		if (flag >= 3)
			break;

		// The loop is done
		if (sum >= byteOffset) {
			printf ("%ld) ##-->%d<--\n", sum, buf [0]);
			break;
		}//if

	}//for i

	// Finish skipping crummy the header
	printf ("# Finish skipping %ld %d\n", sum, byteOffset);
	for (i=sum; i<byteOffset-15; i++) {
		char ch = fgetc (dataF);
		fputc (ch, stdout);
	}//for
	printf ("\n");

	printf ("## Sum: %ld\n", sum);
	printf ("## Offset: %s %f\n", offsetStr, offset);
	printf ("## scale: %s %f\n", scalingStr, scalingFactor);
	printf ("## ByteOffset: %d\n", byteOffset);

	// Save the metadata scaling factor
	fprintf (metaF, "Image: %s\n", headerStr);
	fprintf (metaF, "## Offset: %s\n", offsetStr);
	fprintf (metaF, "## scale: %s\n", scalingStr);
	fprintf (metaF, "## ByteOffset: %d\n", byteOffset);
	fclose (metaF);


	unsigned short bufferA [SIZE];
	i = 0;
	int min = 99999;
	int max = 0;
	unsigned char a[2];
	unsigned short val;
/*		// just used to show the top of the stuff
fread (bufferA, sizeof (short)*SIZE, 1, dataF);
for (j=0; j<20; j++) 
printf ("%u\n", bufferA [j]);
exit(0);
*/

	while ( feof (dataF) == 0) {
		fread (bufferA, sizeof (short)*SIZE, 1, dataF);
		for (j=0; j<SIZE; j++) {
			bufferA [j] /= 2;			// Yes, this should be kept as an int
			if (bufferA [j] < min) min = bufferA [j];
			if (bufferA [j] > max) max = bufferA [j];
		}//for
		if (i % 1000 == 0)
			printf ("%dk)	%u	=> %e	\n", i/1000, bufferA[3], bufferA[3] * scalingFactor + offset);
		fwrite (bufferA, sizeof (short)*SIZE, 1, outF);
		i++;
	}//while

	printf ("# Short line\n");
	for (j=0; j<30; j++) 
		printf ("%d ", bufferA[j]);
	printf ("\n");
	printf ("\n");
	printf ("\n");

	printf ("# This values are divided by 2 to deal with unsigned\n");
	printf ("Min/Max  %d/%d		%5.3f/%5.3f\n", min, max, min*scalingFactor+offset, max*scalingFactor+offset);

	printf ("other side)	%u	=> %e	\n", bufferA[SIZE-1], bufferA[SIZE-1] * scalingFactor + offset);
	printf ("Offset bytes were %d\n", byteOffset);


}//main
