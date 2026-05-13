# Import different library
import math
import arcpy
import numpy
import os
import sys
from numpy import *

# Get parameters from the interface
sensor = arcpy.GetParameterAsText(0)
band = arcpy.GetParameterAsText(1)
remove_method = arcpy.GetParameterAsText(2)
metadata_folder = arcpy.GetParameterAsText(3)
input_folder = arcpy.GetParameterAsText(4)
output_folder = arcpy.GetParameterAsText(5)

# Read txt file and create a dictionary to save these data
f1 = open(metadata_folder,'r')
text = f1.read()
new_list = text.split()
i = 0
new_dic = {}
while i < (len(new_list) - 1):
    new_dic[new_list[i]] = new_list[i+2]
    i = i + 3

# Obtain parameter values from the dictionary 
offset_band1 = new_dic.get('RADIANCE_ADD_BAND_1' , 0)
offset_band2 = new_dic.get('RADIANCE_ADD_BAND_2' , 0)
offset_band3 = new_dic.get('RADIANCE_ADD_BAND_3' , 0)
offset_band4 = new_dic.get('RADIANCE_ADD_BAND_4' , 0)
offset_band5 = new_dic.get('RADIANCE_ADD_BAND_5' , 0)
offset_band6 = new_dic.get('RADIANCE_ADD_BAND_6' , 0)
offset_band7 = new_dic.get('RADIANCE_ADD_BAND_7' , 0)
gain_band1 = new_dic.get('RADIANCE_MULT_BAND_1', 0)
gain_band2 = new_dic.get('RADIANCE_MULT_BAND_2', 0)
gain_band3 = new_dic.get('RADIANCE_MULT_BAND_3', 0)
gain_band4 = new_dic.get('RADIANCE_MULT_BAND_4', 0)
gain_band5 = new_dic.get('RADIANCE_MULT_BAND_5', 0)
gain_band6 = new_dic.get('RADIANCE_MULT_BAND_6', 0)
gain_band7 = new_dic.get('RADIANCE_MULT_BAND_7', 0)
sun_elev = new_dic.get('SUN_ELEVATION', 0)
Tz = 90 - float(sun_elev)

# Create lists to store these parameter values and connect the offsets and gains to each corresponding band
List_offset = [offset_band1, offset_band2, offset_band3, offset_band4, offset_band5, offset_band6, offset_band7]
List_gain = [gain_band1, gain_band2, gain_band3, gain_band4, gain_band5, gain_band6, gain_band7]
band_number = int(band)
offset_band = List_offset[band_number - 1]
gain_band = List_gain[band_number - 1]

# Create some dictionaries to store Solar Spectral Irradiance value
TM_landsat_4 = {1:195.7, 2:182.5, 3:155.7,4:103.3,5:21.49,7:8.072}
TM_landsat_5 = {1:195.7, 2:182.6, 3:155.4,4:103.3,5:21.50,7:8.067}
ETM_landsat_7 = {1:199.7, 2:181.2, 3:153.3,4:103.9,5:23.08,7:8.490,8:136.2}
MSS_landsat_1 = {1:182.3, 2:155.9, 3:127.6,4:88.01}
MSS_landsat_2 = {1:182.9, 2:153.9, 3:126.8,4:88.66}
MSS_landsat_3 = {1:183.9, 2:155.5, 3:129.1,4:88.79}
MSS_landsat_4 = {1:182.7, 2:156.9, 3:126.0,4:86.64}
MSS_landsat_5 = {1:182.4, 2:157.0, 3:124.9,4:85.34}

# Create list to save these dictionaries and connect the input sensor name with their corresponding Solar Spectral Irradiance value
satellite_number = [TM_landsat_4, TM_landsat_5, ETM_landsat_7, MSS_landsat_1, MSS_landsat_2, MSS_landsat_3, MSS_landsat_4, MSS_landsat_5 ]
satellite = {}
if sensor == 'landsat_4_TM':
    satellite = satellite_number[0]
if sensor == 'landsat_5_TM':
    satellite = satellite_number[1]
if sensor == 'landsat_7_ETM':
    satellite = satellite_number[2]
if sensor == 'landsat_1_MSS':
    satellite = satellite_number[3]
if sensor == 'landsat_2_MSS':
    satellite = satellite_number[4]
if sensor == 'landsat_3_MSS':
    satellite = satellite_number[5]
