#!/usr/local/bin/perl
#Load subroutine libaries
require ("cgi-lib.pl");
require ("peds.pl");
require ("temporal.pl");
require ("growth.pl");
require ("tables.pl");

sub NumOrStar
{
my ($entry) = @_;
if ($entry eq "*"){return "*";}
{return &TrimZero($entry);}
}

#Parse the CGI information
&ReadParse(*input);

#Initialize Growth Parameters
&InitializeGrowth;

#Load Curve Definitions
&LoadNCHSFelsData;

@measures = ("Length", "Weight","WeightForLength","HC");

@lines = split /^/m, $input{'filedata'};

#Generate HTML
print &PrintHeader;
print "<HTML><BODY>";
print "<Center>Netscut Anthropometry Calculator</Center>";
&ReportHeader;
print "<HR>";
print "<pre>";

foreach $line (@lines)
{
($age,$sex,$weight,$length,$headcircumference) = split /,/ , $line;

print $age.",".$sex.",";

#Calculate Each Measure
foreach $measure (@measures)
{
$cat=(($measure eq "WeightForLength")?$length:$age);

$fiftieth = &RefValue($cat,$measure,$sex,"50");
if (substr($fiftieth,0,1) eq "*")
  {&nibble($fiftieth);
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
         &Rel2Median(${$observed{$measure}},$fiftieth);
  $medianpercent{$measure} = (${$observed{$measure}}/$fiftieth*100);
  }
#and in either event, try to get the 50% for category
$fiftyforcat{$measure} =
     &FiftyForCat($cat,$measure,$sex,${$observed{$measure}});
   if (substr($fiftyforcat{$measure},0,1) eq "*")
    {&nibble($fiftyforcat{$measure});
     $fiftyforcat{$measure} = "*";
    }

print &NumOrStar(${$observed{$measure}}).",".
      &NumOrStar($zscore{$measure}).",".
      &NumOrStar($percentile{$measure}).",".
      &NumOrStar($mediandiff{$measure}).",".
      &NumOrStar($medianpercent{$measure}).",".
      &NumOrStar($fiftyforcat{$measure});
if ($measure ne $measures[$#measures]){print ",";} 
}
print "\n";
}
print "</pre>";

print <<"ENDPRINT";
<HR>
<TABLE>
<TR>
<TD BGCOLOR="#CCFFFF"><A HREF=
"http://gucfm.georgetown.edu/welchjj/netscut/net_scut.html">
Net Scut Home</A></TD>
</TR>
</TABLE>
Please direct all comments to: <I><A
HREF="mailto:welchjj\@gucfm.georgetown.edu">Jack
Welch, M.D., Ph.D.</A></I>
<BR>Last modification: June 10, 1999
</BODY>
</HTML>
ENDPRINT

