#!/usr/local/bin/perl

#admit.cgi: Generates an admission profile for a pediatric patient
#Copyright (C) 1999 by John J. Welch
#This program is free software; you can redistribute it and/or
#modify it under the terms of version 2 of the the GNU General Public
#License as published by the Free Software Foundation.  This program is
#distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
#without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
#PARTICULAR PURPOSE.  See the GNU General Public License for more details.
#The GNU General Public license can be obtained from the Free Software
#Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307,
#USA.

#Load subroutine libaries
require ("cgi-lib.pl");
require ("peds.pl");
require ("temporal.pl");
require ("code_meds.pl");
require ("growth.pl");
require ("tables.pl");

#Parse the CGI information
&ReadParse(*input);

#How old?  Expressed in agemo and ageday (true biologic age) and calendar age.

if($input{'ageyears'} || $input{'agemonths'} || $input{'agedays'})
{$ageindays = $input{'ageyears'}*365.25 + $input{'agemonths'}*365.25/12 +
        $input{'agedays'};
}
else
{
 $ageindays = &DateDifference(
 $input{'currentyr'}.":".$input{'currentmo'}.":".$input{'currentday'},
 $input{'birthyr'}.":".$input{'birthmo'}.":".$input{'birthday'});
}

$agemo = $ageindays*12/365.25;
$age=&Days2YRMOWKDA($ageindays);

$length=$input{'lengthcm'};
$weight=$input{'kg'};
$sex = $input{'sex'};
$headcircumference = $input{'headcircumferencenumber'};

$bsa = &Mosteller($length,$weight);
$HSfluids = &HolidaySegar($weight);
$m2fluids = &BSAfluids ($bsa);

#Initialize Growth Parameters
&InitializeGrowth;
@measures = ("Length", "Weight","WeightForLength","HC");

#Load Growth Curve Definitions
&LoadNCHSFelsData;

#Calculate Growth Statistics For Each Measure
foreach $measure (@measures)
{
$cat=(($measure eq "WeightForLength")?$length:$agemo);

$fiftieth = &RefValue($cat,$measure,$sex,"50");
if (substr($fiftieth,0,1) eq "*")
  {$percentile{$measure} = "*";}
else
  { 
  #Assuming that a median could be calculated...
  $zscore{$measure} =
         &Zscore($cat,$measure,$sex,${$observed{$measure}},$fiftieth);
  $percentile{$measure} = 
         &TrimZero(&Zscore2Percentile($zscore{$measure}))." %";
  }
}

#Generate HTML
print &PrintHeader;
print "<HTML><BODY>";

#Header Information
print "<table width=100%>";
print "<TR><TD><B>Name:</B> $input{'lastname'}, $input{'firstname'}</TD>
       <TD><B>Medical Record: </B>";
print (($input{'medrecno'})?$input{'medrecno'}:"Not specified");
print "</TD><TD>";
if ($input{'birthmo'} && $input{'birthday'} && $input{'birthyr'})
   {print "<B>DOB: </B>".
  &DateNormal($input{'birthmo'},$input{'birthday'},$input{'birthyr'});}
print "</TD></TR>";
print "<TR><TD><B>Age:</B> $age old</TD><TD>";
print "<B>Wt-For-Len:</B> ".$percentile{'WeightForLength'};
print "</TD>
       <TD><B>Sex</B>: $input{'sex'}</TD></TR>";
print "<TR><TD><B>Weight</B>: ".&TrimZero($weight,4,1)." kg
              (".$percentile{'Weight'}.")</TD>
       <TD><B>Length</B>: ".&TrimZero($length,4,1)." cm
              (".$percentile{'Length'}.")</TD>
       <TD>";
if ($headcircumference){print "
           <B>Head Circ:</B> ".&TrimZero($headcircumference,4,1)." cm
	    (".$percentile{'HC'}.")";}
print "</TD></TR>";
print "<TR><TD colspan=2><B>Allergies: ";
print (($input{'allergies'})?$input{'allergies'}:"None specified.");
print "<TD valign=top><B>BSA</B>: ".&TrimZero($bsa)." m<sup>2</sup></TR>";
print "<TR><TD colspan=3><B>Admission Dx:</B> $input{'admitdx'}</TD></TR></TABLE>";


if ($ageindays <15 || $ageindays > 6940 || $weight < 3)
   {print "<P><strong>IMPORTANT NOTICE: The program which generates code
           medication doseage and drip rates is not designed for ";
   print (($ageindays > 6940)?"patients above 18 years of 
         age":"neonates");
   print "</strong>";}

&CodeMeds($weight,$ageindays);
&DripCodeMeds($weight,$ageindays);

#Airway Equipment
print "<h2>Airway Equipment</h2>";
print "<table WIDTH=100%><tr>";
  print "<td><center>
  <table BORDER ><tr><td colspan=2>Airway by
  Weight (",$weight,"kg) </td></tr>";
  &AirwayGrid(&ReadParmFile($weight,"airway_weight"));
  print "</table></center></td>";
  print "<td><center>
  <table BORDER ><tr><td colspan=2>Airway by Age ($age old)</td></tr>";
  &AirwayGrid(&ReadParmFile($ageindays,"airway_age"));
  print "</table></center></td>";
print" </tr></table>";

#Maintenance Fluids
print 
"<h2>Maintenance Fluids</h2>
<table align=center border=1>
<tr><td>Method</td><td>Daily</td><td>Hourly</td></tr>
<tr><td>Holiday-Segar</td><td>".&TrimZero($HSfluids,4,1)." cc/day</td><td>"
       .&TrimZero($HSfluids/24,4,1)." cc/hour</td></tr>
<tr><td>Body Surface Area</td><td>".&TrimZero($m2fluids,4,1)." cc/day</td><td>"
       .&TrimZero($m2fluids/24,4,1)." cc/hour</td></tr>
</table>"; 

#Vital Signs
print "<h2>Normal Vital Sign Ranges</h2>";

($HRhi,$HRlo,$RRhi,$RRlo,$Syshi,$Syslo,$Diahi,$Dialo) = 
 split(/:/,&ReadParmFile($ageindays,"vitals"),8);
print "<table align=center border=1>
<tr><td>Heart Rate</td><td>$HRlo to $HRhi</td><td>beats/min</td></tr>
<tr><td>Respiratory Rate</td><td>$RRlo to $RRhi</td><td>breaths/min</td></tr>
<tr><td>Sysolic BP</td><td>$Syslo to $Syshi</td><td>mmHg</td></tr>
<tr><td>Diastolic BP Rate</td><td>$Dialo to $Diahi</td><td>mmHg</td></tr>
</table><P>";

#The tail end:
&ReportHeader;
if ($input{'preparedby'})
  {print "<center>Prepared by $input{'preparedby'}</center>";}
print <<"ENDPRINT";
<TABLE>
<TR>
<TD BGCOLOR="#FFCCCC"><A HREF=
"../netscut/general_pediatrics/peds.html">
Heme-Onc</A></TD>
</TR>
<TR>
<TD BGCOLOR="#CCFFFF"><A HREF=
"../netscut/net_scut.html">
Net Scut Home</A></TD>
</TR>
</TABLE>

<hr>Please direct all comments to: <i>jack [-at symbol-] ri.org</i>
<BR>Last modification: November 5, 2001
</BODY>
</HTML>
ENDPRINT