if sensor == 'landsat_4_MSS':
    satellite = satellite_number[6]
if sensor == 'landsat_5_MSS':
    satellite = satellite_number[7]

# count the number of rows and columns and to transfer the input raster file to a array with all of DN value in the raster file
try:
    row_number = str(arcpy.GetRasterProperties_management(input_folder , 'ROWCOUNT'))
    column_number = str(arcpy.GetRasterProperties_management(input_folder , 'COLUMNCOUNT'))
    myArray = arcpy.RasterToNumPyArray(input_folder)
except:
    print 'please input legel raster file'
    sys.exit(0)

# ARM module
def ARM():
    new_list_ARM = range(int(row_number) * int(column_number))
    n = 0
    for elem in myArray.flat:
        DN = float(elem)
        Lsat = float(offset_band1)/10.0 + DN * float(gain_band1)/10.0
        band_value = int(band)
        REF_p1 = math.pi * (Lsat - 0)
        REF_p2 = float(satellite.get(band_value,0)) * math.cos(Tz/57.295)
        REF = REF_p1 / REF_p2
        if REF < 0:
            REF = 0
        new_list_ARM[n] = REF
        n = n + 1
    New_array_ARM = array(new_list_ARM)
    New_array_ARM.shape = (int(row_number),int(column_number))
    myRaster_ARM = arcpy.NumPyArrayToRaster(New_array_ARM)
    try:
        myRaster_ARM.save(output_folder)
    except:
        print 'output should be legal raster file'

# Module to find minimum value in the raster file    
def functionDNvalue(myArray):
    index = 0
    indexminvaluenotzero= 0
    minvaluenotzero  = myArray.flat[index]
    for elemNum in myArray.flat:
        elemNum = float(elemNum)
        if elemNum <  minvaluenotzero and elemNum != 0:
            minvaluenotzero = elemNum
            indexminvaluenotzero = index
            index = index + 1
    return minvaluenotzero

# DOS module
def DOS():
    Lhaze_F = float(functionDNvalue(myArray))
    Lhaze = float(offset_band1)/10.0 + Lhaze_F * float(gain_band1)/10.0
    new_list_DOS = range(int(row_number) * int(column_number))
    n = 0
    band = 1
    for elem in myArray.flat:
        DN = float(elem)
        Lsat = float(offset_band1)/10.0 + DN * float(gain_band1)/10.0
        REF_p1 = math.pi * (Lsat - Lhaze)
        REF_p2 = float(satellite.get(band,0)) * math.cos(Tz/57.295)
        REF = REF_p1 / REF_p2
        if REF < 0:
            REF = 0
        new_list_DOS[n] = REF
        n = n + 1
    New_array_DOS = array(new_list_DOS)
    New_array_DOS.shape = (int(row_number),int(column_number))
    myRaster_DOS = arcpy.NumPyArrayToRaster(New_array_DOS)
    try:
        myRaster_DOS.save(output_folder)
    except:
        print 'output should be legal raster file'

# COS(t) module
def COS_t():
    Lhaze_F = float(functionDNvalue(myArray))
    Lhaze = float(offset_band1)/10.0 + Lhaze_F * float(gain_band1)/10.0
    new_list_COS_t = range(int(row_number) * int(column_number))
    n = 0
    band = 1
    for elem in myArray.flat:
        DN = float(elem)
        Radiance = float(offset_band1)/10.0 + DN * float(gain_band1)/10.0
        REF_p1 = math.pi * (Radiance - Lhaze)
        REF_p2 = satellite.get(band,0) * math.cos(Tz/57.295) * math.cos(Tz/57.295)
        REF = REF_p1 / REF_p2
        if REF < 0:
            REF = 0
        new_list_COS_t[n] = REF
        n = n + 1
    New_array_COS_t = array(new_list_COS_t)
    New_array_COS_t.shape = (int(row_number),int(column_number))
    myRaster_COS_t = arcpy.NumPyArrayToRaster(New_array_COS_t)
    try:
        myRaster_COS_t.save(output_folder)
    except:
        print 'output should be legal raster file'

# Connect the user-chose atmospheric correction method with our corresponding module
if remove_method == 'ARM':
    ARM()
if remove_method == 'DOS':
    DOS()
if remove_method == 'COS(t)':
    COS_t()

