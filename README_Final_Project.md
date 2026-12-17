This README documents the workflow and purpose of my final project for SEES 3050. 
Purpose: My final project code is designed for thermal infrared GeoTIFF images and is intended to extract pixel values associated with temperature from thermal imagery. Users have the option to extract pixel values based on area by using shapefiles to determine boundaries for extraction. The code will extract pixel values from within shapefile boundaries and compile them into CSV documents. Then, the CSV files can be used for further analysis such as KS testing and histogram plotting. The code creates box-and-whisker plot figures to compare distributions of surface temperature spatially and temporally, comparing between designated sections of a project area and between collection dates and times. 

	Libraries: 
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
	datetime as date

Workflow (Functions named): 

	extract_image_data_wPolygonsNew(shapefileLocation, imgLocation, outCSVLocation) 

	Description:
	This function was adapted from image processing code written by Dr. Susan Meerdink. "This function loads in a shapefile with polygons (NOT points) into a geopandas database. It 	exacts the pixel spectra that fall within a polygon and outputs the values into a csv. Every row in the output CSV are a pixel in the image." 

	Parameters 
	ShapefileLocation: Location of shapefile for pixel value extraction boundaries 
	ImgLocation: Location of geotiff image within folder 
	outCSVLocation: Location of output CSV 

	Outputs
	CSV file containing pixel values for input image. CSV name follows naming convention of input image.

 

	Extract_to_CSV(imgDir, outDir, shpLocationPolygon) 
	
	Description: 
	This function loops through folders of thermal IR imagery data, runs the previously created extraction function and creates CSV files for each image. 

	Parameters 
	imgDir: Location of Tiff image files for pixel value extraction 
	outDir: Output directory for csv files 
	shpLocationPolygon: Location of shapefile polygons for pixel extraction 

	Outputs
	CSV files containing pixel values for each input image. This will loop through directories. CSVs are named after input image names. 

 

	Combine_Thermal_Flight_Lines_to_CSV(outDir, csv_dir_combined)

	Description: 
	This function combines CSV files for specific flight times into one. My CSVs were created from separate Tiffs for each of 17 UAS flight lines for ease of analysis. 

    Parameters  
	outDir: Input csv directory 
	csv_dir_combined: Output csv directory for combined thermal csvs 

	Outputs 
	CSV files combining values of all CSV files for each specific date and time found in the folder. This compiles data from multiple flightlines into one dataset

 

	Get_Mean_Thermal_Values(csv_dir_combined, mean_dir)
	
	Description: 
	This function calculates mean values for each area from the combined CSV files. Prints results and saves them as CSV files based on initial file name. 

	Parameters  
	csv_dir_combined: Input csv directory 
	mean_dir: Output csv directory for mean thermal values 

	Outputs
	CSV file containing mean values compiled from input CSV datasets

 

	KS_Test(csv_dir_combined, ks_dir) 
	
	Decription: 
	KS Test function which loops through the thermal values CSV files for each flight time and performs a KS test to compare the prairie and grass sections, reporting KS statistic 	and p-value. Saves separate CSV of results. 

	Parameters  
	csv_dir_combined: Input csv directory 
	ks_dir: Output csv directory for ks test results 

	Outputs
	CSV files containing KS statistics and P-values for input CSV files

 

	Create_Histograms(csv_dir_combined, hist_dir)
	
	Description: 
	This function creates histograms of CSV value categories to visualize distributions for each date. Histograms are displayed in results and saved as PNG files.  

	Parameters  
	csv_dir_combined: Input csv directory 
	hist_dir: Output csv directory for histograms 

	Outputs
	Histograms of CSV value distributions in PNG format

 

	Create_Box_Whisker_Plots(csv_dir_combined, plot_dir) 
	Description: 
	This function creates paired box and whisker plots for areas of the study site and for each flight 	time and date. Plots are saved as PNG files in the output directory and 		displayed as results. 

	Parameters  
	csv_dir_combined: Input csv directory 
	plot_dir: Output directory for box and whisker plots 

	Outputs
	Paired box and whisker plots created using input CSV files in PNG format


Where to get the data:
An example dataset of GeoTIFF imagery and shapefiles will be located within rpacer's 3050 GISIL folder at S:\2026_Fall\SEES-3050\STUDENT\rpacer\Final_Project

How to run the code: 
Determine the working directory containing your GeoTIFF data and specify this directory for the initial function. You can specify output directories for each function, or allow the code to create such directories for you. 
