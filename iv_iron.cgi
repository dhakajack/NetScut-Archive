#!/usr/local/bin/perl

#Computes an iv iron dextran infusion protocol for pediatric patients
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

#Parse the CGI information
&ReadParse(*input);

#Get Vital Parameters using CGI Data
($calcunit,$calcnumber)=split(/:/,
&VitalsForAge($input{'ageunits'},$input{'agenumber'}),3);

#Calculations
if ($input{'$weightunit'} eq "lb")
   {$input{'$weightnumber'} = &Pounds2Kilograms($input{'$weightnumber'})}
$epinephrine=0.01*$input{'weightnumber'};
if ($epinephrine > 0.3) {$epinephrine=0.3}
$methylprednisolone= 2*$input{'weightnumber'};
$mgFe= 0.66*$input{'weightnumber'} * (100 -
$input{'hemoglobin'}*100/14.8);

#Generate HTML
print &PrintHeader;
print "<HTML><BODY>";
print "<H1>Intravenous Iron Order Recommendations</H1>";

print "<B>Summary</B>
<p>
These are infusion recommendations for a "
 ,$input{'agenumber'}," ",$input{'ageunit'}," old patient, with a current weight
of ",
 $input{'weightnumber'}," kg.  The total amount of intravenous iron to
be infused is ";
printf ("%.1f",$mgFe);
print " mg.";

print "<p>
<DL>
<DD>
<IMG SRC='../icons/reddot.gif'>
Dilute the total dose in 500 mL normal saline</DD>
<DD>
<IMG SRC='../icons/reddot.gif'>
Emergency drugs (see below) should be present in syringes at the
patient's bedside</DD>
<DD>
<IMG SRC='../icons/reddot.gif'>
Administer 15 mL/min of the above solution by iv for 2 minutes as a
test dose</DD>
<DD>
<IMG SRC='../icons/reddot.gif'>
Observe for one hour for sign of acute reaction</DD>
<DD>
<IMG SRC='../icons/reddot.gif'>
If no reaction, infuse at 6 mg/minute (";
printf("%.1f",3000/$mgFe);
print " mL per minute, or ";
printf("%.1f",180000/$mgFe);
print " mL per hour)</DD>
<DD>
<IMG SRC='../icons/reddot.gif'>
Total infusion time is calculated to be: ";
printf ("%.1f",$mgFe/6);
print " minutes.</DD>
</DL>
<P>The infusion should finish within 6 hours of preparation of the iron as
iron dextran will not remain in solution indefinitely.";
print "<P><B>Emergency Drugs:</B><p>
In event of systemic reaction, the following emergency drugs should be
available:<p>
<table align=center border=1>
	<tr>
		<td>Drug</td>
		<td>Dose</td>
		<td>Administer</td>
	</tr>
	<tr>
		<td>Epinephrine</td>
		<td>0.01 mL/kg sc of 1:1000 (max 0.3 mL)</td>
		<td>";
printf("%.2f",$epinephrine);
print" 		mL</td>
	</tr>";
print"  <tr>
		<td>Methylprednisolone</td>
		<td>2 mg/kg iv</td>
		<td>";
printf("%.2f",$methylprednisolone);
print"		mg</td>
	</tr>
</table>";
print"<B>Monitoring</B><p>
Vitals signs should be monitored every 15 minutes for the first 30
minutes, every 30 minutes for the next hour, and hourly thereafter until
the infusion is complete.<p>";

&Warnings($input{'ageunits'},$input{'agenumber'}); 
print "<h2>Acknowledgement</h2><p>
Auerbach, M., Witt, D., Toler, W., Fierstein, M., Lerner, R.G., and
Ballard, H.  1988.  
<u>Clinical use of the total dose intravenous infusion of
iron dextran.</u>
<i>Journal of Laboratory and Clinical Medicine</i>
<b>111</b>:566-570.
<p><hr><p>";

print <<"ENDPRINT";
<BR>&nbsp;
<TABLE>
<TR>
<TD BGCOLOR="#FFCCCC"><A HREF=
"../netscut/heme_onc/heme-onc.html">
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
