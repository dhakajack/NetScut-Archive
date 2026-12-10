#!/usr/local/bin/perl

#code_meds.cgi: computes pediatric emergency medication doses & drip rates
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

#Parse the CGI information
&ReadParse(*input);

#How old?
if ($input{'agenumber'})
   {$ageindays = &ConvertToDays($input{'ageunits'},$input{'agenumber'});}
else
 {
 $ageindays = &DateDifference(
 $input{'currentyr'}.":".$input{'currentmo'}.":".$input{'currentday'},
 $input{'birthyr'}.":".$input{'birthmo'}.":".$input{'birthday'});
 }
$age=&Days2YRMOWKDA($ageindays);

#Weight in Kilos
if ($input{'weightunits'} eq "pounds")
   {$weight=Pounds2Kilograms($input{'weightnumber'});}
else 
   {$weight = $input{'weightnumber'};}

#Generate HTML
print &PrintHeader;
print "<HTML><BODY>";

#Header Information
print "<h2>Patient Information:</h2>";
print "<table width=100%>";
print "<TR><TD><B>Name:</B> $input{'lastname'}, $input{'firstname'}</TD>
       <TD><B>Medical Record: </B>";
print (($input{'medrecno'})?$input{'medrecno'}:"Not specified");
print "</TD><TD>";
if ($input{'birthmo'} && $input{'birthday'} && $input{'birthyr'})
   {print "<B>DOB: </B>".
  &DateNormal($input{'birthmo'},$input{'birthday'},$input{'birthyr'});}
print "</TD></TR><TR><TD colspan=2>";
print "<B>Weight</B>: ".&TrimZero($weight,4,1)." kg";
print "</TD><TD><B>Age:</B> $age old</TD></TR>";
print "<TR><TD colspan=3><B>Allergies: ";
print (($input{'allergies'})?$input{'allergies'}:"None specified.");
print "</TABLE>";

if ($ageindays <15 || $ageindays > 6940 || $weight < 3)
   {print "<P><strong>IMPORTANT NOTICE: The program which generates code
           medication doseage and drip rates is not designed for ";
   print (($ageindays > 6940)?"patients above 18 years of 
         age":"neonates");
   print "</strong>";}

&CodeMeds($weight,$ageindays);
&DripCodeMeds($weight,$ageindays);
print "<P>";
&ReportHeader;
if ($input{'preparedby'})
  {print "<center>Prepared by $input{'preparedby'}</center>";}
print <<"ENDPRINT";
<TABLE>
<TR>
<TD BGCOLOR="#FFCCCC"><A HREF=
"../netscut/picu/picu.html">
PICU</A></TD>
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
