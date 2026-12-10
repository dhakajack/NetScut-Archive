#!/usr/local/bin/perl

#ivig.cgi:Computes protocol for infusion of iv IgG for pediatric patients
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

sub TableGenerateLine
{
local ($time,$infused,$remains,$igrate,$NSrate)=@_;
local ($hours,$minutes)=&TimeElapsed($time);
print "<tr>
		<td>";
printf("%02d",$hours);
print ":";
printf("%02d",$minutes);

print "		</td>
		<td>";
printf("%.1f",$infused);
print "				</td>
		<td>";
printf("%.1f",$remains);
print "				</td>
		<td>";
printf("%.1f",$igrate);
print "				</td>
		<td>";
printf("%.1f",$NSrate);
print "				</td>
	</tr>";
return ();
}

#Parse the CGI information
&ReadParse(*input);

#Calculations
$infusionrate=&HolidaySegar($input{'weight'})/24*$input{'fluidrate'};
$totalvolume = $input{'dose'}*$input{'weight'}*100/$input{'percentivig'};   
$epinephrine=0.01*$input{'weight'};
if ($epinephrine > 0.3) {$epinephrine=0.3}
$diphenhydramine = 2*$input{'weight'};
$methylprednisolone= 2*$input{'weight'};

#Generate HTML
print &PrintHeader;
print "<HTML><BODY>";
print <<"ENDPRINT";
<H1>IVIG Infusion Order Recommendations</H1>
<BR>
ENDPRINT

print "<B>Summary</B><p>These are infusion recommendations for a "
 ,$input{'agenumber'}," ",$input{'ageunits'}," old patient, with a
current weight of ",
 $input{'weight'}," kg.  The total amount of IvIg to be infused is ",
 $input{'dose'}," g/kg, for a total infusion amount of ",
 $input{'dose'}*$input{'weight'}," grams of intravenous IgG (which is ";
printf("%.0f",$totalvolume);
print " cc of ",$input{'percentivig'}," % solution of IVIG).  
 Infusion will begin at a rate of 0.01 mL/kg/minute and gradually rise 
 to a maximum rate of ",$input{'maxrate'}," mL/kg/minute.  The combined 
 rate of IvIg and normal saline carrier fluid will equal ",
 $input{'fluidrate'}," times maintenance which is calculated to be ";
printf("%.1f",$infusionrate);
print " cc/minute.";

$ivigrate = 0.01;
$hourlyivig= 0.01*$input{'weight'}*60;
$time=0;
$remaining=$totalvolume;

print "<p><p>
	<table align=center border=1>
	<tr>
		<td>Elapsed Time (hh:mm)</td>
		<td>Volume Infused (ml)</td>
		<td>Volume Remaining (ml)</td>
		<td>IVIG Rate (ml/hr)</td>
		<td>NS Rate (ml/hr)</td>
	</tr>";

&TableGenerateLine($time,$totalvolume-$remaining,
	$remaining,$hourlyivig,$infusionrate-$hourlyivig);

while (0.5*$hourlyivig < $remaining)
{
$time=$time+30;
$remaining = $remaining - 0.5*$hourlyivig;
if ($ivigrate < $input{'maxrate'})
	{
	$ivigrate = $ivigrate + 0.01;
	$hourlyivig=$ivigrate*60*$input{'weight'};
	if ($hourlyivig > $infusionrate)
		{
		$hourlyivig = $infusionrate;
		}
	}
&TableGenerateLine($time,$totalvolume-$remaining,$remaining,
	$hourlyivig,$infusionrate-$hourlyivig);
}
$time=$time+$remaining/($hourlyivig/60);
&TableGenerateLine($time,$totalvolume,0,$hourlyivig,$infusionrate-$hourlyivig);
print "</table><p>";

print "<B>General Instructions</B><p>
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
	</tr>
	<tr>
		<td>Diphenhydramine</td>
		<td>2 mg/kg iv</td>
		<td>";
printf("%.2f",$diphenhydramine);
print"		mg</td>
	</tr>";
print"  <tr>
		<td>Methylprednisolone</td>
		<td>2 mg/kg iv</td>
		<td>";
printf("%.2f",$methylprednisolone);
print"		mg</td>
	</tr>
</table>";

print"<P><B>Monitoring</B><p>
Vitals signs should be monitored every 15 minutes for the first 30
minutes, every 30 minutes for the next hour, and hourly thereafter until
the infusion is complete.<p>";

&Warnings($input{'ageunits'},$input{'agenumber'}); 

print "<h2>Acknowledgement</h2><p>
Rasmesh, S., Schwartz, S.A.  1995.  <u> Therapeutic Uses of Intravenouns
Immunoglobulin (IVIG) in Children </u><i> Pediatrics in
Review</i><b> 16</b>:403-410.
<p><hr><p>";

print <<"ENDPRINT";
<BR>&nbsp;
<TABLE>
<TR>
<TD BGCOLOR="#FFCCCC"><A HREF=
"../netscut/general_pediatrics/peds.html">
General Pediatrics</A></TD>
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
