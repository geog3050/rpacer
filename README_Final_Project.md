This README documents the workflow and purpose of my final project for SEES 3050. 
Purpose: My final project code is designed for thermal infrared GeoTIFF images and is intended to extract pixel values associated with temperature from thermal imagery. Users have the option to extract pixel values based on area by using shapefiles to determine boundaries for extraction. The code will extract pixel values from within shapefile boundaries and compile them into CSV documents. Then, the CSV files can be used for further analysis such as KS testing and histogram plotting. The code creates box-and-whisker plot figures to compare distributions of surface temperature spatially and temporally, comparing between designated sections of a project area and between collection dates and times. 

Workflow (Functions included):
1. extract_image_data_wPolygonsNew(shapefileLocation, imgLocation, outCSVLocation)
   This function was adapted from image processing code written by Dr. Susan Meerdink. "This function loads in a shapefile with polygons (NOT points) into a geopandas database. It exacts the pixel spectra that fall within a polygon and outputs the values into a csv. Every row in the output CSV are a pixel in the image."

2. Extract_to_CSV(imgDir, outDir, shpLocationPolygon)
   This function loops through folders of thermal IR imagery data, runs the previously created extraction function and creates CSV files for each image

3. Combine_Thermal_Flight_Lines_to_CSV(csv_dir, out_dir)
   This function combines CSV files for specific flight times into one. My CSVs were created from separate Tiffs for each of 17 UAS flight lines for ease of analysis.

4. Get_Mean_Thermal_Values(csv_dir, out_dir)
   This function calculates mean values for each area from the combined CSV files. Prints results and saves them as CSV files based on initial file name.

5. KS_Test(csv_dir, out_dir)
   KS Test function which loops through the mean thermal values CSV files and performs a KS test, reporting KS statistic and p-value. Saves separate CSV of results 

6. Create_Histograms(csv_dir, out_dir)
   This function creates histograms of CSV value categories to visualize distributions for each date. Histograms are displayed in results and saved as PNG files.

7. Create_Box_Whisker_Plots(csv_dir, out_dir)
   This function creates paired box and whisker plots for areas of the study site and for each flight time and date. Plots are saved as PNG files in the output directory and displayed as results

   


Libraries used: 
fiona
geopandas 
rasterio 
glob
os
default dict from collections
numpy
pandas
scipy.stats
matplotlib.pyplot
matplotlib.patches
re
datetime


Where to get the data:
An example dataset of GeoTIFF imagery will be located within rpacer's 3050 GISIL folder at LINK 

How to run the code: 
Determine the working directory containing your GeoTIFF data and specify this directory for the initial function. You can specify output directories for each function, or allow the code to create such directories for you. 
