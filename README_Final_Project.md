This README documents the workflow and purpose of my final project for SEES 3050. 
Purpose: My final project code is designed for thermal infrared GeoTIFF images and is intended to extract pixel values associated with temperature from thermal imagery. Users have the option to extract pixel values based on area by using shapefiles to determine boundaries for extraction. The code will extract pixel values from within shapefile boundaries and compile them into CSV documents. Then, the CSV files can be used for further analysis such as KS testing and histogram plotting. The code creates box-and-whisker plot figures to compare distributions of surface temperature spatially and temporally, comparing between designated sections of a project area and between collection dates and times. 

Workflow (Functions included):

Libraries used: 

Where to get the data:
An example dataset of GeoTIFF imagery will be located within rpacer's 3050 GISIL folder at LINK 

How to run the code: 
Determine the working directory containing your GeoTIFF data and specify this directory for the initial function. You can specify output directories for each function, or allow the code to create such directories for you. 
