#!/usr/local/bin/perl

#propafol.cgi: Generates suggested propafol protocol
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

#How old?  Expressed in ageday (true biologic age) and age (calendar age).

if ($input{'agenumber'})
   {$ageindays = &ConvertToDays($input{'ageunits'},$input{'agenumber'});}
else
{
 $ageindays = &DateDifference(
 $input{'currentyr'}.":".$input{'currentmo'}.":".$input{'currentday'},
 $input{'birthyr'}.":".$input{'birthmo'}.":".$input{'birthday'});
}

$age=&Days2YRMOWKDA($ageindays);

$weight=($input{'weightunits'} eq "pounds")?&Pounds2Kilograms($input{'weightnumber'}):
         $input{'weightnumber'};

$bolus = ($weight <= 25)?sprintf("%d",$weight*20)." mL (20 mL/kg)":"500 mL";

($solids,$clears) = split(/:/,&ReadParmFile($ageindays,"NPO.rc"),2);

#Generate HTML
print &PrintHeader;
print "<HTML><HEAD><TITLE>Propafol Protocol</TITLE></HEAD><BODY>";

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
print "<TR><TD><B>Age:</B> $age old</TD>
        <TD><B>Weight</B> ".&TrimZero($weight,4,1)." kg</TD>
	<TD><B>Propafol Stock:</B>
         $input{'propafolstock'} mg/mL</TD></TR>";
print "<TR><TD colspan=3><B>Allergies: ";
print (($input{'allergies'})?$input{'allergies'}:"None specified.");
print "</TD></TR></TABLE>";
print "<HR>";


print "<table COLS=2 WIDTH=100%>
<tr>
<td><img SRC=redsquare.gif height=17 width=17> Consent for Procedure
and Anaesthesia</td>
<td><b>Equipment Available and Functional:</b></td>
</tr>
<tr>
<td><img SRC=redsquare.gif height=17 width=17> No Allergy to Soy or Egg
protein</td>
<td><img SRC=redsquare.gif height=17 width=17> 
<a href=#Airway>Airway Equipment</a></td>
</tr>
<tr>
<td><img SRC=redsquare.gif height=17 width=17> No history of prior adverse
reaction of anaethetics</td>
<td><img SRC=redsquare.gif height=17 width=17> Oxygen Source</td>
</tr>
<tr>
<td><img SRC=redsquare.gif height=17 width=17> 
<a href=#Vitals>Vital signs</a> stable prior
to procedure</td>
<td><img SRC=redsquare.gif height=17 width=17> Suction with Yankauer
catheter</td>
</tr>
<tr>
<td><img SRC=redsquare.gif height=17 width=17> NPO &gt; $clears hours
clears</td>
<td><img SRC=redsquare.gif height=17 width=17> CR, pulse oximeter, appropriate
BP cuff</td>
</tr>
<tr>
<td><img SRC=redsquare.gif height=17 width=17> NPO &gt; $solids hours
for other liquids and solids</td>
<td><img SRC=redsquare.gif height=17 width=17> Crystalloid available, bolus $bolus
</td>
</tr>
</table>";

print "<HR>";

print "<h2>Method I:&nbsp; Manual Administration</h2>

<center><table>
<tr>
<td>Induction dose (2 mg/kg) =&nbsp;</td>
<td></td>
<td>= mL of 9 mg/mL propafol</td></tr>
<tr>
<td>Bolus doses (1 mg/kg) =</td>
<td></td>
<td>= mL of&nbsp; 10 mg/mL propafol, titrated to effect</td>
</tr>
</table></center>";

print"<h2>Method II:&nbsp; Propafol Drip</h2>
<center><table>
<tr>
<td>Induction dose (2 mg/kg) =&nbsp;</td>
<td></td>
<td>= mL of 9 mg/mL propafol</td>
</tr>
<tr>
<td>Infusion rate (100 mcg/kg/min)=</td>
<td></td>
<td>= mL/hour of 10 mg/mL propafol</td>
</tr>
<tr>
<td>Bolus doses (0.5 mg/kg) =</td>
<td></td>
<td>= mL of&nbsp; 10 mg/mL propafol, titrated to effect</td>
</tr>
</table></center>";

#Code Medications
if ($ageindays <15 || $ageindays > 6940 || $weight < 3)
   {print "<P><strong>IMPORTANT NOTICE: The program which generates code
           medication doseage and drip rates is not designed for ";
   print (($ageindays > 6940)?"patients above 18 years of 
         age":"neonates");
   print "</strong>";}

&CodeMeds($weight,$ageindays);
&DripCodeMeds($weight,$ageindays);

#Airway Equipment
print "<a name=Airway></a><h2>Airway Equipment</h2>";
print "<table WIDTH=100%><tr>";
  print "<td><center>
  <table BORDER ><tr><td colspan=2>Airway by
  Weight (",&TrimZero($weight,4,1)," kg) </td></tr>";
  &AirwayGrid(&ReadParmFile($weight,"airway_weight.rc"));
  print "</table></center></td>";
  print "<td><center>
  <table BORDER ><tr><td colspan=2>Airway by Age ($age old)</td></tr>";
  &AirwayGrid(&ReadParmFile($ageindays,"airway_age.rc"));
  print "</table></center></td>";
print" </tr></table>";

#Vital Sign Normal Parameters
print "<a name=Vitals></a><h2>Normal Vital Sign Ranges</h2>";

($HRhi,$HRlo,$RRhi,$RRlo,$Syshi,$Syslo,$Diahi,$Dialo) = 
 split(/:/,&ReadParmFile($ageindays,"vitals.rc"),8);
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
<TD BGCOLOR="#CCFFFF"><A HREF=
"http://gucfm.georgetown.edu/welchjj/netscut/net_scut.html">
Net Scut</A></TD>
</TR>
</TABLE>
<HR>Please direct all comments to: <I><A
HREF="mailto:welchjj\@gucfm.georgetown.edu">Jack
Welch, M.D., Ph.D.</A></I>
<BR>Last modification: June 30, 1999
</BODY>
</HTML>
ENDPRINT
