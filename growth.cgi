#!/usr/local/bin/perl
#Load subroutine libaries
require ("cgi-lib.pl");
require ("peds.pl");
require ("temporal.pl");
require ("growth.pl");
require ("tables.pl");

#Parse the CGI information
&ReadParse(*input);

if($input{'ageyears'} || $input{'agemonths'} || $input{'agedays'})
{$age = $input{'ageyears'}*12 + $input{'agemonths'} +
        12*$input{'agedays'}/365.25;
}
else
{
 $age = &DateDifference(
$input{'currentyr'}.":".$input{'currentmo'}.":".$input{'currentday'},
$input{'birthyr'}.":".$input{'birthmo'}.":".$input{'birthday'})*12/365.25;
}

$length=$input{'lengthcm'};
$weight=$input{'kg'};
$sex = $input{'sex'};
$headcircumference = $input{'headcircumferencenumber'};

#Initialize Growth Parameters
&InitializeGrowth;

#Load Curve Definitions
&LoadNCHSFelsData
;
@measures = ("Length", "Weight","WeightForLength","HC");

#Calculate Each Measure
foreach $measure (@measures)
{
$cat=(($measure eq "WeightForLength")?$length:$age);

$fiftieth = &RefValue($cat,$measure,$sex,"50");
if (substr($fiftieth,0,1) eq "*")
  {&nibble($fiftieth);
   $error{$measure}=$fiftieth;
   #The other calculations are skipped, but an attempt is made to
   #calculate the FiftyForCat down further.
   $zscore{$measure} = "*";
   $percentile{$measure} = "*";
   $mediandiff{$measure} = "*";
   $medianpercent{$measure} = "*";
  }
else
  { 
  #Assuming that a median could be calculated...
  $zscore{$measure} =
         &Zscore($cat,$measure,$sex,${$observed{$measure}},$fiftieth);
  $percentile{$measure} = 
         &Zscore2Percentile($zscore{$measure});
  $mediandiff{$measure} = 
         &Relative2Median(${$observed{$measure}},$fiftieth);
  $medianpercent{$measure} = (${$observed{$measure}}/$fiftieth*100)."%";
  }
#and in either event, try to get the 50% for category
$fiftyforcat{$measure} =
     &FiftyForCat($cat,$measure,$sex,${$observed{$measure}});
   if (substr($fiftyforcat{$measure},0,1) eq "*")
    {&nibble($fiftyforcat{$measure});
     $error{$measure} .= $fiftyforcat{$measure};
     $fiftyforcat{$measure} = "*";
    }
}

#Generate HTML
print &PrintHeader;
print "<HTML><BODY>";
print "<H1>Anthropometric Calculations</H1>";

print "<TABLE width=100%>
	<TR>      
 	<TD><B>Age:</B> ".&TrimZero($age)." month".(($age ==
            1)?"":"s")."</TD>
       	<TD><B>Sex:</B> $sex</TD>
	<TD><B>Length:</B> ".&TrimZero($length)." cm</TD>	
	<TD><B>Weight:</B> ".&TrimZero($weight)." kg</TD>
	<TD><B>Head Circumference:</B> ".&TrimZero($headcircumference)."
cm</TD>
      	</TR>
       </TABLE>";

print "<TABLE
border=1><TR><TD><B>Measure</B></TD><TD><B>Observed</B></TD><TD><B>Z
score</B></TD><TD><B>Percentile</B></TD><TD><B>+/- Median</B></TD>
       <TD><B>% Med</B></TD><TD><B>Median for</B></TD></TR>";
foreach $measure (@measures)
{
if ($zscore{$measure} ne "*")
{$zscore{$measure}=&TrimZero($zscore{$measure})." S.D.";}
if ($percentile{$measure} ne "*")
{$percentile{$measure}=&TrimZero($percentile{$measure})." %";}
if ($mediandiff{$measure} ne "*")
{$mediandiff{$measure}=&TrimZero($zscore{$measure})." ".
 $units{$measure};}
if ($medianpercent{$measure} ne "*")
{$medianpercent{$measure}=&TrimZero($medianpercent{$measure})." %";}
if ($fiftyforcat{$measure} ne "*")
{$fiftyforcat{$measure}=&TrimZero($fiftyforcat{$measure})." ".
 $catunits{$measure};}

print "<TR><TD>$measure</TD>
<TD align=right>".&TrimZero(${$observed{$measure}}).
" ".$units{$measure}."</TD>
<TD align=right>".$zscore{$measure}."</TD>
<TD align=right>".$percentile{$measure}."</TD>
<TD align=right>".$mediandiff{$measure}."</TD>
<TD align=right>".$medianpercent{$measure}."</TD>
<TD align=right>".$fiftyforcat{$measure}."</TD></TR>";
if ($error{$measure})
   {print "<TR><TD></TD><TD colspan=6>$error{$measure}</TD></TR>";}
}

print "</TABLE>";
print "<BR>";
&ReportHeader;
print <<"ENDPRINT";

<TABLE>
<TR>
<TD BGCOLOR="#FFCCCC"><A HREF=
"../netscut/nutrition/nutrition.html">
Nutrition</A></TD>
</TR>
<TR>
<TD BGCOLOR="#CCFFFF"><A HREF=
"../netscut/net_scut.html">
Net Scut Home</A></TD>
</TR>
</TABLE>

<hr>Please direct all comments to: <i>jack [-at symbol-] ri.org</i>

<BR>Last modification: June 10, 1999
</BODY>
</HTML>
ENDPRINT

