#peds.pl: Subroutines frequently used in conjunction w/ peds programs.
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

sub ReadParmFile

# Will read in a file where the first value is an index
# for instance, age, and returns the last line from the file
# which should consist of colon-separated values
# will ignore lines starting with a # sign.

{
  
#UGLY CODING SECONDARY TO HACKER EXPERIENCE OF OCT 11, 2001
%resources = ("vitals" => "vitals.rc",
 "airway_age" => "airway_age.rc",
 "airway_weight" => "airway_weight.rc",
 "NPO" => "NPO.rc",
 "gen_pix" => "gen_pix.rc");

  my ($query,$file_key) = @_;
  my $temp;
   
  open (INFILE, $resources{$file_key});
  while (<INFILE>)
  {
  if (substr($_,0,1) eq '#'){next}        
  chop;
  my ($linekey,$line)  = split(/:/,$_,2);
  if ($linekey > $query) {last}
  $temp=$line;
  }
  close(INFILE); 
  return ($temp);
}

sub VitalsForAge
{
local ($queryunit, $queryamt) = @_;
return(&ReadParmFile(&ConvertToDays($queryunit,$queryamt),"vitals"));
}

sub Pounds2Kilograms
{local ($pounds) = @_;
 return ($pounds/2.2);
}

sub Inches2Centimeters
{local ($inches) = @_;
 return ($inches/2.54);
}

sub HolidaySegar
{
my $fluid;
my ($wt) =@_;
if ($wt > 20) {$fluid=($wt-20)*20 + 1500}
 elsif ($wt > 10) {$fluid=($wt-10)*50 + 1000}
   else {$fluid=$wt*100};
return $fluid;
}

sub BSAfluids
{
#Calculates daily maintenance fluids by body surface area
my $fluid;
my ($bsa) = @_;
$fluid = $bsa*1500;
return $fluid;
}

sub Mosteller
#Calculates body surface area in meters squared
{
 my ($cm,$kg) = @_;
 return ($kg * $cm /3600)**.5;
}


sub Warnings
{
local ($unit,$number)=@_;
local ($HRhi,$HRlo,$RRhi,$RRlo,$Syshi,
$Syslo,$Diahi,$Dialo)=split(/:/,&VitalsForAge($unit,$number),8);
print"
<p>
<B>Call house officer if:</B>
<table align=center border=1>
  <tr>
    <td>Heart Rate</td><td>&gt;",$HRhi,"</td><td>&lt;",$HRlo,"</td>
  </tr>
  <tr>
    <td>Respiratory Rate</td><td>&gt;",$RRhi,"</td><td>&lt;",$RRlo,"</td>
  </tr>
  <tr>
    <td>Sysolic BP</td><td>&gt;",$Syshi,"</td><td>&lt;",$Syslo,"</td>
  </tr>
  <tr>
    <td>Diastolic BP Rate</td><td>&gt;",$Diahi,"</td><td>&lt;",$Dialo,"</td>
  </tr>
</table>";
return ();
}

sub AirwayGrid
#Makes the subtables within AirwayTables
{
 my ($line) = @_;
 ($bagmask,$oralairway,$oxygenmask,$ETtube,
 $laryngoscope,$suction,$stylet,$nasogastrictube,
 $urinecatheter,$chesttube) = split(/:/,$line,10);
 print"<tr><td>Bag-Mask</td><td>",$bagmask,"</td></tr>";
 print"<tr><td>Oral Airway</td><td>",$oralairway,"</td></tr>";
 print"<tr><td>Oxygen Mask</td><td>",$oxygenmask,"</td></tr>";
 print"<tr><td>ET tube</td><td>",$ETtube,"</td></tr>";
 print"<tr><td>Laryngoscope</td><td>",$laryngoscope,"</td></tr>";
 print"<tr><td>Suction Catheter</td><td>",$suction,"</td></tr>";
 print"<tr><td>Stylet</td><td>",$stylet,"</td></tr>";
 print"<tr><td>Nasogastric Tube</td><td>",$nasogastrictube,"</td></tr>";
 print"<tr><td>Urine Catheter</td><td>",$urinecatheter,"</td></tr>";
 print"<tr><td>Chest Tube</td><td>",$chesttube,"</td></tr>";
 return();
}

sub AirwayTables
{
my ($ageunit,$ageamount,$kilograms) = @_;
if ($ageamount || $kilograms)
{
print "<table WIDTH=100%><tr>";
if ($kilograms)
  {
  print "<td><center>
  <table BORDER ><tr><td colspan=2>Airway by
  Weight (".&TrimZero($kilograms)." kg) </td></tr>";
  &AirwayGrid(&ReadParmFile($kilograms,"airway_weight"));  
  print "</table></center></td>";
  }
if ($ageamount)
  {
  print "<td><center>
  <table BORDER ><tr><td colspan=2>Airway by Age (",$ageamount," 
",$ageunit,"s.) </td></tr>";
  &AirwayGrid(&ReadParmFile(&ConvertToDays($ageunit,$ageamount),
 "airway_age"));  
  print "</table></center></td>";
  }
print" </tr></table>";
#(close the big table)
}
else
{
print "<BR><strong>Either the weight or age is needed, please
resubmit</strong><BR>";
}
}

sub ReportHeader
{
my @gmt = gmtime();

print "<center>This report generated on ".&DateNormal($gmt[4]+1,
$gmt[3],
1900+$gmt[5])." at ".&TimeMilitary($gmt[2],$gmt[1])." hours
GMT</center><BR>";
return();
}

sub TrimZero
#It's dangerous to leave dangling zeroes after a drug concentration or
#amount, since the dose administered could be off by a factor of ten or
#more.  This function clips off the meaningless zeroes.
#It also whacks off trailing decimal points.
{
my ($number,$sigfigs,$mantissa) = @_;
if (!$sigfigs){$sigfigs=4;}
if (!$mantissa){$mantissa=2;}
$number = sprintf("%".$sigfigs.".".$mantissa."f",$number);
$number =~ s/0*$//;
$number =~ s/[.]$//;
return $number;
}

1;
